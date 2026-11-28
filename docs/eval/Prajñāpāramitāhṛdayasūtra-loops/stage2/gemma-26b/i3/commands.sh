#!/bin/bash
# Stage 2 iteration 3 (gemma4:26b-mlx): the code of S2 (the prompt's new wording and the `form` field, the aligner that refuses a joined echo and
# the pass that asks again naming the missing words, glossary terms across adjacent members, the model's own parse standing against its gloss, and
# lexicon change 1), thinking OFF. Run by me with `bash commands.sh`. Every step is wrapped, timed and logged in timing.jsonl.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/stage2/gemma-26b/i3"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $L/timing.jsonl"

$W --step "stage 2 i3 prompt" --stage 2 --kind other --model gemma4:26b-mlx --output "$I/prompt.txt" -- \
  uv run kavi prompt --stage 2 "$SRC" --lang sa --model gemma4:26b-mlx --think2 off -o "$I/prompt.txt"

$W --step "stage 2 i3 run (thinking off; code S2)" --stage 2 --kind kavi --model gemma4:26b-mlx --output "$I/run" -- \
  uv run kavi translate "$SRC" --lang sa --model gemma4:26b-mlx --until 2 --think2 off --no-cache --keep "$I/run" -o "$I/run/lines123.md" \
  > "$I/run.stdout.txt" 2>&1
echo "exit $?" >> "$I/run.stdout.txt"
touch "$I/done"
