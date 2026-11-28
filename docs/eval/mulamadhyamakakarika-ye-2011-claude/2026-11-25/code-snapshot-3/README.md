# The code the mended pages are built with

A copy of `src/kavi` as it stood on 2026-11-28 at 16:55, after the mend of the line-finishing conventions (`checks/mend/README.md`): `code-snapshot-2/`
with `lint.py` and `pipeline.py` changed. `rebuild-mended.sh` runs it (`PYTHONPATH=<this folder>`, `--data-dir` naming the repository's `data`) to build
`run-stage2-mended/` and `run-mended/` from the recorded replies, with no model call. `SHA256SUMS` lists the files.
