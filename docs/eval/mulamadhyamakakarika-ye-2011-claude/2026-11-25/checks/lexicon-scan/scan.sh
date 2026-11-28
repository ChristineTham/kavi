#!/bin/bash
# The lexicon-only scan of the author's corrected pages (Heart, Diamond, Mūlamadhyamakakārikā) before and after the changes of 2026-11-28 to the lexicon
# (an edition's junction marks; the last member of a compound ranked by a reading a compound can end in). "Before" is the source as it was (the four files of
# .claude/snapshots/pre-sandhi-marks-2026-11-25 over a copy of src/kavi, given as $1); "after" is the working tree. Repeat with: bash scan.sh OLD_SRC_DIR
cd /Users/christie/Repositories/Pali/kavi || exit 1
R="docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25"
P="/Users/christie/Repositories/Pali/buddhavacana/src/content/docs/Sanskrit Texts"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $R/timing.jsonl"
S=".claude/skills/kavi-stage2-loop/scripts/lexicon_scan.py"
OLD="$1"
$W --step "lexicon scan BEFORE the junction-mark changes (old source)" --stage 2 --kind scan --output "$R/checks/lexicon-scan/before.json" -- \
  env PYTHONPATH="$OLD" uv run python "$S" dump "$R/checks/lexicon-scan/before.json" "$P/heart.mdx" "$P/diamond.mdx" "$P/mulamadhyamakakarika.mdx" --lang sa
$W --step "lexicon scan AFTER the junction-mark changes (working tree)" --stage 2 --kind scan --output "$R/checks/lexicon-scan/after.json" -- \
  uv run python "$S" dump "$R/checks/lexicon-scan/after.json" "$P/heart.mdx" "$P/diamond.mdx" "$P/mulamadhyamakakarika.mdx" --lang sa
$W --step "lexicon diff before to after" --stage 2 --kind scan --output "$R/checks/lexicon-scan/diff.md" -- \
  uv run python "$S" diff "$R/checks/lexicon-scan/before.json" "$R/checks/lexicon-scan/after.json" -o "$R/checks/lexicon-scan/diff.md"
touch "$R/checks/lexicon-scan/done"
