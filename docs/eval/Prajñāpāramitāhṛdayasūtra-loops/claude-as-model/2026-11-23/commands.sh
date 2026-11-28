#!/bin/bash
# The first run of the skill kavi-translate: the Heart Sūtra by kavi's three stages with Claude as the model (every model call answered by a fresh subagent that sees only that call's prompt).
# The author: "Create a skill version of kavi, but with you acting as the model for stage 1-3". The same inputs as the pages delivered on 2026-11-23: the emended copy of the source and the glossary
# with its six new lines; the code is Stage 3 design D6 iteration 6. A trial: nothing is delivered from it.
cd /Users/christie/Repositories/Pali/kavi || exit 1
L="docs/eval/Prajñāpāramitāhṛdayasūtra-loops"
RUN="$L/claude-as-model/2026-11-23"
S=".claude/skills/kavi-translate/scripts"
SRC="$L/rerun-2026-11-22/source/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md"
uv run python .claude/skills/kavi-calibrate-text/scripts/log_step.py "$L/timing.jsonl" --step "kavi-translate, first run: the Heart with Claude as the model of all three stages (subagents answer the calls)" --stage 0 --kind kavi --model agent-claude --output "$RUN/run" -- \
  uv run python "$S/kavi_agent.py" run "$SRC" --lang sa --exchange "$RUN/exchange" --keep "$RUN/run" -o "$RUN/run/out.md"
