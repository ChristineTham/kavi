#!/bin/bash
# kavi with Claude as the model (skill kavi-translate) on Ye Shaoyong's edition of the Mūlamadhyamakakārikā (2011), the whole text.
# Three kept runs, so that each stage's output stands by itself: Stage 1 alone, Stage 2 alone (it does not depend on Stage 1), then Stage 3 and the pages
# from the two recorded stages. Every model call is answered by a fresh subagent (agent type kavi-model, effort high) that is given that call's prompt only.
# Usage: bash commands.sh stage1 | stage2 | stage3     (each waits for its answers in its exchange folder; run it in the background)
cd /Users/christie/Repositories/Pali/kavi || exit 1
R="docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25"
SRC="/Users/christie/Repositories/Sanskrit/nagarjuna/texts/romanized/mulamadhyamakakarika-ye-2011.md"
S=".claude/skills/kavi-translate/scripts"
W="uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py $R/timing.jsonl"
case "$1" in
  stage1)
    $W --step "kavi with Claude as the model: Stage 1 of the whole text" --stage 1 --kind kavi --model agent-claude --output "$R/run-stage1" -- \
      uv run python "$S/kavi_agent.py" run "$SRC" --lang sa --until 1 --exchange "$R/exchange-stage1" --keep "$R/run-stage1" -o "$R/run-stage1/out.md" ;;
  stage2)
    $W --step "kavi with Claude as the model: Stage 2 of the whole text" --stage 2 --kind kavi --model agent-claude --output "$R/run-stage2" -- \
      uv run python "$S/kavi_agent.py" run "$SRC" --lang sa --until 2 --exchange "$R/exchange-stage2" --keep "$R/run-stage2" -o "$R/run-stage2/out.md" ;;
  stage3)
    # Stage 3 runs on the copy of the code in code-snapshot/ (another session was changing src/kavi on 2026-11-28: code-snapshot/README.md), and takes the
    # model's own choice of candidate (the code's default for an agent model since that day; this run's measurement agrees: log.md). The Stage 2 run, on the
    # earlier code, recorded the lexicon's first candidate, so the model's numbers are first put back from its replies.
    python3 -I "$R/checks/model_choice_stage2.py" "$R/run-stage2/stage2.json" "$R/exchange-stage2" "$R/run-stage2/stage2.model-choice.json" || exit 1
    $W --step "kavi with Claude as the model: Stage 3 and the pages, from the recorded Stage 1 and Stage 2 (the model's choice of candidate)" --stage 3 --kind kavi --model agent-claude --output "$R/run" -- \
      env PYTHONPATH="$PWD/$R/code-snapshot" uv run python "$R/code-snapshot/kavi_agent.py" run "$SRC" --lang sa --data-dir "$PWD/data" --parse-policy model \
        --stage1-from "$R/run-stage1/stage1.txt" --stage2-from "$R/run-stage2/stage2.model-choice.json" \
        --exchange "$R/exchange-stage3" --keep "$R/run" -o "$R/run/out.md" ;;
  *) echo "usage: bash commands.sh stage1|stage2|stage3"; exit 2 ;;
esac
