"""The model hosts.

A model is either loaded here with MLX (``MLXModel``: a local folder or a Hugging Face ``org/repo``) or served by a
local Ollama (``OllamaModel``: a name with a tag, ``qwen3.8:27b-mlx``; see ``ollama.py``); both answer ``chat()`` with
a ``Reply`` (the text, the thinking, the tokens and the limits the call asked for). ``ModelPool`` hands out one model
per stage, sharing it when two stages name the same model. Decoding is greedy with a small repetition penalty;
thinking is asked for by each call. The prompts of the stages live with the stages (``stage1.py``, ``interlinear.py``
for Stage 2, ``stage3.py``).
"""

from __future__ import annotations

import json
import re
import sys
import time
from dataclasses import dataclass
from pathlib import Path

from . import ollama

# --------------------------------------------------------------------------------------
# The model hosts: MLX in this process, Ollama beside it
# --------------------------------------------------------------------------------------


@dataclass
class Reply:
    text: str
    finish_reason: str | None
    tokens: int = 0
    seconds: float = 0.0
    thinking: str = ""
    prompt_tokens: int = 0         # the prompt's tokens as the server counted them (0 where the host does not say)
    num_ctx: int = 0               # the context window the call asked for
    num_predict: int = 0           # the reply limit the call asked for


class MLXModel:
    def __init__(self, path: str, log=None):
        from mlx_lm import load
        from mlx_lm.sample_utils import make_logits_processors, make_sampler

        self.path = path
        self.name = Path(path).name
        self._log = log or (lambda msg: sys.stderr.write(msg + "\n"))
        self._log(f"loading {path} …")
        t0 = time.time()
        self.model, self.tokenizer = load(path)
        try:                       # the checkpoint's tokenizer_config says 2048; the model has a 262k context
            self.tokenizer.model_max_length = 1_000_000
        except Exception:
            pass
        self._log(f"  loaded in {time.time() - t0:.1f}s")
        self._make_sampler = make_sampler
        self._make_lp = make_logits_processors

    def chat(self, messages: list[dict], max_tokens: int = 2048, temperature: float = 0.0,
             repetition_penalty: float = 1.05, thinking: bool | str = False, schema: dict | None = None,
             top_p: float | None = None, top_k: int | None = None, seed: int | None = None) -> Reply:
        """``schema`` (the JSON shape of the answer) is for a server that can enforce it; in this process it is not.
        ``thinking`` is on or off here; a level name counts as on. ``top_p`` and ``top_k`` shape the sampling above temperature 0;
        ``seed`` is for a server that can fix it (here mlx's own state is seeded)."""
        from mlx_lm import stream_generate

        prompt = self.tokenizer.apply_chat_template(
            messages, add_generation_prompt=True, enable_thinking=bool(thinking))
        out, finish, n = [], None, 0
        t0 = time.time()
        if seed is not None:
            import mlx.core as mx
            mx.random.seed(seed)
        sampler = self._make_sampler(temp=temperature, **({"top_p": top_p} if top_p else {}), **({"top_k": top_k} if top_k else {}))
        for r in stream_generate(self.model, self.tokenizer, prompt, max_tokens=max_tokens,
                                 sampler=sampler,
                                 logits_processors=self._make_lp(repetition_penalty=repetition_penalty)):
            out.append(r.text)
            finish = r.finish_reason
            n += 1
            if _runaway(out):
                finish = "length"
                break
        thought, text = _split_thought("".join(out))
        try:
            prompt_tokens = len(self.tokenizer.encode(prompt)) if isinstance(prompt, str) else len(prompt)
        except Exception:
            prompt_tokens = 0
        return Reply(text, finish, n, time.time() - t0, thought, prompt_tokens, 0, max_tokens)

    def unload(self) -> None:
        """Free the weights."""
        import gc
        del self.model, self.tokenizer
        gc.collect()
        clear_metal_cache()


def _runaway(out: list[str]) -> bool:
    """A model stuck emitting \\u0… escapes, or the same few characters over and over (gemma4, 2026-11-22, inside a JSON string: 'is-is-is-is-' for 15,000 tokens
    until its limit; twelve minutes of a run)."""
    if len(out) >= 16 and "".join(out[-16:]).count("\\u0") >= 4:
        return True
    if len(out) >= 240:
        tail = "".join(out[-240:])
        if len(tail) >= 200 and not tail.strip():        # nothing but blank space: an answer held to a JSON shape can go on writing it for ever (gemma4, 2026-11-22: 1,040 s)
            return True
        for size in (1, 2, 3, 4, 5, 6, 8):
            unit = tail[-size:]
            if unit.strip() and tail.endswith(unit * (120 if size <= 2 else 60)):       # (a rule of dashes is not a runaway)
                return True
    return False


CHANNEL_END = "<channel|>"            # gemma's mark between its thinking and its answer, when the server passes the thinking through in the reply's text


def _split_thought(text: str) -> tuple[str, str]:
    """(thinking, answer) of a reply that carries its thinking in its text: in <think> tags, or before the mark that closes a thinking channel (a server that holds
    the answer to a JSON shape may hand the thinking back so: gemma4 through Ollama, 2026-11-21, 24,000 characters of reasoning before the JSON). The answer is what
    follows the last such mark, so that nothing the model wrote while thinking is read as its answer."""
    thought = ""
    m = re.search(r"<think>(.*?)</think>", text, re.S)
    if m:
        thought = m.group(1)
        text = text[m.end():]
    elif "</think>" in text:
        thought, text = text.split("</think>", 1)
    elif CHANNEL_END in text:
        thought, text = text.rsplit(CHANNEL_END, 1)
        thought = re.sub(r"^\s*<\|channel>\s*\w*\s*", "", thought).replace(CHANNEL_END, "\n")
    return thought.strip(), text.strip()


