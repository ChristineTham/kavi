#!/bin/bash
# The plan's final run (J2) on the default model qwen3.8:27b-mlx, attempt 4: the Heart Sūtra with the calibrated settings (Stage 2 thinking off; Stage 1 and Stage 3 thinking on; the parse policy `auto`,
# which is the lexicon's for Sanskrit), the model's own full context window, no cache, Stage 3 design D6 as of iteration 4. Its files are kept in `final-qwen/run`. Nothing is delivered from it: the author decides.
# Stage 1 is NOT run again: it is the text qwen wrote in attempt 3 (`run-attempt3-server-restarted/stage1.txt`, 1,311 s on 2026-11-21, the same code and prompt), given with --stage1-from. Stage 2 and
# Stage 3 run here. Attempt 1 was cut off when an earlier session ended; attempt 2 ran the D4 design and was stopped; attempt 3 was lost in Stage 2 when the Ollama app updated itself and restarted its server.
# Started while D6 iteration 4 was with its reviewer: it is the final run only if that design stands as reviewed. Run by me with `bash commands.sh` (one kavi run at a time). Every step is timed and logged.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/final-qwen"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
T="$L/timing.jsonl"
LOG=".claude/skills/kavi-calibrate-text/scripts/log_step.py"

uptime > "$I/host-load-at-start.txt"; ps -Ao pcpu,comm -r | head -6 >> "$I/host-load-at-start.txt"
uv run python "$LOG" "$T" --step "final run (J2), attempt 4: Stage 2 and Stage 3 on qwen3.8:27b-mlx (Stage 1 is attempt 3's qwen text), calibrated settings, Stage 3 design D6 iteration 4" --stage 3 --kind kavi --model qwen3.8:27b-mlx --output "$I/run" -- \
  sh -c "uv run kavi translate \"$SRC\" --lang sa --model qwen3.8:27b-mlx --think2 off --thinking-headroom 32768 --no-cache --stage1-from \"$I/run-attempt3-server-restarted/stage1.txt\" --keep \"$I/run\" -o \"$I/run/out.md\" > \"$I/run.stdout.txt\" 2>&1"
echo "exit $?" >> "$I/run.stdout.txt"
uptime > "$I/host-load-at-end.txt"
touch "$I/done"
