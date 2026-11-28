"""Models served by a local Ollama (https://ollama.com) instead of loaded with MLX in this process.

A model is named as Ollama names it, ``qwen3.8:27b-mlx``; ``ollama:NAME`` says so explicitly for a name without a
tag. The server is ``$OLLAMA_HOST`` (default ``127.0.0.1:11434``). Ollama's default context window is far smaller
than a model's, and a prompt longer than it is cut without a word, so every request asks for the model's own maximum
window, read from the server (``context_length``: 262144 for these models), unless ``Settings.context_tokens`` or
``$KAVI_OLLAMA_NUM_CTX`` names another; a window only costs memory where it is used (gemma4:26b-mlx loads in 2.6 s and
holds 16 GB at 262144). It is one value for a whole run, because a different one makes Ollama reload the model. A reply is
sized per call, ``num_predict``, from its work (``chunks.output_budget``).
"""

from __future__ import annotations

import json
import os
import urllib.request
from pathlib import Path

PREFIX = "ollama:"
KEEP_ALIVE = "30m"          # how long the server keeps the weights after a request: a run's calls come minutes apart


def is_ollama(model: str) -> bool:
    """``ollama:name``, or ``name:tag`` that is no path on this machine (an MLX model is a folder or ``org/repo``)."""
    if not model:
        return False
    if model.startswith(PREFIX):
        return True
    return ":" in model and not model.startswith(("/", "~", ".")) and not Path(model).expanduser().exists()


def model_name(model: str) -> str:
    return model.removeprefix(PREFIX)


def canonical(model: str) -> str:
    """One spelling for one model: ``ollama:qwen3.8:27b-mlx`` is ``qwen3.8:27b-mlx`` (the prefix is kept only where
    the name has no tag to tell it by), so that two roles naming the same model share it."""
    name = model_name(model)
    return name if model.startswith(PREFIX) and ":" in name else model


def host() -> str:
    h = os.environ.get("OLLAMA_HOST", "").strip() or "127.0.0.1:11434"
    if "://" not in h:
        h = "http://" + h
    return h.rstrip("/")


DEFAULT_NUM_CTX = 65536     # when the server does not say what the model offers
_CONTEXT: dict[str, int] = {}


def context_length(model: str) -> int | None:
    """The context window the model itself offers: ``/api/show`` answers with ``model_info``, which holds one key ending
    in ``.context_length`` (``gemma4.context_length``, ``qwen3_5.context_length``). None when the server does not say.
    Only answers are remembered, so a server that was down is asked again."""
    name = model_name(model)
    if name in _CONTEXT:
        return _CONTEXT[name]
    try:
        info = call("/api/show", {"model": name}).get("model_info") or {}
    except (OSError, ValueError):
        return None
    for key, value in info.items():
        if key.endswith(".context_length") and isinstance(value, int) and value > 0:
            _CONTEXT[name] = value
            return value
    return None


def num_ctx(model: str | None = None, requested: int = 0) -> int:
    """The context window one run asks for: ``requested`` (``Settings.context_tokens``) if it is set, else
    ``$KAVI_OLLAMA_NUM_CTX``, else the model's own maximum, else 65536."""
    if requested > 0:
        return requested
    env = os.environ.get("KAVI_OLLAMA_NUM_CTX")
    if env:
        return int(env)
    return (context_length(model) if model else None) or DEFAULT_NUM_CTX


# Sampling for a model that is thinking. Greedy decoding in thinking mode makes a model circle through its drafts until its token budget is gone
# (Qwen3's model card: "DO NOT use greedy decoding, as it can lead to performance degradation and endless repetitions"; Gemma's own
# default is temperature 1.0, top_k 64, top_p 0.95). Measured on gemma4:26b-mlx at temperature 0 with thinking on: three calls of the Heart
# Sūtra spent their whole 17,000-token budget thinking, about half of it repeated passages, and wrote no answer.
THINKING_SAMPLING = {
    "gemma": {"temperature": 1.0, "top_p": 0.95, "top_k": 64},
    "qwen": {"temperature": 0.6, "top_p": 0.95, "top_k": 20},
}
DEFAULT_THINKING_SAMPLING = {"temperature": 0.6, "top_p": 0.95, "top_k": 20}


def thinking_sampling(model: str) -> dict:
    """The sampling options the makers of this model give for thinking mode (a fresh dict: temperature, top_p, top_k)."""
    name = model_name(model).lower()
    for prefix, options in THINKING_SAMPLING.items():
        if name.startswith(prefix):
            return dict(options)
    return dict(DEFAULT_THINKING_SAMPLING)


def read_timeout() -> float:
    """Seconds to wait for the next piece of an answer (not for the whole of it): long enough for a cold load and
    a full context to be read, short enough that a wedged server ends the run with an error."""
    return float(os.environ.get("KAVI_OLLAMA_TIMEOUT", "900"))


def request(path: str, payload: dict | None = None, timeout: float | None = None):
    """An open HTTP response from the Ollama server (GET without a payload, else POST of its JSON)."""
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(host() + path, data=data, headers={"Content-Type": "application/json"})
    return urllib.request.urlopen(req, timeout=timeout)


def call(path: str, payload: dict | None = None, timeout: float | None = 10) -> dict:
    with request(path, payload, timeout) as r:
        return json.loads(r.read().decode("utf-8") or "{}")


def available() -> set[str] | None:
    """The names of the models the server has, or None when no server answers."""
    try:
        return {m.get("name", "") for m in call("/api/tags", timeout=3).get("models", [])}
    except (OSError, ValueError):
        return None


_ASK = object()


def problem(model: str, have: set[str] | None | object = _ASK) -> str | None:
    """What stands in the way of using this model, in words; None when it is ready. ``have`` is the answer of
    ``available()`` when the caller already has it."""
    name = model_name(model)
    if have is _ASK:
        have = available()
    if have is None:
        return f"no Ollama server answers at {host()} — start Ollama (or set OLLAMA_HOST)"
    if name not in have and name + ":latest" not in have:
        return f"Ollama has no model {name} — run `ollama pull {name}` (or `kavi setup --models`)"
    return None
