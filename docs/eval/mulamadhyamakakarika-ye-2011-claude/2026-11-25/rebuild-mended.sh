#!/bin/bash
# The pages after the mend of the line-finishing conventions (the author, 2026-11-28: "Yes, mend them"), with no model call:
#   1. Stage 2 again from its thirteen recorded replies (run-stage2/calls.jsonl) through the mended code, each recorded answer given to the word it was
#      given for (checks/answer_stage2_by_word.py): the glosses as the model wrote them and the model's own choice of candidate, into run-stage2-mended/;
#   2. the pages from Stage 1's recorded text, that Stage 2 and Stage 3's judged lines (run-final/stage3.pass2b.txt), into run-mended/.
# The code is code-snapshot-4/ (the working tree of 2026-11-29, after the gloss line was mended and the simplify pass applied). The same build with the
# code of 2026-11-28 (code-snapshot-3/), whose line 3 still had nineteen damaged glosses, is kept in checks/mend/before-gloss-mend/ with its script.
cd /Users/christie/Repositories/Pali/kavi || exit 1
R="docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25"
SRC="/Users/christie/Repositories/Sanskrit/nagarjuna/texts/romanized/mulamadhyamakakarika-ye-2011.md"
C="$PWD/$R/code-snapshot-4"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $R/timing.jsonl"
for d in exchange-stage2-replay run-stage2-mended exchange-mended run-mended; do
  if [ -e "$R/$d" ]; then echo "$R/$d is there already: set it aside first"; exit 1; fi
done
( env PYTHONPATH="$C" uv run python "$C/kavi_agent.py" run "$SRC" --lang sa --data-dir "$PWD/data" --until 2 --parse-policy model \
    --exchange "$R/exchange-stage2-replay" --keep "$R/run-stage2-mended" -o "$R/run-stage2-mended/out.md" > "$R/checks/mend/stage2-replay.stdout.txt" 2>&1 ) &
sleep 25
$W --step "Stage 2 again from its recorded replies through the code of 2026-11-29, each answer to its own word (no model)" --stage 2 --kind other --output "$R/run-stage2-mended" -- \
  bash -c "env PYTHONPATH='$C' uv run python '$C/answer_stage2_by_word.py' '$R/exchange-stage2-replay' '$R/run-stage2/calls.jsonl' '$C/kavi_agent.py' > '$R/checks/mend/stage2-answers.stdout.txt' 2>&1"
wait
$W --step "the pages from the recorded Stage 1, the replayed Stage 2 and Stage 3's judged lines through the code of 2026-11-29 (no model)" --stage 3 --kind other --output "$R/run-mended" -- \
  env PYTHONPATH="$C" uv run python "$C/kavi_agent.py" run "$SRC" --lang sa --data-dir "$PWD/data" --parse-policy model \
    --stage1-from "$R/run-stage1/stage1.txt" --stage2-from "$R/run-stage2-mended/stage2.json" --stage3-from "$R/run-final/stage3.pass2b.txt" \
    --exchange "$R/exchange-mended" --keep "$R/run-mended" -o "$R/run-mended/out.md"
