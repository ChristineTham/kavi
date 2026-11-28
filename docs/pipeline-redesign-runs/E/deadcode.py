"""Find the definitions of one module that nothing live refers to, by name (a conservative, name-level reachability).

Roots: every name the other modules, the tests and the tools use from anywhere, plus the names given as arguments. A definition is
live when its name is a root or is referred to by a live definition. What is left is dead, and is reported with its line range.
Usage: deadcode.py MODULE ROOT [ROOT ...]   (run from the repository root; read-only)
"""
import ast
import os
import sys
from pathlib import Path

module = Path(sys.argv[1])
extra_roots = set(sys.argv[2:])


def refs(node: ast.AST) -> tuple[set[str], set[str]]:
    """(plain names, attribute names) a node refers to: a method is reached by an attribute, a function by a name."""
    names, attrs = set(), set()
    for n in ast.walk(node):
        if isinstance(n, ast.Name):
            names.add(n.id)
        elif isinstance(n, ast.Attribute):
            attrs.add(n.attr)
        elif isinstance(n, ast.Constant) and isinstance(n.value, str) and n.value.isidentifier() and os.environ.get("STRINGS"):
            names.add(n.value)
            attrs.add(n.value)
        elif isinstance(n, ast.alias):
            names.add(n.name.split(".")[-1])
    return names, attrs


# definitions of the module: (qualified name, short name, first line, last line, referenced names)
defs = []
tree = ast.parse(module.read_text(encoding="utf-8"))
for node in tree.body:
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        defs.append((node.name, node.name, node.lineno, node.end_lineno, refs(node), False))
    elif isinstance(node, ast.ClassDef):
        defs.append((node.name, node.name, node.lineno, node.end_lineno, (set(), set()), False))   # the class itself; its members below
        for sub in node.body:
            if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)):
                defs.append((f"{node.name}.{sub.name}", sub.name, sub.lineno, sub.end_lineno, refs(sub), True))
            elif isinstance(sub, (ast.Assign, ast.AnnAssign)):
                tg = sub.targets if isinstance(sub, ast.Assign) else [sub.target]
                for t in tg:
                    if isinstance(t, ast.Name):
                        defs.append((f"{node.name}.{t.id}", t.id, sub.lineno, sub.end_lineno, refs(sub), True))
    elif isinstance(node, (ast.Assign, ast.AnnAssign)):
        tg = node.targets if isinstance(node, ast.Assign) else [node.target]
        for t in tg:
            if isinstance(t, ast.Name):
                defs.append((t.id, t.id, node.lineno, node.end_lineno, refs(node), False))

# roots: names and attributes used outside this module
root_names, root_attrs = set(extra_roots), set(extra_roots)
if os.environ.get("STRICT"):
    # STRICT=1: a module uses this one only through what it imports from it and through the attributes it reads on the translator
    # (``tr.x`` in the stage modules, ``translator.x`` in the CLI and the app); the name of a local variable proves nothing
    stem = module.stem
    for path in Path("src/kavi").glob("*.py"):
        if path.resolve() == module.resolve():
            continue
        for n in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(n, ast.ImportFrom) and (n.module or "").split(".")[-1] == stem:
                root_names |= {a.name for a in n.names}
            elif isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id in ("tr", "translator", "t", "self.tr"):
                root_attrs.add(n.attr)
            elif isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id == stem:
                root_names.add(n.attr)
    print("root names:", ", ".join(sorted(root_names)), file=sys.stderr)
    print("root attributes:", ", ".join(sorted(root_attrs)), file=sys.stderr)
else:
    sources = list(Path("src/kavi").glob("*.py"))
    if not os.environ.get("NOTESTS"):                # NOTESTS=1: only production code keeps a definition alive
        sources += list(Path("tests").glob("*.py")) + list(Path("tools").glob("*.py"))
    for path in sources:
        if path.resolve() != module.resolve():
            nn, aa = refs(ast.parse(path.read_text(encoding="utf-8")))
            root_names |= nn
            root_attrs |= aa
# names used at module level of this module outside any definition (decorators, calls, __all__)
for node in tree.body:
    if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Assign, ast.AnnAssign, ast.Import, ast.ImportFrom)):
        nn, aa = refs(node)
        root_names |= nn
        root_attrs |= aa

live_names, live_attrs = set(root_names), set(root_attrs)
live = set()
changed = True
while changed:
    changed = False
    for q, short, lo, hi, (nn, aa), is_member in defs:
        if q in live:
            continue
        reached = (short in live_attrs) if is_member else (short in live_names or short in live_attrs)
        if reached:
            live.add(q)
            live_names |= nn
            live_attrs |= aa
            changed = True
# a class is live when any of its names is, or its own name is a root
dead = [(q, lo, hi) for q, short, lo, hi, used, is_member in defs if q not in live]
total = 0
for q, lo, hi in sorted(dead, key=lambda d: d[1]):
    n = hi - lo + 1
    total += n
    print(f"{lo:5}-{hi:<5} {n:4} lines  {q}")
print(f"-- {len(dead)} dead definitions, {total} lines of {len(Path(module).read_text(encoding='utf-8').splitlines())}")
