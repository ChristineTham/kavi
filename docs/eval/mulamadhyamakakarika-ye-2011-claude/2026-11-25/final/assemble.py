#!/usr/bin/env python3
"""The two pages with every unit's line replaced by its final form.

  python3 assemble.py PAGES_DIR STAGE3.json FINAL_LINES.json OUT_DIR

`PAGES_DIR` holds `english.md` and `interlinear.md` as kavi built them (with a glossary that rules no term), `STAGE3.json` the line kavi wrote for
each unit in them, `FINAL_LINES.json` the same lines with the kept terms in their house form. Each unit's line is found in the page in the order of
the text and replaced; nothing else of a page is touched, and the count of replacements is checked."""
import json
import sys
from pathlib import Path


def replace_in_order(page: str, pairs: list[tuple[str, str, str]], name: str) -> str:
    lines = page.split("\n")
    at, done = 0, 0
    for n, old, new in pairs:
        for i in range(at, len(lines)):
            body = lines[i].rstrip()
            head = ""
            if body.startswith("#"):                       # a heading: the marks, then the title
                head, _, body = body.partition(" ")
                head += " "
            if body == old.rstrip():
                tail = lines[i][len(lines[i].rstrip()):]   # the two spaces of a line break
                lines[i] = head + new + tail
                at, done = i + 1, done + 1
                break
        else:
            raise SystemExit(f"{name}: the line of unit {n} was not found after line {at}: {old[:70]!r}")
    if done != len(pairs):
        raise SystemExit(f"{name}: {done} of {len(pairs)} lines replaced")
    return "\n".join(lines)


def main() -> int:
    pages, out = Path(sys.argv[1]), Path(sys.argv[4])
    kept = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    final = {u["n"]: u["final"] for u in json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))}
    out.mkdir(parents=True, exist_ok=True)
    pairs = [(u["n"], u["final"], final[u["n"]]) for u in kept]
    english = replace_in_order((pages / "english.md").read_text(encoding="utf-8"), pairs, "english.md")
    # the interlinear page gives a paragraph's lines after the words of all its units: the same order of lines as the English page
    inter = replace_in_order((pages / "interlinear.md").read_text(encoding="utf-8"), pairs, "interlinear.md")
    (out / "english.md").write_text(english, encoding="utf-8")
    (out / "interlinear.md").write_text(inter, encoding="utf-8")
    changed = sum(1 for _, a, b in pairs if a != b)
    print(f"{len(pairs)} lines placed in each page; {changed} of them differ from kavi's line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
