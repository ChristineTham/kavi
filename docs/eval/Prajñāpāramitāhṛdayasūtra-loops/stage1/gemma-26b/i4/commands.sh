#!/bin/bash
# Stage 1 iteration 4 (gemma4:26b-mlx): P3 = P2 + the changes of i3/changes.md (yāvat{and so forth up to} where it closes a list, a plural compound of four members or more joined by + as a list,
# square brackets taken off a supplied word after the reply), on the lexicon of S10; thinking ON (sampled as the model's makers say, seed 20261114), one call. Run by me with `bash commands.sh`.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/stage1/gemma-26b/i4"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $L/timing.jsonl"

$W --step "stage 1 i4 prompt (P3)" --stage 1 --kind other --model gemma4:26b-mlx --output "$I/prompt.txt" -- \
  uv run kavi prompt --stage 1 "$SRC" --lang sa --model gemma4:26b-mlx --think1 on -o "$I/prompt.txt"

$W --step "stage 1 i4 run (thinking on, sampled; P3)" --stage 1 --kind kavi --model gemma4:26b-mlx --output "$I/run" -- \
  uv run kavi translate "$SRC" --lang sa --model gemma4:26b-mlx --until 1 --think1 on --no-cache --keep "$I/run" -o "$I/run/lines.md" \
  > "$I/run.stdout.txt" 2>&1
echo "exit $?" >> "$I/run.stdout.txt"
touch "$I/done"
