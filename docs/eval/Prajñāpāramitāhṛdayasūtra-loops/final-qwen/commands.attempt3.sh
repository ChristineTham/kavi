#!/bin/bash
# The plan's final run (J2) on the default model qwen3.8:27b-mlx: all three stages on the Heart Sūtra with the calibrated settings and no recorded stage (Stage 2 thinking off as calibrated; Stage 1 and
# Stage 3 thinking on; the parse policy `auto`, which is the lexicon's for Sanskrit), the model's own full context window, no cache. Its files are kept in `final-qwen/run`. Nothing is delivered from it:
# the author decides.
# Attempt 3, on Stage 3 design D6 (surgical edits grounded on Stage 2). Attempt 1 was cut off when an earlier session ended (`run-attempt1-cut-off/`); attempt 2 ran the D4 design and was stopped when the
# author asked for surgical edits (`run-attempt2-stopped/`, `commands.attempt2.sh`). Thinking calls get 32,768 tokens of headroom (in attempt 1 Stage 1's thinking overran 16,384).
# Started while D6 iteration 1 was with its reviewer: it is the final run only if that design stands as reviewed. Run by me with `bash commands.sh` (one kavi run at a time). Every step is timed and logged.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/final-qwen"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
T="$L/timing.jsonl"
LOG=".claude/skills/kavi-calibrate-text/scripts/log_step.py"

uptime > "$I/host-load-at-start.txt"; ps -Ao pcpu,comm -r | head -6 >> "$I/host-load-at-start.txt"
uv run python "$LOG" "$T" --step "final run (J2), attempt 3: all three stages on qwen3.8:27b-mlx, calibrated settings, Stage 3 design D6" --stage 3 --kind kavi --model qwen3.8:27b-mlx --output "$I/run" -- \
  sh -c "uv run kavi translate \"$SRC\" --lang sa --model qwen3.8:27b-mlx --think2 off --thinking-headroom 32768 --no-cache --keep \"$I/run\" -o \"$I/run/out.md\" > \"$I/run.stdout.txt\" 2>&1"
echo "exit $?" >> "$I/run.stdout.txt"
uptime > "$I/host-load-at-end.txt"
touch "$I/done"
