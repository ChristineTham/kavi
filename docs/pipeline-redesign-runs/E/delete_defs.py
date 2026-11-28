"""Delete named definitions (top-level functions, classes, constants, and ``Class.member``) from a module, with the comment lines
directly above each. Usage: delete_defs.py MODULE NAME [NAME ...]. Prints what it removed (name, line range)."""
import ast
import sys
from pathlib import Path

path = Path(sys.argv[1])
names = set(sys.argv[2:])
src = path.read_text(encoding="utf-8")
lines = src.split("\n")
tree = ast.parse(src)
spans = []


def span(node):
    lo = min([node.lineno] + [d.lineno for d in getattr(node, "decorator_list", [])])
    while lo - 2 >= 0 and lines[lo - 2].lstrip().startswith("#"):        # the comment block right above belongs to it
        lo -= 1
    return lo, node.end_lineno


def targets(node):
    if isinstance(node, (ast.Assign, ast.AnnAssign)):
        tg = node.targets if isinstance(node, ast.Assign) else [node.target]
        return [t.id for t in tg if isinstance(t, ast.Name)]
    return [node.name] if hasattr(node, "name") else []


found = set()
for node in tree.body:
    for n in targets(node):
        if n in names:
            spans.append((n,) + span(node))
            found.add(n)
    if isinstance(node, ast.ClassDef):
        for sub in node.body:
            for n in targets(sub):
                q = f"{node.name}.{n}"
                if q in names:
                    spans.append((q,) + span(sub))
                    found.add(q)
missing = names - found
if missing:
    sys.exit(f"not found: {sorted(missing)}")
drop = set()
for name, lo, hi in spans:
    print(f"removed {name} (lines {lo}-{hi})")
    drop.update(range(lo - 1, hi))
out = [ln for i, ln in enumerate(lines) if i not in drop]
text = "\n".join(out)
while "\n\n\n\n" in text:                                               # no run of blank lines the removal left behind
    text = text.replace("\n\n\n\n", "\n\n\n")
path.write_text(text, encoding="utf-8")
