#!/bin/bash
# The pages after the mend of the line-finishing conventions (the author, 2026-11-28: "Yes, mend them"), with no model call:
#   1. Stage 2 again from its thirteen recorded replies (run-stage2/calls.jsonl) through the mended code: the glosses as the model wrote them
#      (no "primary primary cause") and the model's own choice of candidate, into run-stage2-mended/;
#   2. the pages from Stage 1's recorded text, that Stage 2 and Stage 3's judged lines (run-final/stage3.pass2b.txt), into run-mended/.
# The code is code-snapshot-3/ (the working tree after the mend).
cd /Users/christie/Repositories/Pali/kavi || exit 1
R="docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25"
SRC="/Users/christie/Repositories/Sanskrit/nagarjuna/texts/romanized/mulamadhyamakakarika-ye-2011.md"
C="$PWD/$R/code-snapshot-3"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $R/timing.jsonl"
rm -rf "$R/exchange-stage2-replay" "$R/run-stage2-mended" "$R/exchange-mended" "$R/run-mended"
( env PYTHONPATH="$C" uv run python "$C/kavi_agent.py" run "$SRC" --lang sa --data-dir "$PWD/data" --until 2 --parse-policy model \
    --exchange "$R/exchange-stage2-replay" --keep "$R/run-stage2-mended" -o "$R/run-stage2-mended/out.md" > "$R/checks/mend/stage2-replay.stdout.txt" 2>&1 ) &
sleep 25
$W --step "Stage 2 again from its recorded replies through the mended code (no model)" --stage 2 --kind other --output "$R/run-stage2-mended" -- \
  env PYTHONPATH="$C" uv run python "$C/answer_from_record.py" "$R/exchange-stage2-replay" "$R/run-stage2/calls.jsonl"
wait
$W --step "the pages from the recorded Stage 1, the replayed Stage 2 and Stage 3's judged lines through the mended code (no model)" --stage 3 --kind other --output "$R/run-mended" -- \
  env PYTHONPATH="$C" uv run python "$C/kavi_agent.py" run "$SRC" --lang sa --data-dir "$PWD/data" --parse-policy model \
    --stage1-from "$R/run-stage1/stage1.txt" --stage2-from "$R/run-stage2-mended/stage2.json" --stage3-from "$R/run-final/stage3.pass2b.txt" \
    --exchange "$R/exchange-mended" --keep "$R/run-mended" -o "$R/run-mended/out.md"
