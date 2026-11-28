#!/bin/bash
# Stage 2 iteration 8 (gemma4:26b-mlx): the code of S6 (S5 with: a particle glossed by a verb takes the table's sense (N23, eva "indeed"); a table particle shows its own sense alone (N24); a misspelt
# one-word glossary rendering is mended inside a longer gloss (N27); lexicon change 17 (an m-junction pair: satyam + amithyatvāt) and 18 (a numeral-first compound the dictionary lists is expanded:
# tryadhva is tri + adhvan)), thinking OFF, parse policy auto = lexicon (strict). Run by me with `bash commands.sh`. Every step is timed and logged.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/stage2/gemma-26b/i8"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $L/timing.jsonl"

$W --step "stage 2 i8 prompt" --stage 2 --kind other --model gemma4:26b-mlx --output "$I/prompt.txt" -- \
  uv run kavi prompt --stage 2 "$SRC" --lang sa --model gemma4:26b-mlx --think2 off -o "$I/prompt.txt"

$W --step "stage 2 i8 run (thinking off; code S6, parse policy lexicon strict)" --stage 2 --kind kavi --model gemma4:26b-mlx --output "$I/run" -- \
  uv run kavi translate "$SRC" --lang sa --model gemma4:26b-mlx --until 2 --think2 off --no-cache --keep "$I/run" -o "$I/run/lines123.md" \
  > "$I/run.stdout.txt" 2>&1
echo "exit $?" >> "$I/run.stdout.txt"
touch "$I/done"
