#!/bin/bash
# The plan's final run (J2) on the default model qwen3.8:27b-mlx, attempt 6: Stage 3 alone, on the code of Stage 3 design D6 as of iteration 5 (the judge's `says` question, a Check line the
# sentence already satisfies not shown, a mend that only adds takes almost nothing out, a cut or empty reply asked again; the alignment call off). Same Stage 1 text (qwen's, attempt 3) and same Stage 2 file
# (qwen's, attempt 4), given with --stage1-from and --stage2-from; 65,536 tokens of thinking room. Attempt 5 (`run-attempt5-iteration4-code/`) is the same run on iteration 4's code.
# Started while iteration 5 was with its reviewer: it is the final run only if that iteration stands as reviewed. Nothing is delivered from it: the author decides.
# Run by me with `bash commands.sh` (one kavi run at a time). Every step is timed and logged.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/final-qwen"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
T="$L/timing.jsonl"
LOG=".claude/skills/kavi-calibrate-text/scripts/log_step.py"

uptime > "$I/host-load-at-start.txt"; ps -Ao pcpu,comm -r | head -6 >> "$I/host-load-at-start.txt"
uv run python "$LOG" "$T" --step "final run (J2), attempt 6: Stage 3 on qwen3.8:27b-mlx on the code of D6 iteration 5 (Stage 1 and Stage 2 are qwen's from attempts 3 and 4), 65,536 tokens of thinking room" --stage 3 --kind kavi --model qwen3.8:27b-mlx --output "$I/run" -- \
  sh -c "uv run kavi translate \"$SRC\" --lang sa --model qwen3.8:27b-mlx --think2 off --thinking-headroom 65536 --no-cache --stage1-from \"$I/run-attempt3-server-restarted/stage1.txt\" --stage2-from \"$I/run-attempt4-edit-call-cut/stage2.json\" --keep \"$I/run\" -o \"$I/run/out.md\" > \"$I/run.stdout.txt\" 2>&1"
echo "exit $?" >> "$I/run.stdout.txt"
uptime > "$I/host-load-at-end.txt"
touch "$I/done"
