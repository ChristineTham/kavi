#!/bin/bash
# The final pages of kavi's Mūlamadhyamakakārikā copied to meobtis-en (2026-11-29), at the author's word: "Write out final version of translation to
# meobtis-en". The repository is flat since its commit 4d93cb7: each page stands under its source file's name in en/ and interlinear/.
# What is at the two paths is recorded and backed up first (never over a different earlier backup); nothing is committed in meobtis-en.
set -e
cd /Users/christie/Repositories/Pali/kavi
F="docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25/final"
SRC="$F/pages"
OUT="$F/delivery"
M="/Users/christie/Repositories/Sanskrit/meobtis-en"
NAME="mulamadhyamakakarika-ye-2011.md"
BACKUP="$F/delivery/previous-meobtis"
mkdir -p "$OUT" "$BACKUP/interlinear" "$BACKUP/en"
{
  echo "# The delivery paths before ($(date '+%Y-%m-%d %H:%M:%S'))"
  ls -la "$M/interlinear/$NAME" "$M/en/$NAME" 2>&1 || true
  echo "## git status of meobtis-en"
  git -C "$M" status --short
  echo "## the last commit of meobtis-en"
  git -C "$M" log --oneline -1
} > "$OUT/target-before.txt" 2>&1
for pair in "interlinear:interlinear.md" "en:english.md"; do
  kind="${pair%%:*}"
  if [ -e "$M/$kind/$NAME" ]; then                              # back up what is there now
    if [ -e "$BACKUP/$kind/$NAME" ]; then
      cmp "$M/$kind/$NAME" "$BACKUP/$kind/$NAME" || { echo "a different backup is already at $BACKUP/$kind: stopped, nothing written"; exit 1; }
    else
      cp -p "$M/$kind/$NAME" "$BACKUP/$kind/$NAME"
    fi
  fi
done
cp "$SRC/interlinear.md" "$M/interlinear/$NAME"
cp "$SRC/english.md" "$M/en/$NAME"
cmp "$SRC/interlinear.md" "$M/interlinear/$NAME"
cmp "$SRC/english.md" "$M/en/$NAME"
{
  echo "# The delivery paths after ($(date '+%Y-%m-%d %H:%M:%S'))"
  ls -la "$M/interlinear/$NAME" "$M/en/$NAME"
  echo "## sha256: the final pages, then the pages there"
  shasum -a 256 "$SRC/interlinear.md" "$SRC/english.md" "$M/interlinear/$NAME" "$M/en/$NAME"
  echo "## what was there before (the backup; empty if nothing was)"
  ls -la "$BACKUP/interlinear" "$BACKUP/en"
  echo "## git status of meobtis-en (nothing is committed)"
  git -C "$M" status --short
} > "$OUT/target-after.txt" 2>&1
echo "copied and verified identical to the final pages"
