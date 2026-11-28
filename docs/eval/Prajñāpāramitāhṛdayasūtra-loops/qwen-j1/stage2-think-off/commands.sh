#!/bin/bash
# J1 (plan): the default model qwen3.8:27b-mlx measured at its full context window, Stage 2 alone (thinking OFF, the setting calibrated on gemma), on the code of S10 (strict parse policy, the compound call):
# time, tokens, and the model's own numbers against the lexicon's first candidate (the policy check), and its glosses against the reference. Run by me with `bash commands.sh`.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/qwen-j1/stage2-think-off"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $L/timing.jsonl"

$W --step "J1 qwen3.8:27b-mlx stage 2 run (thinking off, strict parse policy, the compound call)" --stage 2 --kind kavi --model qwen3.8:27b-mlx --output "$I/run" -- \
  uv run kavi translate "$SRC" --lang sa --model qwen3.8:27b-mlx --until 2 --think2 off --no-cache --keep "$I/run" -o "$I/run/lines123.md" \
  > "$I/run.stdout.txt" 2>&1
echo "exit $?" >> "$I/run.stdout.txt"
touch "$I/done"
