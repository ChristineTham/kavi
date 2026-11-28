"""The record of a run: every model call, and every file the run keeps.

A run keeps, with no flag needed, in the folder it is given (``--keep``): ``calls.jsonl`` (every prompt, reply and thinking
text, with its tokens, seconds and finish reason), the stage outputs as they are made (``stage1.txt``, ``stage2.json``, each
Stage 3 pass, ``stage3.txt``, ``stage3.json``), the three pages, ``report.md`` and ``run.json`` (settings, the facts of each
stage, and the totals of its calls). Files are written as soon as they exist, so an interrupted run keeps what it has done.
Without a folder the record lives in memory only (a library call, a test).
"""

from __future__ import annotations

import json
import time
from pathlib import Path


class RunLog:
    def __init__(self, folder: Path | str | None = None):
        self.folder = Path(folder).expanduser() if folder else None
        self.calls: list[dict] = []
        self.files: dict[str, str] = {}
        self.stages: dict[str, dict] = {}
        self.t0 = time.time()
        if self.folder:
            self.folder.mkdir(parents=True, exist_ok=True)
            (self.folder / "calls.jsonl").write_text("", encoding="utf-8")        # a rerun into the same folder starts afresh

    def call(self, stage: str, messages: list[dict], reply, model: str = "", **extra) -> dict:
        """Record one model call: what was asked, what came back (thinking included), and what it cost."""
        entry = {"n": len(self.calls) + 1, "stage": stage, "model": model, "messages": messages, "reply": reply.text,
                 "thinking": reply.thinking, "finish": reply.finish_reason, "prompt_tokens": reply.prompt_tokens,
                 "tokens": reply.tokens, "seconds": round(reply.seconds, 2), "num_ctx": reply.num_ctx,
                 "num_predict": reply.num_predict, **extra}
        self.calls.append(entry)
        if self.folder:
            with (self.folder / "calls.jsonl").open("a", encoding="utf-8") as handle:
                handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
        return entry

    def keep(self, name: str, text: str) -> None:
        """Keep a file of the run, written now."""
        self.files[name] = text
        if self.folder:
            path = self.folder / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")

    def keep_json(self, name: str, data) -> None:
        self.keep(name, json.dumps(data, ensure_ascii=False, indent=2))

    def stage(self, name: str, **facts) -> None:
        """Facts of a stage for ``run.json``: its passes, its chunk plan, what it fell back on."""
        self.stages.setdefault(name, {}).update(facts)

    def totals(self, stage: str | None = None) -> dict:
        """The cost of the calls of one stage (or of all): calls, tokens, seconds, thinking characters, finish reasons."""
        calls = [c for c in self.calls if stage is None or c["stage"] == stage]
        finish: dict[str, int] = {}
        for c in calls:
            finish[str(c["finish"])] = finish.get(str(c["finish"]), 0) + 1
        return {"calls": len(calls), "prompt_tokens": sum(c["prompt_tokens"] for c in calls),
                "tokens": sum(c["tokens"] for c in calls), "seconds": round(sum(c["seconds"] for c in calls), 2),
                "thinking_chars": sum(len(c["thinking"]) for c in calls), "finish": finish}

    def finish(self, settings: dict | None = None, **facts) -> dict:
        """Write ``run.json``: the settings, the facts and totals of each stage, and the run's own seconds."""
        stages = {name: {**info, **self.totals(name)} for name, info in self.stages.items()}
        for name in {c["stage"] for c in self.calls} - set(stages):
            stages[name] = self.totals(name)
        info = {"settings": settings or {}, "stages": stages, "total": self.totals(),
                "seconds": round(time.time() - self.t0, 2), **facts}
        self.keep_json("run.json", info)
        return info
