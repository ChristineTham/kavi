#!/bin/bash
# Stage 2 iteration 2 (gemma4:26b-mlx): the code of iteration 1 (S1) unchanged, thinking ON (sampled as the model's makers say,
# fixed seed), to measure what thinking does to the choice of parse. Run by me with `bash commands.sh`, not by a runner subagent:
# the run is one command and its numbers are in run.json. Every step is wrapped, timed and logged in timing.jsonl.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/stage2/gemma-26b/i2"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $L/timing.jsonl"

$W --step "stage 2 i2 prompt" --stage 2 --kind other --model gemma4:26b-mlx --output "$I/prompt.txt" -- \
  uv run kavi prompt --stage 2 "$SRC" --lang sa --model gemma4:26b-mlx --think2 on -o "$I/prompt.txt"

$W --step "stage 2 i2 run (thinking on, sampled; code S1)" --stage 2 --kind kavi --model gemma4:26b-mlx --output "$I/run" -- \
  uv run kavi translate "$SRC" --lang sa --model gemma4:26b-mlx --until 2 --think2 on --no-cache --keep "$I/run" -o "$I/run/lines123.md" \
  > "$I/run.stdout.txt" 2>&1
echo "exit $?" >> "$I/run.stdout.txt"
touch "$I/done"
