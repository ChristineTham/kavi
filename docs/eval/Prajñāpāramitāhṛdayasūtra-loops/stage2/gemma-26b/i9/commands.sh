#!/bin/bash
# Stage 2 iteration 9 (gemma4:26b-mlx): the code of S7 (S6 with: lexicon change 19, a negated abstract in -tva or -tā takes the abstract's gender (amithyatva is neuter); N29, a numeral
# member shows its English number (tri "three")), thinking OFF, parse policy auto = lexicon (strict), temperature 0 (the non-thinking calls are greedy, so a second run on this prompt would give
# the same answer: the stability of a gloss is its stability under changes of the prompt, which the runs of iterations 4 to 9 show). The Stage 1 loop's edits (stage1.py, the hint builders of
# pipeline.py) are in the working tree but no Stage 2 code path reads them. Run by me with `bash commands.sh`. Every step is timed and logged.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/stage2/gemma-26b/i9"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $L/timing.jsonl"

$W --step "stage 2 i9 prompt" --stage 2 --kind other --model gemma4:26b-mlx --output "$I/prompt.txt" -- \
  uv run kavi prompt --stage 2 "$SRC" --lang sa --model gemma4:26b-mlx --think2 off -o "$I/prompt.txt"

$W --step "stage 2 i9 run (thinking off; code S7, parse policy lexicon strict)" --stage 2 --kind kavi --model gemma4:26b-mlx --output "$I/run" -- \
  uv run kavi translate "$SRC" --lang sa --model gemma4:26b-mlx --until 2 --think2 off --no-cache --keep "$I/run" -o "$I/run/lines123.md" \
  > "$I/run.stdout.txt" 2>&1
echo "exit $?" >> "$I/run.stdout.txt"
touch "$I/done"
