"""A2 measurements on one Ollama model, through kavi's own client: the context window the server reports, the load time at
that window, the memory the model holds, and whether thinking works with and without a JSON schema.

    uv run python docs/pipeline-redesign-runs/A/measure_a2.py gemma4:26b-mlx

Writes docs/pipeline-redesign-runs/A/measure_a2-<model>.json beside this script. The prompts are tiny: this measures the
host, not a translation.
"""

import json
import subprocess
import sys
import time
from pathlib import Path

from kavi import models, ollama

name = sys.argv[1]
out = {"model": name, "started": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
out["context_length_reported"] = ollama.context_length(name)

t0 = time.time()
m = models.OllamaModel(name, log=print)
out["num_ctx_asked"] = m.num_ctx
out["thinking_capable"] = m._thinks
r = m.chat([{"role": "user", "content": "Reply with the single word: ready."}], max_tokens=64, thinking=False)
out["first_call"] = {"seconds_including_load": round(time.time() - t0, 1), "text": r.text, "finish": r.finish_reason,
                     "prompt_tokens": r.prompt_tokens, "tokens": r.tokens, "num_ctx": r.num_ctx, "num_predict": r.num_predict}
out["ollama_ps_after_load"] = subprocess.run(["ollama", "ps"], capture_output=True, text=True).stdout

schema = {"type": "object", "properties": {"answer": {"type": "string"}}, "required": ["answer"]}
asks = {
    "thinking_on": ("What is 17 plus 25? Answer with the number only.", {"thinking": True}),
    "thinking_off": ("What is 17 plus 25? Answer with the number only.", {"thinking": False}),
    "thinking_on_with_schema": ("What is 17 plus 25? Put the number in the answer field.", {"thinking": True, "schema": schema}),
    "thinking_off_with_schema": ("What is 17 plus 25? Put the number in the answer field.", {"thinking": False, "schema": schema}),
}
for label, (question, kw) in asks.items():
    t = time.time()
    r = m.chat([{"role": "user", "content": question}], max_tokens=4096, **kw)
    out[label] = {"text": r.text, "thinking_chars": len(r.thinking), "thinking_start": r.thinking[:120], "finish": r.finish_reason,
                  "prompt_tokens": r.prompt_tokens, "tokens": r.tokens, "seconds": round(time.time() - t, 1)}

dest = Path(__file__).with_name(f"measure_a2-{name.replace(':', '_').replace('/', '_')}.json")
dest.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
print(json.dumps(out, indent=2, ensure_ascii=False))
