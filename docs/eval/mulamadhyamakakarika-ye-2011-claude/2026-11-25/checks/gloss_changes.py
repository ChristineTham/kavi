#!/usr/bin/env python3
"""Every word whose Stage 2 record differs between two kept `stage2.json` files of the same text.

  python3 gloss_changes.py BEFORE/stage2.json AFTER/stage2.json [MODEL_CALLS.jsonl]

Prints, for each changed word, its sentence, the word, and the gloss before and after (and the parse number where that changed); with the run's
`calls.jsonl`, the gloss the model itself wrote, so that one can see which of the two the code changed."""
import collections
import json
import re
import sys


def words(path):
    return {(str(u["n"]), w["n"]): w for u in json.load(open(path, encoding="utf-8"))["units"] for w in u["words"]}


def model_glosses(path):
    out = collections.defaultdict(list)
    for line in open(path, encoding="utf-8"):
        reply = json.loads(line).get("reply") or ""
        for m in re.finditer(r'"word":\s*"([^"]+)"[^{}]*?"gloss":\s*"([^"]*)"', reply):
            out[m.group(1)].append(m.group(2))
    return out


def main() -> int:
    before, after = words(sys.argv[1]), words(sys.argv[2])
    own = model_glosses(sys.argv[3]) if len(sys.argv) > 3 else {}
    kinds = collections.Counter()
    rows = []
    for key in sorted(set(before) | set(after), key=lambda k: ([int(x) for x in k[0].split(".") if x.isdigit()], k[1])):
        a, b = before.get(key), after.get(key)
        if a == b:
            continue
        if a is None or b is None:
            rows.append(f"{key[0]} #{key[1]}: in one file only")
            continue
        change = f"{a.get('gloss')!r} -> {b.get('gloss')!r}" if a.get("gloss") != b.get("gloss") else ""
        if a.get("parse") != b.get("parse"):
            change += f" [parse {a.get('parse')} -> {b.get('parse')}]"
        kinds[(a.get("gloss"), b.get("gloss"))] += 1
        said = sorted(set(own.get(a.get("word"), [])))
        rows.append(f"{key[0]} #{key[1]} {a.get('word')}: {change}" + (f"   (the model: {' / '.join(said)})" if said else ""))
    print(f"{len(rows)} words differ; {len(kinds)} kinds of change")
    print("\n".join(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
