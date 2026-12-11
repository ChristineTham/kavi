# Resume guide: Catuṣpariṣatsūtra Sections 1–21 (2026-12-12)

Run folder: `docs/eval/Catuṣpariṣatsūtra-loops/neon-as-model/2026-12-12/`

## What is already saved on disk

- Input (Sections 1–21, TITUS parentheses removed): `cps-sections-1-21.md`
- Stage 1 complete: `run/stage1.txt`
- Stage 2 complete: `run/stage2.json`
- Stage 3 baselines + passes 1–2 complete: `run/stage3.baselines.txt`, `run/stage3.pass1.txt`, `run/stage3.pass1b.txt`, `run/stage3.pass2.txt`, `run/stage3.pass2b.txt`
- Every call recorded: `run/calls.jsonl`, `exchange/001..`, `timing.jsonl`

## How to continue in a new session

1. **Check if the run already finished:**
   Look for `exchange/DONE` and `run/english.md`, `run/interlinear.md`, `run/report.md`.
   If `exchange/DONE` exists, the run completed; only the audit (`reading.md`) remains.

2. **If interrupted during Stage 3 pass 3, Option A (full Stage 3 rerun, skips Stages 1 & 2):**
   Re-run `run_cps.py` via `run_workflow` (after defining `kavi-model`). `run_cps.py` automatically backs up the incomplete `exchange/` and `run/` directories and resumes with `--stage1-from` and `--stage2-from`, skipping Stages 1 and 2 completely.

3. **If interrupted during Stage 3 pass 3, Option B (zero model calls, build pages from completed Stage 3 pass 2):**
   ```bash
   uv run kavi translate docs/eval/Catuṣpariṣatsūtra-loops/neon-as-model/2026-12-12/cps-sections-1-21.md \
     --lang sa \
     --stage1-from docs/eval/Catuṣpariṣatsūtra-loops/neon-as-model/2026-12-12/run/stage1.txt \
     --stage2-from docs/eval/Catuṣpariṣatsūtra-loops/neon-as-model/2026-12-12/run/stage2.json \
     --stage3-from docs/eval/Catuṣpariṣatsūtra-loops/neon-as-model/2026-12-12/run/stage3.pass2b.txt \
     --keep docs/eval/Catuṣpariṣatsūtra-loops/neon-as-model/2026-12-12/run-from-pass2 \
     -o docs/eval/Catuṣpariṣatsūtra-loops/neon-as-model/2026-12-12/run-from-pass2/out.md
   ```
   (And note that `run/calls.jsonl` has all calls up to the interruption if replaying via `answer_from_record.py`.)
