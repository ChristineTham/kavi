#!/bin/bash
# Stage 2 iteration 12 (gemma4:26b-mlx): the code of S10 (S9 with the compound re-ask narrowed and made explicit: iteration 11's call left all nine glosses unchanged because the instruction
# let the model keep a gloss that "already reads as English"; the call now goes only to compounds whose gloss ends in a noun of action or state with nothing relating it to the words before it,
# once the glossary's renderings of the members are set aside, and says: put that word first and join the rest with "of"), thinking OFF, parse policy auto = lexicon (strict), temperature 0.
# Run by me with `bash commands.sh`. Every step is timed and logged.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/stage2/gemma-26b/i12"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $L/timing.jsonl"

$W --step "stage 2 i12 prompt" --stage 2 --kind other --model gemma4:26b-mlx --output "$I/prompt.txt" -- \
  uv run kavi prompt --stage 2 "$SRC" --lang sa --model gemma4:26b-mlx --think2 off -o "$I/prompt.txt"

$W --step "stage 2 i12 run (thinking off; code S10 = S9 with the compound call narrowed and explicit; parse policy lexicon strict)" --stage 2 --kind kavi --model gemma4:26b-mlx --output "$I/run" -- \
  uv run kavi translate "$SRC" --lang sa --model gemma4:26b-mlx --until 2 --think2 off --no-cache --keep "$I/run" -o "$I/run/lines123.md" \
  > "$I/run.stdout.txt" 2>&1
echo "exit $?" >> "$I/run.stdout.txt"
touch "$I/done"
