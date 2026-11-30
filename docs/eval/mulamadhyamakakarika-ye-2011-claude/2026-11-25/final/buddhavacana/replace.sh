#!/bin/bash
# The buddhavacana page's translation replaced by kavi's final version, at the author's word: "If kavi output is the better of the two replace the
# version in buddhavacana" (2026-11-30). Run only after ../judge/VERDICT.md says kavi's version is the better by ../judge/RULE.md.
# The page as it was is backed up first (it is also committed in buddhavacana, 5dcbdb12); nothing is committed there.
set -e
cd /Users/christie/Repositories/Pali/kavi
F="docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25/final"
B="/Users/christie/Repositories/Pali/buddhavacana"
P="$B/src/content/docs/Sanskrit Texts/mulamadhyamakakarika.mdx"
O="$F/buddhavacana"
grep -q "kavi's final version is the better of the two" "$O/DECISION.md" || { echo "no decision that kavi's version is the better: nothing written"; exit 1; }
mkdir -p "$O/previous"
{
  echo "# The page before ($(date '+%Y-%m-%d %H:%M:%S'))"
  ls -la "$P"; shasum -a 256 "$P"
  echo "## git status of the page in buddhavacana"; git -C "$B" status --short -- "src/content/docs/Sanskrit Texts/mulamadhyamakakarika.mdx"
  echo "## its last commit"; git -C "$B" log -1 --format='%h %ad %s' --date=iso -- "src/content/docs/Sanskrit Texts/mulamadhyamakakarika.mdx"
} > "$O/target-before.txt" 2>&1
if [ -e "$O/previous/mulamadhyamakakarika.mdx" ]; then
  cmp "$P" "$O/previous/mulamadhyamakakarika.mdx" || { echo "a different backup is already there: stopped, nothing written"; exit 1; }
else
  cp -p "$P" "$O/previous/mulamadhyamakakarika.mdx"
fi
python3 "$O/replace_page.py" "$O/previous/mulamadhyamakakarika.mdx" "$F/build/final-lines.json" "$F/build/unit-verse.json" "$O/mulamadhyamakakarika.mdx" "$O/marks.md"
cp "$O/mulamadhyamakakarika.mdx" "$P"
cmp "$O/mulamadhyamakakarika.mdx" "$P"
{
  echo "# The page after ($(date '+%Y-%m-%d %H:%M:%S'))"
  ls -la "$P"; shasum -a 256 "$P" "$O/mulamadhyamakakarika.mdx" "$O/previous/mulamadhyamakakarika.mdx"
  echo "## git status of buddhavacana (nothing is committed)"; git -C "$B" status --short | head -20
  echo "## lines changed against the page before"; diff "$O/previous/mulamadhyamakakarika.mdx" "$P" | grep -c '^>' || true
} > "$O/target-after.txt" 2>&1
echo "written and verified; the page that was there is in $O/previous/"
