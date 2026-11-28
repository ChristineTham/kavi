#!/bin/bash
# Delivery of the current best Heart Sūtra pages to meobtis-en, at the author's word (2026-11-15): "output current best version to meobtis-en".
# The version is Stage 3 design D4, iteration 1 (the one its reviewer passed): `stage3/gemma-26b/D4/i1/run/{interlinear,english}.md`, made on gemma4:26b-mlx
# from the frozen Stage 1 text and the frozen Stage 2 file. The two pages already committed in meobtis-en are backed up first, then replaced; nothing is committed.
set -e
cd /Users/christie/Repositories/Pali/kavi
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
SRC="$L/stage3/gemma-26b/D4/i1/run"
M="/Users/christie/Repositories/Sanskrit/meobtis-en"
NAME="Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
DIR="sūtrapiṭaka/prajñāpāramitā"
mkdir -p "$L/previous-meobtis/interlinear" "$L/previous-meobtis/en"
cp -p "$M/interlinear/$DIR/$NAME" "$L/previous-meobtis/interlinear/$NAME"
cp -p "$M/en/$DIR/$NAME" "$L/previous-meobtis/en/$NAME"
cp "$SRC/interlinear.md" "$M/interlinear/$DIR/$NAME"
cp "$SRC/english.md" "$M/en/$DIR/$NAME"
cmp "$SRC/interlinear.md" "$M/interlinear/$DIR/$NAME" && cmp "$SRC/english.md" "$M/en/$DIR/$NAME" && echo "delivered and verified identical to the run's pages"
