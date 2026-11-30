#!/bin/bash
# The final version of kavi's Mūlamadhyamakakārikā, built with no model call (the author, 2026-11-29: "compare translation to version in … and look
# for opportunities to improve. Write out final version of translation to meobtis-en"). NOTES.md says what each step is for.
#   1. Stage 3's judged lines with the accepted corrections (corrections/corrections.json), re-keyed to the source file's present layout;
#   2. the recorded Stage 2, re-keyed, with the glosses of line 3 brought to the author's rulings (gloss_rulings.py);
#   3. kavi builds the pages from the recorded Stage 1, that Stage 2 and those lines, with a glossary that rules no term (every line plain English);
#   4. a verse that runs on keeps its own punctuation (runon.py); the terms the author keeps in Sanskrit are put in their house form (terms.py;
#      overrides.json where a rule could not decide);
#   5. the two pages with every line in its final form (assemble.py), and the checks.
set -e
cd /Users/christie/Repositories/Pali/kavi
R="docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25"
F="$R/final"; B="$F/build"
S=".claude/skills/kavi-translate/scripts"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $R/timing.jsonl"
SRC="$F/rekey/source.new.md"
mkdir -p "$B" "$F/pages"
python3 "$F/corrections/decide.py" "$F/corrections/proposals.json" "$F/corrections/exceptions.json" "$F/corrections/mine.json" "$F/corrections/corrections.json" "$F/corrections/decisions.md"
python3 "$F/corrections/apply.py" "$R/run-final/stage3.pass2b.txt" "$F/corrections/corrections.json" "$B/lines.corrected.old-numbers.txt" "$F/corrections/corrections.md"
python3 "$F/rekey/rekey.py" "$F/rekey/units.json" lines "$B/lines.corrected.old-numbers.txt" "$B/lines.corrected.txt"
python3 "$F/rekey/rekey.py" "$F/rekey/units.json" stage2 "$R/run-stage2-mended/stage2.json" "$F/rekey/stage2.rekeyed.json"
$W --step "final: the ruled terms that stand in each unit, and each word's lemma (no model)" --stage 0 --kind scan --output "$B/term-counts.json" -- \
  uv run python "$F/term_counts.py" "$SRC" "$F/rekey/stage2.rekeyed.json" "$B/term-counts.json"
python3 "$F/gloss_rulings.py" "$F/rekey/stage2.rekeyed.json" "$B/term-counts.json" "$B/stage2.json" "$B/gloss-rulings.md"
python3 "$F/check_rulings.py" "$B/term-counts.json" "$B/lines.corrected.txt" "$B/unit-verse.json" src/kavi/glossaries/sanskrit.txt "$B/rulings-check.md"
rm -rf "$B/exchange" "$B/pages"
$W --step "final: kavi builds the pages from the recorded stages and the corrected lines, no term ruled (no model)" --stage 3 --kind other --output "$B/pages" -- \
  uv run python "$S/kavi_agent.py" run "$SRC" --lang sa --parse-policy model --glossary "$B/glossary-context-only.txt" \
    --stage1-from "$R/run-stage1/stage1.txt" --stage2-from "$B/stage2.json" --stage3-from "$B/lines.corrected.txt" \
    --exchange "$B/exchange" --keep "$B/pages" -o "$B/pages/out.md" > "$B/pages.stdout.txt" 2>&1
python3 "$F/runon.py" "$B/pages/stage3.json" "$B/lines.corrected.txt" "$B/base-lines.json" > "$B/runon.txt"
python3 "$F/terms.py" "$B/term-counts.json" "$B/base-lines.json" "$B/unit-verse.json" src/kavi/glossaries/sanskrit.txt "$B/final-lines.json" "$B/terms-report.md" "$F/overrides.json"
python3 "$F/assemble.py" "$B/pages" "$B/pages/stage3.json" "$B/final-lines.json" "$F/pages"
python3 "$F/titles_line3.py" "$B/stage2.json" "$B/pages/stage2.json" "$F/pages/interlinear.md" "$B/titles-line3.md"
