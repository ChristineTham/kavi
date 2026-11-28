#!/bin/bash
# D6 iteration 6: the recorded replies of three kept runs put through the mended Stage 3 code, with no model (a check of the code, never a result).
#   replay-of-i5:     iteration 5's reviewed run on gemma (the frozen Stage 1 and Stage 2): the kept lines must be the same as that run's.
#   replay-of-final:  the final run on qwen (attempt 6, the delivered pages): the same.
#   replay-of-rerun:  the rerun of 2026-11-22, whose copy reply ran on: every sentence must now have the free translation's own words.
# The first two with the glossary as it was when they ran (six lines were added on 2026-11-22); the third with the glossary as it is and the emended source.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
D="$L/stage3/gemma-26b/D6"
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
EMENDED="$L/rerun-2026-11-22/source/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
OLDG=".claude/snapshots/glossary-pre-heart-notes-2026-11-22/sanskrit.txt"
RP=".claude/skills/kavi-stage3-loop/scripts/replay_stage3.py"
T="$L/timing.jsonl"
LOG=".claude/skills/kavi-calibrate-text/scripts/log_step.py"

uv run python "$LOG" "$T" --step "stage 3 D6 i6: replay of iteration 5's recorded replies (gemma) through the mended code" --stage 3 --kind other --output "$D/i6/replay-of-i5" -- \
  sh -c "uv run python $RP \"$SRC\" \"$L/frozen/stage1.txt\" \"$L/frozen/stage2.json\" \"$D/i5/run/calls.jsonl\" --keep \"$D/i6/replay-of-i5\" --glossary $OLDG > \"$D/i6/replay-of-i5.stdout.txt\" 2>&1"
uv run python "$LOG" "$T" --step "stage 3 D6 i6: replay of the final run's recorded replies (qwen, attempt 6) through the mended code" --stage 3 --kind other --output "$D/i6/replay-of-final" -- \
  sh -c "uv run python $RP \"$SRC\" \"$L/final-qwen/run/stage1.txt\" \"$L/final-qwen/run/stage2.json\" \"$L/final-qwen/run/calls.jsonl\" --keep \"$D/i6/replay-of-final\" --glossary $OLDG > \"$D/i6/replay-of-final.stdout.txt\" 2>&1"
uv run python "$LOG" "$T" --step "stage 3 D6 i6: replay of the rerun's recorded replies (qwen, the copy reply that ran on) through the mended code" --stage 3 --kind other --output "$D/i6/replay-of-rerun" -- \
  sh -c "uv run python $RP \"$EMENDED\" \"$L/rerun-2026-11-22/run/stage1.txt\" \"$L/rerun-2026-11-22/run/stage2.json\" \"$L/rerun-2026-11-22/run/calls.jsonl\" --keep \"$D/i6/replay-of-rerun\" > \"$D/i6/replay-of-rerun.stdout.txt\" 2>&1"

for pair in "i5/run:i6/replay-of-i5" "../../../final-qwen/run:i6/replay-of-final"; do
  old="$D/${pair%%:*}"; new="$D/${pair##*:}"
  echo "== $new against the recorded run"
  for f in stage3.baselines.txt stage3.pass1.txt stage3.pass1b.txt stage3.pass2.txt stage3.pass2b.txt stage3.pass3.txt stage3.pass3b.txt stage3.txt; do
    if [ -f "$old/$f" ] && [ -f "$new/$f" ]; then cmp -s "$old/$f" "$new/$f" && echo "same: $f" || echo "DIFFERS: $f"; elif [ -f "$old/$f" ] || [ -f "$new/$f" ]; then echo "in one only: $f"; fi
  done
done