class OllamaModel:
    """A model served by a local Ollama, with the interface of ``MLXModel``: the weights live in the server, which
    loads them on the first request and keeps them while the run lasts."""

    def __init__(self, path: str, log=None, context_tokens: int = 0):
        self.path = path
        self.name = ollama.model_name(path)
        self._log = log or (lambda msg: sys.stderr.write(msg + "\n"))
        why = ollama.problem(path)
        if why:
            raise RuntimeError(why)
        try:
            self._thinks = "thinking" in ollama.call("/api/show", {"model": self.name}).get("capabilities", [])
        except (OSError, ValueError):
            self._thinks = False
        self.num_ctx = ollama.num_ctx(self.name, context_tokens)     # one value for the whole run: a change reloads the model
        self._log(f"using {self.name} through Ollama at {ollama.host()}, context {self.num_ctx} tokens …")

    def chat(self, messages: list[dict], max_tokens: int = 2048, temperature: float = 0.0,
             repetition_penalty: float = 1.05, thinking: bool | str = False, schema: dict | None = None,
             top_p: float | None = None, top_k: int | None = None, seed: int | None = None) -> Reply:
        """``schema``: the JSON shape of the answer, which the server holds the reply to (a model that would write prose
        about a word list the dictionary got wrong answers in the form, and no reply runs on to the token limit).
        ``thinking`` is on or off, or a level name the model knows (qwen3.8: low, medium, xhigh); the thinking text comes
        back in ``Reply.thinking`` and its tokens count against ``max_tokens``."""
        payload = {"model": self.name, "messages": messages, "stream": True, "keep_alive": ollama.KEEP_ALIVE,
                   "options": {"num_predict": max_tokens, "temperature": temperature,
                               "repeat_penalty": repetition_penalty, "num_ctx": self.num_ctx}}
        for key, value in (("top_p", top_p), ("top_k", top_k), ("seed", seed)):     # sampling, and a fixed seed so a run can be repeated
            if value is not None:
                payload["options"][key] = value
        if schema:
            payload["format"] = schema
        if self._thinks:                       # a model that cannot think refuses the field
            payload["think"] = thinking if isinstance(thinking, str) and thinking else bool(thinking)
        out, thought, finish, n, prompt_tokens = [], [], None, 0, 0
        t0 = time.time()
        with ollama.request("/api/chat", payload, timeout=ollama.read_timeout()) as resp:
            for line in resp:
                if not line.strip():
                    continue
                chunk = json.loads(line)
                if chunk.get("error"):
                    raise RuntimeError(f"Ollama: {chunk['error']}")
                msg = chunk.get("message") or {}
                if msg.get("thinking"):
                    thought.append(msg["thinking"])
                if msg.get("content"):
                    out.append(msg["content"])
                    n += 1
                if chunk.get("done"):
                    finish = chunk.get("done_reason") or "stop"
                    n = chunk.get("eval_count") or n
                    prompt_tokens = chunk.get("prompt_eval_count") or 0
                    break
                if _runaway(out):
                    finish = "length"
                    break
        tagged, text = _split_thought("".join(out))
        return Reply(text, finish, n, time.time() - t0, ("".join(thought).strip() or tagged),
                     prompt_tokens, self.num_ctx, max_tokens)

    def unload(self) -> None:
        """Ask the server to free the weights now rather than when its keep-alive runs out."""
        try:
            ollama.call("/api/generate", {"model": self.name, "keep_alive": 0}, timeout=30)
        except (OSError, ValueError):
            pass


def clear_metal_cache() -> None:
    """Reclaim freed unified memory buffers from MLX Metal allocator."""
    try:
        import mlx.core as mx
        try:
            mx.clear_cache()
        except AttributeError:                           # an older mlx: the call lived under mx.metal
            mx.metal.clear_cache()
    except Exception:
        pass


class ModelPool:
    """Loads each model once, on first use. A pool has a model for each stage (``stage1``, ``stage2``, ``stage3``), and stages that
    name the same model share it. ``context_tokens`` is the window a served model is asked for (0 = the model's own maximum)."""

    def __init__(self, stages: dict[str, str], log=None, context_tokens: int = 0):
        self.paths = {role: ollama.canonical(path) for role, path in stages.items()}
        self._models: dict[str, MLXModel | OllamaModel] = {}
        self._log = log
        self.context_tokens = context_tokens

    @classmethod
    def for_settings(cls, settings, log=None) -> "ModelPool":
        return cls({f"stage{n}": settings.model_for(n) for n in (1, 2, 3)}, log=log, context_tokens=settings.context_tokens)

    def get(self, role: str) -> MLXModel | OllamaModel:
        if role not in self._models:
            path = self.paths[role]
            if path in [m.path for m in self._models.values()]:
                self._models[role] = next(m for m in self._models.values() if m.path == path)
            elif ollama.is_ollama(path):
                self._models[role] = OllamaModel(path, self._log, self.context_tokens)
            else:
                self._models[role] = MLXModel(path, self._log)
        return self._models[role]

    def release_all(self) -> None:
        """Free the weights of every loaded model (a bake-off runs one model after another, and two large models may not fit together)."""
        for model in {id(m): m for m in self._models.values()}.values():
            model.unload()
        self._models.clear()


def strip_wrapper(text: str) -> str:
    """A reply without the wrapper a model puts round its translation: a leading "Translation:" and a pair of quotation marks."""
    text = re.sub(r"^\s*(?:English\s+)?[Tt]ranslation\s*:\s*", "", text)
    if len(text) > 1 and text[0] == text[-1] and text[0] in "\"'“”":
        inner = text[1:-1]
        if text[0] not in inner:
            text = inner
    return text.strip()


