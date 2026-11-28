#!/usr/bin/env python3
"""The refine prompt D3 would send for the sentences the checks find a problem in (no model runs): built on a file of numbered lines standing for the draft.

  refine_prompt_offline.py SOURCE STAGE1_TXT STAGE2_JSON LINES.txt
"""
import sys
from pathlib import Path

from kavi import stage3
from kavi.cli import _dpd
from kavi.config import Settings
from kavi.interlinear import analyse_tokens
from kavi.models import ModelPool
from kavi.pipeline import Translator
from kavi.stage1 import block_groups, plain_text

source, stage1, stage2, lines_file = (Path(a).expanduser() for a in sys.argv[1:5])
s = Settings()
s.use_language("sa")
s.model = "gemma4:26b-mlx"
tr = Translator(s, _dpd(s), ModelPool.for_settings(s), use_cache=False)
_, units = tr.build_units(source.read_text(encoding="utf-8"), None)
for u in units:
    if u.source.strip() and not u.tokens:
        u.tokens = analyse_tokens(tr.dpd, u.masked or u.source)
whole = plain_text(units)
tr.stage2(units, whole, answers_from=stage2.read_text(encoding="utf-8"))
active = [u for u in units if u.source.strip() and not u.kept_source]
stage3.mark_titles(active)
hints = stage3.hints_for(tr, active)
lines = stage3.parse_lines(lines_file.read_text(encoding="utf-8"), [u.number for u in active])
found = {u.number: stage3.problems_of(tr, u, lines[u.number], hints) for u in active}
todo = [u for u in active if found[u.number]]
messages = stage3.final_messages(tr, block_groups(active), stage1.read_text(encoding="utf-8").strip(), whole, lines, "", only=[u.number for u in todo],
                                 hints=hints, problems={u.number: found[u.number] for u in todo})
print(messages[-1]["content"])
