#!/bin/bash
# Stage 3 alone, again, on the rerun's own Stage 1 and Stage 2 (qwen3.8:27b-mlx, 2026-11-22), with the mended Stage 3 code (design D6, iteration 6: `stage3/gemma-26b/D6/i6/changes.md`).
# The author: "Yes, mend them" (to "Mend the two Stage 3 faults and run Stage 3 again on this draw?"). Nothing is delivered from it and nothing is committed.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
R="$L/rerun-2026-11-22"
SRC="$R/source/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
T="$L/timing.jsonl"
LOG=".claude/skills/kavi-calibrate-text/scripts/log_step.py"

rm -f "$R/done-stage3-mended"
uptime > "$R/host-load-at-start.stage3-mended.txt"
uv run python "$LOG" "$T" --step "rerun, Stage 3 alone on the mended code (D6 iteration 6) on the rerun's Stage 1 and Stage 2, qwen3.8:27b-mlx" --stage 3 --kind kavi --model qwen3.8:27b-mlx --output "$R/run-stage3-mended" -- \
  sh -c "uv run kavi translate \"$SRC\" --lang sa --model qwen3.8:27b-mlx --think2 off --thinking-headroom 65536 --no-cache --stage1-from \"$R/run/stage1.txt\" --stage2-from \"$R/run/stage2.json\" --keep \"$R/run-stage3-mended\" -o \"$R/run-stage3-mended/out.md\" > \"$R/run-stage3-mended.stdout.txt\" 2>&1"
echo "exit $?" >> "$R/run-stage3-mended.stdout.txt"
uptime > "$R/host-load-at-end.stage3-mended.txt"
touch "$R/done-stage3-mended"
