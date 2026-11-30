#!/bin/bash
# The recorded replies of the Heart Sūtra's kept runs put through the code as it stands after the changes of 2026-11-28 (the junction marks, the two lexicon
# (2026-11-29) The same as checks/stage3-replays/replays.sh, but the Heart's source is the copy kept beside this script: the file in the dsbc
# repository was re-laid out on 2026-11-29 (uncommitted there), and a replay of a recorded run needs the text the run had (dsbc HEAD, 552c978).
# rules, an edit's ground named as the text writes a fused word), with no model: each must give the lines the code gave before (D6/i6's replays).
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
D="$L/stage3/gemma-26b/D6"
O="docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25/final/checks/stage3-replays"
SRC="docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25/final/checks/heart-source-at-dsbc-HEAD/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
EMENDED="$L/rerun-2026-11-22/source/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
OLDG=".claude/snapshots/glossary-pre-heart-notes-2026-11-22/sanskrit.txt"
RP=".claude/skills/kavi-stage3-loop/scripts/replay_stage3.py"
uv run python $RP "$SRC" "$L/frozen/stage1.txt" "$L/frozen/stage2.json" "$D/i5/run/calls.jsonl" --keep "$O/replay-of-i5" --glossary $OLDG > "$O/replay-of-i5.stdout.txt" 2>&1
uv run python $RP "$SRC" "$L/final-qwen/run/stage1.txt" "$L/final-qwen/run/stage2.json" "$L/final-qwen/run/calls.jsonl" --keep "$O/replay-of-final" --glossary $OLDG > "$O/replay-of-final.stdout.txt" 2>&1
uv run python $RP "$EMENDED" "$L/rerun-2026-11-22/run/stage1.txt" "$L/rerun-2026-11-22/run/stage2.json" "$L/rerun-2026-11-22/run/calls.jsonl" --keep "$O/replay-of-rerun" > "$O/replay-of-rerun.stdout.txt" 2>&1
for n in replay-of-i5 replay-of-final replay-of-rerun; do
  echo "== $n against D6/i6/$n"
  for f in stage3.baselines.txt stage3.pass1.txt stage3.pass1b.txt stage3.pass2.txt stage3.pass2b.txt stage3.pass3.txt stage3.pass3b.txt stage3.txt interlinear.md english.md; do
    if [ -f "$D/i6/$n/$f" ] && [ -f "$O/$n/$f" ]; then cmp -s "$D/i6/$n/$f" "$O/$n/$f" && echo "same: $f" || echo "DIFFERS: $f"; elif [ -f "$D/i6/$n/$f" ] || [ -f "$O/$n/$f" ]; then echo "in one only: $f"; fi
  done
done
