#!/bin/bash
# Run kavi on one text with the settings calibrated on the Heart Sūtra and the gemma model (Ollama).
#   tools/kavi-gemma.sh TEXT.md [sa|pi] [OUTPUT_FOLDER]
# sa (Sanskrit and Buddhist Hybrid Sanskrit) is the calibrated path and the default here; pi (Pāli) has not been run on a real text since the redesign.
# The folder (default ~/kavi-runs/<name>-<date>-<time>) gets every page and every intermediate file: see docs/running-kavi-on-other-texts.md.
# A short text takes 20 to 40 minutes; run one kavi job at a time.
set -e
cd "$(dirname "$0")/.."
FILE="$1"
LANG_CODE="${2:-sa}"
[ -f "$FILE" ] || { echo "usage: tools/kavi-gemma.sh TEXT.md [sa|pi] [OUTPUT_FOLDER]" >&2; exit 1; }
OUT="${3:-$HOME/kavi-runs/$(basename "${FILE%.*}")-$(date +%Y%m%d-%H%M)}"
mkdir -p "$OUT"
uv run kavi doctor --lang "$LANG_CODE" --model gemma4:26b-mlx | tail -4
time uv run kavi translate "$FILE" --lang "$LANG_CODE" --model gemma4:26b-mlx --think2 off --no-cache --keep "$OUT" -o "$OUT/out.md"
echo
echo "plain English : $OUT/english.md"
echo "interlinear   : $OUT/interlinear.md"
echo "Stage 1 text  : $OUT/stage1.txt   (what Stage 3 has to beat)"
echo "report        : $OUT/report.md    (warnings and every sentence's analysis)"
