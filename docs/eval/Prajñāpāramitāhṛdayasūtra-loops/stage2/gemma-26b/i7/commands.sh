#!/bin/bash
# Stage 2 iteration 7 (gemma4:26b-mlx): the code of S5 (S4 with: the parse policy made strict (`lexicon` keeps the lexicon's first candidate for every word; `words` is the S4
# behaviour), rule 2's compound sentence restored (N20), the particles' own senses (`SENSES`: yāvat "up to, as far as; as long as", na "not; no" ...), and the twin merge across a
# noun's stem form (lexicon change 16)), thinking OFF, parse policy auto = lexicon. Run by me with `bash commands.sh`; nothing else runs while it does. Every step is timed and logged.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/stage2/gemma-26b/i7"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $L/timing.jsonl"

$W --step "stage 2 i7 prompt" --stage 2 --kind other --model gemma4:26b-mlx --output "$I/prompt.txt" -- \
  uv run kavi prompt --stage 2 "$SRC" --lang sa --model gemma4:26b-mlx --think2 off -o "$I/prompt.txt"

$W --step "stage 2 i7 run (thinking off; code S5, parse policy lexicon strict)" --stage 2 --kind kavi --model gemma4:26b-mlx --output "$I/run" -- \
  uv run kavi translate "$SRC" --lang sa --model gemma4:26b-mlx --until 2 --think2 off --no-cache --keep "$I/run" -o "$I/run/lines123.md" \
  > "$I/run.stdout.txt" 2>&1
echo "exit $?" >> "$I/run.stdout.txt"
touch "$I/done"
