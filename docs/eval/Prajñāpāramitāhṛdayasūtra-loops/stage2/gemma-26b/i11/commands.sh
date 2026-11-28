#!/bin/bash
# Stage 2 iteration 11 (gemma4:26b-mlx): the code of S9 (S8 with N31, the reviewer's change from iteration 10: after the main call, the compound words whose gloss is two words or more with nothing
# relating them are asked again once, in a short second call about those words alone; an answer that differs and carries a relating word is kept), thinking OFF, parse policy auto = lexicon (strict),
# temperature 0. Run by me with `bash commands.sh`. Every step is timed and logged. The Stage 1 loop's edits are in the working tree, read by no Stage 2 path.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/stage2/gemma-26b/i11"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $L/timing.jsonl"

$W --step "stage 2 i11 prompt" --stage 2 --kind other --model gemma4:26b-mlx --output "$I/prompt.txt" -- \
  uv run kavi prompt --stage 2 "$SRC" --lang sa --model gemma4:26b-mlx --think2 off -o "$I/prompt.txt"

$W --step "stage 2 i11 run (thinking off; code S9 = S8 + the compound glosses asked again; parse policy lexicon strict)" --stage 2 --kind kavi --model gemma4:26b-mlx --output "$I/run" -- \
  uv run kavi translate "$SRC" --lang sa --model gemma4:26b-mlx --until 2 --think2 off --no-cache --keep "$I/run" -o "$I/run/lines123.md" \
  > "$I/run.stdout.txt" 2>&1
echo "exit $?" >> "$I/run.stdout.txt"
touch "$I/done"
