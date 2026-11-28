# The code the pages are built with

A copy of `src/kavi` as it stood on 2026-11-29 at 09:30, after the gloss line was mended and the `simplify` pass applied (`checks/mend/README.md`):
`code-snapshot-3/` with `lint.py`, `pipeline.py` and `interlinear.py` changed, and beside it the skill's `kavi_agent.py` and `answer_from_record.py` and this
run's `checks/answer_stage2_by_word.py`. `rebuild-mended.sh` runs it (`PYTHONPATH=<this folder>`, `--data-dir` naming the repository's `data`) to build
`run-stage2-mended/` and `run-mended/` from the recorded replies, with no model call. `SHA256SUMS` lists the files.
