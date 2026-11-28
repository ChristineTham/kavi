#!/usr/bin/env python3
"""Plan J1: the default model measured at its full context window, as gemma4:26b-mlx was measured in A2.

What it records, each raw answer of the server kept as a JSON file beside this script:
  show.json                    /api/show: the context length the model offers, its capabilities
  ps-before.json               /api/ps as the measurement starts (the model as the final run left it)
  cold-load.json               the first call after the weights were freed, at num_ctx = the full window: load_duration
  ps-loaded.json               /api/ps after that call: the memory held and how much of it is on the GPU
  think-<level>-<plain|schema>.json   one short call for each thinking setting (off, low, medium, xhigh, and `true`, which is
                               what kavi sends when a stage's thinking is "on"), without and with a JSON schema
  summary.json                 the figures of all of the above

The calls are sent as kavi sends them (`OllamaModel.chat`): a thinking call sampled as the model's makers say
(`ollama.thinking_sampling`), a call without thinking at temperature 0, the run's seed, repeat_penalty 1.05.

  uv run python measure_j1.py [MODEL]
"""
import json
import sys
import time
from pathlib import Path

from kavi import ollama

HERE = Path(__file__).resolve().parent
MODEL = sys.argv[1] if len(sys.argv) > 1 else "qwen3.8:27b-mlx"
SEED = 20261114
SENTENCE = "pañca skandhāḥ, tāṃś ca svabhāvaśūnyān paśyati sma."
PROMPT = f"Translate this Sanskrit sentence into English. Give the translation only.\n\n{SENTENCE}"
SCHEMA = {"type": "object", "properties": {"translation": {"type": "string"}}, "required": ["translation"]}
LIMIT = 8192                                    # tokens a call may write, thinking included


def keep(name: str, value) -> None:
    (HERE / name).write_text(json.dumps(value, ensure_ascii=False, indent=1), encoding="utf-8")


def chat(window: int, thinking, schema=None, prompt: str = PROMPT, limit: int = LIMIT) -> tuple[dict, float]:
    options = {"num_predict": limit, "repeat_penalty": 1.05, "num_ctx": window, "seed": SEED}
    options.update(ollama.thinking_sampling(MODEL) if thinking else {"temperature": 0.0})
    payload = {"model": MODEL, "messages": [{"role": "user", "content": prompt}], "stream": False, "keep_alive": ollama.KEEP_ALIVE,
               "options": options, "think": thinking}
    if schema:
        payload["format"] = schema
    t0 = time.time()
    answer = ollama.call("/api/chat", payload, timeout=1800)
    return answer, time.time() - t0


def figures(answer: dict, seconds: float) -> dict:
    msg = answer.get("message") or {}
    ns = lambda key: round((answer.get(key) or 0) / 1e9, 2)
    return {"seconds": round(seconds, 1), "load_s": ns("load_duration"), "prompt_eval_s": ns("prompt_eval_duration"), "eval_s": ns("eval_duration"),
            "prompt_tokens": answer.get("prompt_eval_count"), "output_tokens": answer.get("eval_count"), "finish": answer.get("done_reason"),
            "thinking_chars": len(msg.get("thinking") or ""), "answer": (msg.get("content") or "").strip()}


def main() -> int:
    summary = {"model": MODEL, "host": ollama.host(), "started": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    show = ollama.call("/api/show", {"model": MODEL})
    keep("show.json", show)
    window = ollama.context_length(MODEL)
    summary["context_length"] = window
    summary["capabilities"] = show.get("capabilities")
    summary["details"] = show.get("details")
    if not window:
        print("the server does not say what context the model offers", file=sys.stderr)
        return 1
    keep("ps-before.json", ollama.call("/api/ps"))

    ollama.call("/api/generate", {"model": MODEL, "keep_alive": 0}, timeout=60)          # free the weights, so that the next call loads them
    for _ in range(60):
        if not any(m.get("name") == MODEL for m in ollama.call("/api/ps").get("models", [])):
            break
        time.sleep(1)
    answer, seconds = chat(window, False, prompt="Reply with the one word: ready", limit=16)
    keep("cold-load.json", answer)
    summary["cold_load"] = figures(answer, seconds)
    ps = ollama.call("/api/ps")
    keep("ps-loaded.json", ps)
    for m in ps.get("models", []):
        if m.get("name") == MODEL:
            summary["loaded"] = {"size_gb": round(m.get("size", 0) / 1e9, 2), "size_vram_gb": round(m.get("size_vram", 0) / 1e9, 2),
                                 "context_length": m.get("context_length")}
    print(json.dumps({k: summary[k] for k in ("context_length", "capabilities", "cold_load", "loaded") if k in summary}, ensure_ascii=False), flush=True)

    summary["thinking"] = {}
    for level in (False, "low", "medium", "xhigh", True):
        for shape, schema in (("plain", None), ("schema", SCHEMA)):
            name = f"think-{str(level).lower()}-{shape}"
            try:
                answer, seconds = chat(window, level, schema)
            except Exception as e:                                                       # a level the model refuses is a finding, not a failure
                summary["thinking"][name] = {"error": f"{type(e).__name__}: {e}"}
                keep(name + ".json", summary["thinking"][name])
                print(name, summary["thinking"][name], flush=True)
                continue
            keep(name + ".json", answer)
            summary["thinking"][name] = figures(answer, seconds)
            print(name, json.dumps(summary["thinking"][name], ensure_ascii=False), flush=True)
    summary["ended"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    keep("summary.json", summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
