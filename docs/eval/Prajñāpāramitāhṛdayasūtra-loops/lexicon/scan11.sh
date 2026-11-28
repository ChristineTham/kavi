#!/bin/bash
# The record of the scan of S6's two lexicon changes (17: an m-junction pair; 18: numeral-first compounds expanded), run on the real source at 2026-11-15; after-11.json is its dump,
# diff-10-to-11.md the difference from after-10.json (0 improvements, 0 regressions, 2 neutral). Repeat with:
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
P="/Users/christie/Repositories/Pali/buddhavacana/src/content/docs/Sanskrit Texts"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $L/timing.jsonl"
$W --step "lexicon scan after S6 (after-11.json)" --stage 2 --kind scan --output "$L/lexicon/after-11.json" -- \
  uv run python .claude/skills/kavi-stage2-loop/scripts/lexicon_scan.py dump "$L/lexicon/after-11.json" "$P/heart.mdx" "$P/diamond.mdx" "$P/mulamadhyamakakarika.mdx" --lang sa
$W --step "lexicon diff after-10 to after-11" --stage 2 --kind scan --output "$L/lexicon/diff-10-to-11.md" -- \
  uv run python .claude/skills/kavi-stage2-loop/scripts/lexicon_scan.py diff "$L/lexicon/after-10.json" "$L/lexicon/after-11.json" -o "$L/lexicon/diff-10-to-11.md"
