#!/bin/bash
# Plan J3: the delivery of the Heart Sūtra's final pages to meobtis-en (2026-11-22).
# The author: "For the calibration, test on Heart Sutra (should be single pass), write the final outputs after executing the plan to meobtis-en, let me read before proceeding."
# The plan, section 4: "The final run's interlinear and plain English replace the Heart pages in `meobtis-en` ... Then I stop, and you read them."
#
# The version is the final run on the default model qwen3.8:27b-mlx with the frozen code (Stage 3 design D6, iteration 5): `final-qwen/run/{interlinear,english}.md`
# (Stage 1 of attempt 3, Stage 2 of attempt 4, Stage 3 of attempt 6; read in `final-qwen/reading.md`).
# The pages there now are the delivery of 2026-11-15 (Stage 3 design D4, iteration 1, on gemma4:26b-mlx), not committed in meobtis-en: they are backed up first, beside the committed
# pages (`996d860`) that were backed up on 2026-11-15. Nothing is committed in meobtis-en, and nothing else in it is touched.
set -e
cd /Users/christie/Repositories/Pali/kavi
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
SRC="$L/final-qwen/run"
OUT="$L/final-qwen/delivery"
M="/Users/christie/Repositories/Sanskrit/meobtis-en"
NAME="Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
DIR="sūtrapiṭaka/prajñāpāramitā"
BACKUP="$L/previous-meobtis/delivered-2026-11-15-D4-i1"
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

# 1. back up what is there now (never over an earlier backup)
for kind in interlinear en; do
  if [ -e "$BACKUP/$kind/$NAME" ]; then
    cmp "$M/$kind/$DIR/$NAME" "$BACKUP/$kind/$NAME" || { echo "a different backup is already at $BACKUP/$kind: stopped, nothing written"; exit 1; }
  else
    cp -p "$M/$kind/$DIR/$NAME" "$BACKUP/$kind/$NAME"
  fi
  cmp "$M/$kind/$DIR/$NAME" "$BACKUP/$kind/$NAME"
done

# 2. write the final pages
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
  echo "## git status of the two folders (nothing is committed)"
  git -C "$M" status --short -- "interlinear/$DIR" "en/$DIR"
  echo "## git diff --stat against the committed pages"
  git -C "$M" diff --stat -- "interlinear/$DIR/$NAME" "en/$DIR/$NAME"
} > "$OUT/target-after.txt" 2>&1
echo "delivered and verified identical to the final run's pages; the pages that were there are in $BACKUP"
