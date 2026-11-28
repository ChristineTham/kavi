#!/bin/bash
# The plan's final run (J2) on the default model qwen3.8:27b-mlx, attempt 5: Stage 3 alone, again, with more room to think. In attempt 4 the edit call of Stage 3 thought for 117,000 characters and its
# answer was cut at the output limit after seven edits (`run-attempt4-edit-call-cut/`): the sentences after 8.1 were never reached. Same code (Stage 3 design D6 as of iteration 4), same Stage 1 text (qwen's,
# attempt 3) and same Stage 2 file (qwen's, attempt 4), given with --stage1-from and --stage2-from; the one setting changed is --thinking-headroom, 65,536 instead of 32,768. Files in `final-qwen/run`.
# Nothing is delivered from it: the author decides. Run by me with `bash commands.sh` (one kavi run at a time). Every step is timed and logged.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/final-qwen"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
T="$L/timing.jsonl"
LOG=".claude/skills/kavi-calibrate-text/scripts/log_step.py"

uptime > "$I/host-load-at-start.txt"; ps -Ao pcpu,comm -r | head -6 >> "$I/host-load-at-start.txt"
uv run python "$LOG" "$T" --step "final run (J2), attempt 5: Stage 3 on qwen3.8:27b-mlx again with 65,536 tokens of thinking room (Stage 1 and Stage 2 are qwen's from attempts 3 and 4), Stage 3 design D6 iteration 4" --stage 3 --kind kavi --model qwen3.8:27b-mlx --output "$I/run" -- \
  sh -c "uv run kavi translate \"$SRC\" --lang sa --model qwen3.8:27b-mlx --think2 off --thinking-headroom 65536 --no-cache --stage1-from \"$I/run-attempt3-server-restarted/stage1.txt\" --stage2-from \"$I/run-attempt4-edit-call-cut/stage2.json\" --keep \"$I/run\" -o \"$I/run/out.md\" > \"$I/run.stdout.txt\" 2>&1"
echo "exit $?" >> "$I/run.stdout.txt"
uptime > "$I/host-load-at-end.txt"
touch "$I/done"
