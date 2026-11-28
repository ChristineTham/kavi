#!/bin/bash
# Stage 1 iteration 3 (gemma4:26b-mlx): P2 = P1 + the changes of i2/changes.md (a backticked name unwrapped after the reply and the names paragraph said positively; the paragraph on · says a list is a list
# and otherwise the last member is the thing named; members shown across a vowel junction, the ablative of a pronoun and an -m junction of two long words split; rule 6 on verbless sentences; sma{past};
# the paragraph ends kept), on the lexicon of S10; thinking ON (sampled as the model's makers say, seed 20261114), one call. Run by me with `bash commands.sh`. Every step is timed and logged.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
I="$L/stage1/gemma-26b/i3"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $L/timing.jsonl"

$W --step "stage 1 i3 prompt (P2)" --stage 1 --kind other --model gemma4:26b-mlx --output "$I/prompt.txt" -- \
  uv run kavi prompt --stage 1 "$SRC" --lang sa --model gemma4:26b-mlx --think1 on -o "$I/prompt.txt"

$W --step "stage 1 i3 run (thinking on, sampled; P2)" --stage 1 --kind kavi --model gemma4:26b-mlx --output "$I/run" -- \
  uv run kavi translate "$SRC" --lang sa --model gemma4:26b-mlx --until 1 --think1 on --no-cache --keep "$I/run" -o "$I/run/lines.md" \
  > "$I/run.stdout.txt" 2>&1
echo "exit $?" >> "$I/run.stdout.txt"
touch "$I/done"
