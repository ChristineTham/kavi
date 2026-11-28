#!/usr/bin/env python3
"""What design D3's checks find (no model runs): the Check lines of each unit of the Heart and the problems the code finds in a file of numbered English lines.

  checks_on_lines.py SOURCE STAGE2_JSON LINES.txt
"""
import sys
from pathlib import Path

from kavi import stage3
from kavi.cli import _dpd
from kavi.config import Settings
from kavi.models import ModelPool
from kavi.pipeline import Translator
from kavi.stage1 import plain_text

source, stage2, lines_file = (Path(a).expanduser() for a in sys.argv[1:4])
s = Settings()
s.use_language("sa")
s.model = "gemma4:26b-mlx"
tr = Translator(s, _dpd(s), ModelPool.for_settings(s), use_cache=False)
text = source.read_text(encoding="utf-8")
_, units = tr.build_units(text, None)
from kavi.interlinear import analyse_tokens
for u in units:
    if u.source.strip() and not u.tokens:
        u.tokens = analyse_tokens(tr.dpd, u.masked or u.source)
tr.stage2(units, plain_text(units), answers_from=stage2.read_text(encoding="utf-8"))
active = [u for u in units if u.source.strip() and not u.kept_source]
stage3.mark_titles(active)
hints = stage3.hints_for(tr, active)
lines = stage3.parse_lines(lines_file.read_text(encoding="utf-8"), [u.number for u in active])
print(f"| unit | title | Check lines | problems the code finds in {lines_file.name} |\n|---|---|---|---|")
for u in active:
    checks = "; ".join(c.line for c in stage3.unit_checks(u, hints, tr)) or "-"
    problems = "; ".join(stage3.problems_of(tr, u, lines.get(u.number, ""), hints)) or "-"
    print(f"| {u.number} | {'yes' if u.title else ''} | {checks} | {problems} |")
