#!/bin/bash
# Stage 3 loop, design D4 (see ../design.md), iteration 2 (gemma4:26b-mlx, thinking ON for Stage 3), on the FROZEN Stage 1 text and the FROZEN Stage 2 file (`frozen/`):
# the draft, the baselines (the free translation's own sentences), their judge, and up to three check-driven refine passes with the judge. Run by me with `bash commands.sh`.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/stage3/gemma-26b/D4/i2"
F="$L/frozen"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $L/timing.jsonl"

$W --step "stage 3 D4 i2 prompt" --stage 3 --kind other --model gemma4:26b-mlx --output "$I/prompt.txt" -- \
  uv run kavi prompt --stage 3 "$SRC" --lang sa --model gemma4:26b-mlx --stage1-from "$F/stage1.txt" --stage2-from "$F/stage2.json" -o "$I/prompt.txt"

$W --step "stage 3 D4 i2 run (draft + baselines + judge + check-driven refine passes; thinking on)" --stage 3 --kind kavi --model gemma4:26b-mlx --output "$I/run" -- \
  uv run kavi translate "$SRC" --lang sa --model gemma4:26b-mlx --stage1-from "$F/stage1.txt" --stage2-from "$F/stage2.json" --until 3 --think3 on --no-cache \
  --keep "$I/run" -o "$I/run/out.md" > "$I/run.stdout.txt" 2>&1
echo "exit $?" >> "$I/run.stdout.txt"
touch "$I/done"
