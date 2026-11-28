#!/bin/bash
# Stage 3 loop, design D1 (the Stage 3 of the code as built in phase D, with kept names left out of its glossary line), iteration 1 (gemma4:26b-mlx, thinking ON for Stage 3), on the FROZEN
# Stage 1 text and the FROZEN Stage 2 file (`frozen/`): the draft and up to six refine passes with the judge. Run by me with `bash commands.sh`. Every step is timed and logged.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/stage3/gemma-26b/D1/i1"
F="$L/frozen"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
REF="docs/eval/Prajñāpāramitāhṛdayasūtra-ref.md"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $L/timing.jsonl"

$W --step "stage 3 D1 i1 prompt" --stage 3 --kind other --model gemma4:26b-mlx --output "$I/prompt.txt" -- \
  uv run kavi prompt --stage 3 "$SRC" --lang sa --model gemma4:26b-mlx --stage1-from "$F/stage1.txt" --stage2-from "$F/stage2.json" -o "$I/prompt.txt"

$W --step "stage 3 D1 i1 run (draft + refine passes + judge; thinking on)" --stage 3 --kind kavi --model gemma4:26b-mlx --output "$I/run" -- \
  uv run kavi translate "$SRC" --lang sa --model gemma4:26b-mlx --stage1-from "$F/stage1.txt" --stage2-from "$F/stage2.json" --until 3 --think3 on --no-cache \
  --keep "$I/run" -o "$I/run/out.md" > "$I/run.stdout.txt" 2>&1
echo "exit $?" >> "$I/run.stdout.txt"
touch "$I/done"
