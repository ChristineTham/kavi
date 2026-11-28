#!/bin/bash
# The delivery of the rerun's Heart Sūtra pages to meobtis-en (2026-11-23), at the author's word: "Yes, deliver them"
# (to "Put the rerun's pages in meobtis-en in place of the delivered ones?").
#
# The version: `rerun-2026-11-22/run-stage3-mended/{interlinear,english}.md`: qwen3.8:27b-mlx, the six glossary lines of 2026-11-22, 8.1 emended in a copy of the source
# (`rerun-2026-11-22/source/EMENDATION.md`: line 1 of 8.1 on the interlinear page carries the emended words), Stage 3 design D6 iteration 6 (not reviewed by a reviewer).
# The pages there now are the final run's (delivered 2026-11-22, not committed in meobtis-en): they are backed up first. Nothing is committed in meobtis-en, and nothing else in it is touched.
set -e
cd /Users/christie/Repositories/Pali/kavi
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
SRC="$L/rerun-2026-11-22/run-stage3-mended"
OUT="$L/rerun-2026-11-22/delivery"
M="/Users/christie/Repositories/Sanskrit/meobtis-en"
NAME="Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
DIR="sūtrapiṭaka/prajñāpāramitā"
BACKUP="$L/previous-meobtis/delivered-2026-11-22-final-qwen"
mkdir -p "$OUT" "$BACKUP/interlinear" "$BACKUP/en"

{
  echo "# The delivery paths before the delivery ($(date '+%Y-%m-%d %H:%M:%S'))"
  ls -la "$M/interlinear/$DIR/$NAME" "$M/en/$DIR/$NAME"
  echo "## git status of the two folders"
  git -C "$M" status --short -- "interlinear/$DIR" "en/$DIR"
  echo "## last commit of each page"
  git -C "$M" log -1 --format='%h %ad %s' --date=short -- "interlinear/$DIR/$NAME"
  git -C "$M" log -1 --format='%h %ad %s' --date=short -- "en/$DIR/$NAME"
  echo "## sha256"
  shasum -a 256 "$M/interlinear/$DIR/$NAME" "$M/en/$DIR/$NAME"
} > "$OUT/target-before.txt" 2>&1

# 1. back up what is there now (never over a different earlier backup)
for kind in interlinear en; do
  if [ -e "$BACKUP/$kind/$NAME" ]; then
    cmp "$M/$kind/$DIR/$NAME" "$BACKUP/$kind/$NAME" || { echo "a different backup is already at $BACKUP/$kind: stopped, nothing written"; exit 1; }
  else
    cp -p "$M/$kind/$DIR/$NAME" "$BACKUP/$kind/$NAME"
  fi
  cmp "$M/$kind/$DIR/$NAME" "$BACKUP/$kind/$NAME"
done

# 2. write the rerun's pages
cp "$SRC/interlinear.md" "$M/interlinear/$DIR/$NAME"
cp "$SRC/english.md" "$M/en/$DIR/$NAME"

# 3. verify: the written files are the run's files
cmp "$SRC/interlinear.md" "$M/interlinear/$DIR/$NAME"
cmp "$SRC/english.md" "$M/en/$DIR/$NAME"
{
  echo "# The delivery paths after the delivery ($(date '+%Y-%m-%d %H:%M:%S'))"
  ls -la "$M/interlinear/$DIR/$NAME" "$M/en/$DIR/$NAME"
  echo "## sha256: the run's pages, then the delivered pages"
  shasum -a 256 "$SRC/interlinear.md" "$SRC/english.md" "$M/interlinear/$DIR/$NAME" "$M/en/$DIR/$NAME"
  echo "## sha256: the backup of the pages that were there"
  shasum -a 256 "$BACKUP/interlinear/$NAME" "$BACKUP/en/$NAME"
  echo "## git status of meobtis-en (nothing is committed)"
  git -C "$M" status --short
} > "$OUT/target-after.txt" 2>&1
echo "delivered and verified identical to the rerun's pages; the pages that were there are in $BACKUP"
