#!/bin/sh
# F1: the baseline run of the Heart Sūtra on the pipeline as it stands (iteration 0 of every loop), as run on 2026-11-14.
# Run from /Users/christie/Repositories/Pali/kavi. gemma4:26b-mlx, thinking on (the default), Stage 3 with its refine passes (backstop 6), no cache.
set -u
SRC="/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
B="$L/baseline"
LOG="$L/timing.jsonl"
M="gemma4:26b-mlx"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $LOG"
mkdir -p "$B/out"
$W --step "baseline Stage 1 prompt" --stage 1 --kind other --model "$M" --output "$B/prompt-stage1.txt" -- sh -c "uv run kavi prompt --stage 1 \"\$0\" --lang sa --model $M -o $B/prompt-stage1.txt" "$SRC"
$W --step "baseline Stage 2 prompt" --stage 2 --kind other --model "$M" --output "$B/prompt-stage2.txt" -- sh -c "uv run kavi prompt --stage 2 \"\$0\" --lang sa --model $M -o $B/prompt-stage2.txt" "$SRC"
$W --step "baseline full run (three stages, thinking on, refine passes, no cache)" --stage 0 --kind kavi --model "$M" --output "$B/run" -- \
  uv run kavi translate "$SRC" --lang sa --model "$M" --no-cache --interlinear \
    -o "$B/out/interlinear.md" --en "$B/out/plain.md" --first-pass "$B/out/stage1.md" --report "$B/out/report.md" --table "$B/out/words.md" --keep "$B/run"
status=$?
echo "kavi exit code: $status"
if [ -s "$B/run/stage1.txt" ] && [ -s "$B/run/stage2.json" ]; then
  $W --step "baseline Stage 3 prompt (from the run's own Stage 1 and Stage 2)" --stage 3 --kind other --model "$M" --output "$B/prompt-stage3.txt" -- sh -c "uv run kavi prompt --stage 3 \"\$0\" --lang sa --model $M --stage1-from $B/run/stage1.txt --stage2-from $B/run/stage2.json -o $B/prompt-stage3.txt" "$SRC"
fi
exit $status
