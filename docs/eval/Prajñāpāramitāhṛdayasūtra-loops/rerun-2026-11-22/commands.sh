#!/bin/bash
# The rerun of the Heart Sūtra after the author's notes on the final pages (2026-11-22). The author: "Yes, rerun it" (to "Rerun the Heart on qwen with the six terms glossed and 8.1 emended?").
# All three stages on the default model qwen3.8:27b-mlx with the frozen code (Stage 3 design D6, iteration 5) and the final run's settings; two things differ from the final run:
#   1. the glossary has six new lines (anutpanna, aniruddha, amala, vimala, ūna, paripūrṇa: `src/kavi/glossaries/sanskrit.txt`);
#   2. the source is the emended copy in `source/` (8.1: `bodhisattvaśca … viharaty acittāvaraṇaḥ`; see `source/EMENDATION.md`).
# Nothing is delivered from it and nothing is committed. One kavi run at a time. Timed and logged.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
R="$L/rerun-2026-11-22"
SRC="$R/source/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
T="$L/timing.jsonl"
LOG=".claude/skills/kavi-calibrate-text/scripts/log_step.py"

rm -f "$R/done"
uptime > "$R/host-load-at-start.txt"; ps -Ao pcpu,comm -r | head -6 >> "$R/host-load-at-start.txt"
uv run python "$LOG" "$T" --step "rerun after the author's notes: all three stages on qwen3.8:27b-mlx, frozen code, six glossary lines added, 8.1 emended in a copy of the source" --stage 3 --kind kavi --model qwen3.8:27b-mlx --output "$R/run" -- \
  sh -c "uv run kavi translate \"$SRC\" --lang sa --model qwen3.8:27b-mlx --think2 off --thinking-headroom 65536 --no-cache --keep \"$R/run\" -o \"$R/run/out.md\" > \"$R/run.stdout.txt\" 2>&1"
echo "exit $?" >> "$R/run.stdout.txt"
uptime > "$R/host-load-at-end.txt"
touch "$R/done"
