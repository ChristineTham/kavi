#!/bin/bash
# The pages of the skill kavi-translate's first run copied to meobtis-en (2026-11-23), at the author's word: "copy into meobtis-en".
#
# The version: `claude-as-model/2026-11-23/run/{interlinear,english}.md`: kavi's three stages with Claude as the model (each call answered by a fresh subagent; Stage 1 at maximum effort,
# the other calls at high), the glossary with its six new lines, 8.1 emended in a copy of the source (line 1 of 8.1 on the interlinear page carries the emended words, unmarked), the
# code Stage 3 design D6 iteration 6. Read by me only (`claude-as-model/2026-11-23/reading.md`); no reviewer.
# The pages there now are the rerun's on qwen (delivered 2026-11-23 07:24, not committed in meobtis-en): they are backed up first. Nothing is committed in meobtis-en.
set -e
cd /Users/christie/Repositories/Pali/kavi
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
SRC="$L/claude-as-model/2026-11-23/run"
OUT="$L/claude-as-model/2026-11-23/delivery"
M="/Users/christie/Repositories/Sanskrit/meobtis-en"
NAME="Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
DIR="sūtrapiṭaka/prajñāpāramitā"
BACKUP="$L/previous-meobtis/delivered-2026-11-23-rerun-qwen"
mkdir -p "$OUT" "$BACKUP/interlinear" "$BACKUP/en"

{
  echo "# The delivery paths before ($(date '+%Y-%m-%d %H:%M:%S'))"
  ls -la "$M/interlinear/$DIR/$NAME" "$M/en/$DIR/$NAME"
  echo "## git status of meobtis-en"
  git -C "$M" status --short
  echo "## sha256"
  shasum -a 256 "$M/interlinear/$DIR/$NAME" "$M/en/$DIR/$NAME"
} > "$OUT/target-before.txt" 2>&1

for kind in interlinear en; do                                   # back up what is there now (never over a different earlier backup)
  if [ -e "$BACKUP/$kind/$NAME" ]; then
    cmp "$M/$kind/$DIR/$NAME" "$BACKUP/$kind/$NAME" || { echo "a different backup is already at $BACKUP/$kind: stopped, nothing written"; exit 1; }
  else
    cp -p "$M/$kind/$DIR/$NAME" "$BACKUP/$kind/$NAME"
  fi
  cmp "$M/$kind/$DIR/$NAME" "$BACKUP/$kind/$NAME"
done

cp "$SRC/interlinear.md" "$M/interlinear/$DIR/$NAME"
cp "$SRC/english.md" "$M/en/$DIR/$NAME"
cmp "$SRC/interlinear.md" "$M/interlinear/$DIR/$NAME"
cmp "$SRC/english.md" "$M/en/$DIR/$NAME"
{
  echo "# The delivery paths after ($(date '+%Y-%m-%d %H:%M:%S'))"
  ls -la "$M/interlinear/$DIR/$NAME" "$M/en/$DIR/$NAME"
  echo "## sha256: the run's pages, then the pages there"
  shasum -a 256 "$SRC/interlinear.md" "$SRC/english.md" "$M/interlinear/$DIR/$NAME" "$M/en/$DIR/$NAME"
  echo "## sha256: the backup of the pages that were there"
  shasum -a 256 "$BACKUP/interlinear/$NAME" "$BACKUP/en/$NAME"
  echo "## git status of meobtis-en (nothing is committed)"
  git -C "$M" status --short
} > "$OUT/target-after.txt" 2>&1
echo "copied and verified identical to the run's pages; the pages that were there are in $BACKUP"
