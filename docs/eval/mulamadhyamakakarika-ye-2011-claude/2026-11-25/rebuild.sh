#!/bin/bash
# The final pages: the recorded Stage 3 replies of this run (passes 1 and 2) put through the mended code (code-snapshot-2/), with no model call.
# --stage3-passes counts the passes AFTER the first (the last pass is 1 + N), so 1 ends the run after pass 2, where the record ends.
# Usage: bash rebuild.sh        (it starts the run in the background of this script and feeds it the recorded replies)
cd /Users/christie/Repositories/Pali/kavi || exit 1
R="docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25"
SRC="/Users/christie/Repositories/Sanskrit/nagarjuna/texts/romanized/mulamadhyamakakarika-ye-2011.md"
C="$PWD/$R/code-snapshot-2"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $R/timing.jsonl"
rm -rf "$R/exchange-stage3-replay" "$R/run-final"
( env PYTHONPATH="$C" uv run python "$C/kavi_agent.py" run "$SRC" --lang sa --data-dir "$PWD/data" --parse-policy model --stage3-passes 1 \
    --stage1-from "$R/run-stage1/stage1.txt" --stage2-from "$R/run-stage2/stage2.model-choice.json" \
    --exchange "$R/exchange-stage3-replay" --keep "$R/run-final" -o "$R/run-final/out.md" > "$R/checks/rebuild/driver.stdout.txt" 2>&1 ) &
sleep 20
$W --step "the final pages rebuilt from the recorded Stage 3 replies through the mended code (no model)" --stage 3 --kind other --output "$R/run-final" -- \
  env PYTHONPATH="$C" uv run python "$C/answer_from_record.py" "$R/exchange-stage3-replay" "$R/checks/rebuild/calls-live-17.jsonl"
wait
