#!/bin/bash
# The plan's final run (J2) on the default model qwen3.8:27b-mlx: all three stages on the Heart Sūtra with the calibrated settings and no recorded stage (Stage 2 thinking off as calibrated; Stage 1 and Stage 3 thinking on;
# the strict parse policy is `auto`, which is the lexicon's for Sanskrit), the model's own full context window, no cache. Its files are kept in `final-qwen/run`. Nothing is delivered from it: the author decides.
# Attempt 2 (attempt 1 was cut off when the earlier session ended; its files are in `run-attempt1-cut-off/`; in it Stage 1's thinking overran the default headroom of 16,384 tokens and the call was asked again
# without thinking, so attempt 2 gives thinking calls 32,768 tokens of headroom: `--thinking-headroom 32768`).
# Run by me with `bash commands.sh`, after D4 iteration 2 has been reviewed (one kavi run at a time). Every step is timed and logged.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/final-qwen"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $L/timing.jsonl"

$W --step "final run (J2): all three stages on qwen3.8:27b-mlx, calibrated settings" --stage 3 --kind kavi --model qwen3.8:27b-mlx --output "$I/run" -- \
  uv run kavi translate "$SRC" --lang sa --model qwen3.8:27b-mlx --think2 off --thinking-headroom 32768 --no-cache --keep "$I/run" -o "$I/run/out.md" > "$I/run.stdout.txt" 2>&1
echo "exit $?" >> "$I/run.stdout.txt"
touch "$I/done"
