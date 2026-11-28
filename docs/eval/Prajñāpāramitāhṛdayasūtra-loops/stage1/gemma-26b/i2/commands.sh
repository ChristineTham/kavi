#!/bin/bash
# Stage 1 iteration 2 (gemma4:26b-mlx): P1 = P0 + the changes of i1/changes.md (compounds, names and consonant junctions shown in place with the glossary's renderings in braces,
# sentence ends kept as full stops, the case word of a name in an oblique case, a formula of invocation addressed to the one invoked, a name left out of the glossary line, the rules 1, 4 and 6
# extended, a glossary stem left in the reply replaced by its rendering), on the lexicon of S7 (the Stage 2 loop's); thinking ON (sampled as the model's makers say, seed 20261114), one call.
# Run by me with `bash commands.sh`; nothing else runs while it does. Every step is timed and logged in timing.jsonl. (The prompt of P1 was saved before, as i2/prompt.txt; this
# script builds it again to prove that the run was given that prompt: the two must be identical.)
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/stage1/gemma-26b/i2"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $L/timing.jsonl"

$W --step "stage 1 i2 prompt again (P1, to compare with the saved one)" --stage 1 --kind other --model gemma4:26b-mlx --output "$I/prompt.run.txt" -- \
  uv run kavi prompt --stage 1 "$SRC" --lang sa --model gemma4:26b-mlx --think1 on -o "$I/prompt.run.txt"
cmp "$I/prompt.txt" "$I/prompt.run.txt" && echo "prompt identical to the saved P1" || echo "PROMPT DIFFERS from the saved P1"

$W --step "stage 1 i2 run (thinking on, sampled; P1)" --stage 1 --kind kavi --model gemma4:26b-mlx --output "$I/run" -- \
  uv run kavi translate "$SRC" --lang sa --model gemma4:26b-mlx --until 1 --think1 on --no-cache --keep "$I/run" -o "$I/run/lines.md" \
  > "$I/run.stdout.txt" 2>&1
echo "exit $?" >> "$I/run.stdout.txt"
touch "$I/done"
