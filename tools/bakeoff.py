"""Bake-off: run the three stages with several models on the same text and lay the results side by side.

    uv run python tools/bakeoff.py tests/samples/dn15-short.md \
        --model gemma4:26b-mlx --model qwen3.8:27b-mlx --model gemma4:31b-mlx -o bakeoff.md

Each model runs the whole pipeline (or up to ``--until``) on the text, one model after the other, and is freed before the
next. Nothing is cached, so each model's own answers are timed. Every model's run files (``calls.jsonl``, each stage's
output, ``run.json``) are kept under ``--keep`` (default: a folder beside the report). The report gives, for each model,
the seconds and tokens of each stage and what the checks found (whether Stage 1 is complete, the words Stage 2 left
unanswered, Stage 3's warnings, the checker's open findings), then each model's Stage 1 text and, unit by unit, the final
English of every model under the source. It runs models: run it on purpose, with one kavi run at a time.
"""

from __future__ import annotations

import argparse
import re
import sys
import time
from argparse import Namespace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from kavi.cli import _dpd, _settings  # noqa: E402
from kavi.models import ModelPool  # noqa: E402
from kavi.pipeline import Translator  # noqa: E402
from kavi.runlog import RunLog  # noqa: E402


def slug(model: str) -> str:
    return re.sub(r"[^\w.-]+", "_", model).strip("_")


def run_model(model: str, text: str, lexicon, args: Namespace, keep: Path) -> dict:
    """The whole pipeline of one model on the text: its result, the seconds and tokens of each stage, and what the checks found."""
    s = _settings(Namespace(model=model, lang=args.lang, think=args.think, context_tokens=args.context_tokens,
                            stage3_passes=args.stage3_passes))
    pool = ModelPool.for_settings(s)
    log = RunLog(keep / slug(model))
    tr = Translator(s, lexicon, pool, progress=lambda m: sys.stderr.write(f"  [{model}] {m}\n"), use_cache=False, runlog=log)
    t0 = time.time()
    result = tr.translate_markdown(text, until=args.until, refine=not args.no_refine)
    seconds = time.time() - t0
    pool.release_all()                                           # the next model is loaded into free memory
    return {"model": model, "result": result, "seconds": seconds, "totals": {n: log.totals(f"stage{n}") for n in (1, 2, 3)},
            "open": sum(len(u.open_findings) for u in result.units), "keep": log.folder}


def render(sample: str, runs: list[dict], args: Namespace) -> str:
    """The report: a table of the models, then each model's Stage 1 text, then the units side by side."""
    first = runs[0]["result"]
    lines = [f"# Bake-off on `{sample}`", "",
             f"{len(first.units)} units; stages run: up to {args.until}; thinking: {args.think or 'on (default)'}; "
             f"Stage 3 refine passes: {'none' if args.no_refine else args.stage3_passes if args.stage3_passes is not None else 'default'}.", "",
             "| model | total s | Stage 1 s / tok | Stage 2 s / tok | Stage 3 s / tok | Stage 1 complete | Stage 2 words unanswered | Stage 3 warnings | checker open |",
             "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for run in runs:
        r, t = run["result"], run["totals"]
        cell = lambda n: f"{t[n]['seconds']:.0f} / {t[n]['tokens']}" if t[n]["calls"] else "-"
        s1 = r.stage1.stats.get("complete") if r.stage1 is not None else "-"
        s2 = r.stage2.get("unanswered", 0) if r.stage2 else "-"
        s3 = r.stage3.stats.get("warnings", 0) if r.stage3 is not None else "-"
        lines.append(f"| {run['model']} | {run['seconds']:.0f} | {cell(1)} | {cell(2)} | {cell(3)} | {s1} | {s2} | {s3} | {run['open']} |")
    lines += ["", "## Stage 1: the free translation", ""]
    for run in runs:
        lines += [f"### {run['model']}", "", run["result"].stage1_text or "(Stage 1 did not run)", ""]
    lines += ["## Units", ""]
    for i, unit in enumerate(first.units):
        label = f"Segment {unit.number}" if unit.number else f"Segment {i + 1}"
        lines += [f"### {label}", "", f"> {unit.source}", ""]
        for run in runs:
            u = run["result"].units[i]
            warnings = run["result"].stage3.warnings.get(u.number, []) if run["result"].stage3 is not None else []
            lines.append(f"**{run['model']}**: {u.final}" + (f"  \n*warnings: {'; '.join(warnings)}*" if warnings else ""))
            lines.append("")
    lines.append(f"Each model's run files are under `{runs[0]['keep'].parent}`.")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sample", help="the text (Markdown or plain)")
    ap.add_argument("--model", action="append", required=True, help="a model (Ollama name, MLX folder or Hugging Face repo); repeat for each")
    ap.add_argument("-o", "--out", default="bakeoff.md")
    ap.add_argument("--keep", help="folder for each model's run files (default: <out>.runs beside the report)")
    ap.add_argument("--lang", choices=["pi", "sa"], default="pi")
    ap.add_argument("--until", type=int, choices=[1, 2, 3], default=3)
    ap.add_argument("--think", help="thinking for every stage: on (default), off or a level the models know")
    ap.add_argument("--context-tokens", type=int)
    ap.add_argument("--stage3-passes", type=int)
    ap.add_argument("--no-refine", action="store_true", help="Stage 3's first draft only")
    args = ap.parse_args(argv)
    text = Path(args.sample).read_text(encoding="utf-8")
    keep = Path(args.keep).expanduser() if args.keep else Path(args.out).with_suffix(".runs")
    lexicon = _dpd(_settings(Namespace(lang=args.lang)))
    runs = [run_model(model, text, lexicon, args, keep) for model in args.model]
    Path(args.out).write_text(render(Path(args.sample).name, runs, args), encoding="utf-8")
    sys.stderr.write(f"-> {args.out}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
