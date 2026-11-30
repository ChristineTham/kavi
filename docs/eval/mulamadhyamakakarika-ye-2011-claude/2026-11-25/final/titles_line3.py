#!/usr/bin/env python3
"""The glosses of line 3 that kavi's own rules turned back, put back on the interlinear page.

  python3 titles_line3.py RULED_STAGE2.json KAVI_STAGE2.json INTERLINEAR.md LOG.md

kavi writes a title's gloss as the title (tathāgataḥ "Tathāgata", śāstā "the Śāstṛ", jinaiḥ "by the Jina") whatever the gloss it is given; the author's
interlinear has "thus-gone one", "the Teacher", "by the Conquerors". For every word whose gloss the build gave and kavi turned back, the gloss is put
back in that unit's line 3, by its place among the unit's glosses. Writes the page in place and logs each change."""
import json
import re
import sys
from pathlib import Path


def main() -> int:
    ruled = {(str(u["n"]), w["n"]): w for u in json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["units"] for w in u["words"]}
    kept = {(str(u["n"]), w["n"]): w for u in json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))["units"] for w in u["words"]}
    back = {}
    for key, w in ruled.items():
        k = kept.get(key)
        if k and k.get("gloss") != w.get("gloss"):
            back.setdefault(key[0], []).append((key[1], k["gloss"], w["gloss"]))
    page = Path(sys.argv[3])
    lines = page.read_text(encoding="utf-8").split("\n")
    log, done = [], 0
    for i, line in enumerate(lines):
        m = re.match(r"^(\d+\.\d+) ", line)
        if not m or m.group(1) not in back or i + 2 >= len(lines):
            continue
        g = lines[i + 2]
        tail = g[len(g.rstrip()):]
        parts = g.rstrip().split(" | ")
        for n, old, new in back.pop(m.group(1)):
            if 1 <= n <= len(parts) and parts[n - 1] == old:
                parts[n - 1] = new
                done += 1
                log.append(f"- {m.group(1)} word {n}: \"{old}\" → \"{new}\"")
            else:
                raise SystemExit(f"unit {m.group(1)}: gloss {n} is not {old!r} in line 3: {g!r}")
        lines[i + 2] = " | ".join(parts) + tail
    if back:
        raise SystemExit(f"units not found on the page: {sorted(back)}")
    page.write_text("\n".join(lines), encoding="utf-8")
    Path(sys.argv[4]).write_text("# Line-3 glosses put back after kavi's title rule\n\n" + "\n".join(log) + "\n", encoding="utf-8")
    print(done, "glosses put back")
    return 0


if __name__ == "__main__":
    sys.exit(main())
