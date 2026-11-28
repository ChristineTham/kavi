#!/bin/bash
# Lexicon-only scan of S5 (the twin merge's -o/-a normalisation; SENSES does not touch the analysis) on the author's three pages, then the diff against after-9.json.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
P="/Users/christie/Repositories/Pali/buddhavacana/src/content/docs/Sanskrit Texts"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $L/timing.jsonl"
$W --step "lexicon scan after S5 (after-10.json)" --stage 2 --kind scan --output "$L/lexicon/after-10.json" -- \
  uv run python .claude/skills/kavi-stage2-loop/scripts/lexicon_scan.py dump "$L/lexicon/after-10.json" "$P/heart.mdx" "$P/diamond.mdx" "$P/mulamadhyamakakarika.mdx" --lang sa
$W --step "lexicon diff after-9 to after-10" --stage 2 --kind scan --output "$L/lexicon/diff-9-to-10.md" -- \
  uv run python .claude/skills/kavi-stage2-loop/scripts/lexicon_scan.py diff "$L/lexicon/after-9.json" "$L/lexicon/after-10.json" -o "$L/lexicon/diff-9-to-10.md"
touch "$L/lexicon/scan10.done"
