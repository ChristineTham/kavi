#!/bin/bash
# The Heart page delivered on 2026-11-23 (kavi-translate's first run, Claude as the model) rebuilt from that run's recorded replies through the code as it
# (2026-11-29) The same as checks/heart-claude-rebuild.sh, writing into final/checks/ so that the committed outputs of the earlier check stay as they are.
# stands, with no model: its pages and stage files must come out byte for byte. (That run took line 2 from the lexicon's first candidate, the default
# of its day, so --parse-policy lexicon is named here.)
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
RUN="$L/claude-as-model/2026-11-23"
O="docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25/final/checks/heart-claude-rebuild"
S=".claude/skills/kavi-translate/scripts"
SRC="$L/rerun-2026-11-22/source/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
rm -rf "$O/exchange" "$O/run"
( uv run python "$S/kavi_agent.py" run "$SRC" --lang sa --parse-policy lexicon --exchange "$O/exchange" --keep "$O/run" -o "$O/run/out.md" > "$O/driver.stdout.txt" 2>&1 ) &
sleep 15
uv run python "$S/answer_from_record.py" "$O/exchange" "$RUN/run/calls.jsonl" > "$O/feed.stdout.txt" 2>&1
wait
for f in interlinear.md english.md stage3.txt stage2.json stage1.txt; do cmp -s "$RUN/run/$f" "$O/run/$f" && echo "same: $f" || echo "DIFFERS: $f"; done
