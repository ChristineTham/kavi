#!/usr/bin/env python3
"""The words of a Stage 2 exchange for which the model named another candidate than the lexicon's first.

  python3 stage2_departures.py EXCHANGE_DIR [--calls 1-3] > departures.md

Reads each NNN.prompt.md (the candidates the lexicon offered, in its order) and NNN.reply.txt (the model's answer) of an exchange folder of kavi_agent.py.
Under `--parse-policy lexicon` (the default for Sanskrit) line 2 of the interlinear is the lexicon's first candidate; under `model` it is the model's. No model runs."""
import json
import re
import sys
from pathlib import Path


def candidates(prompt: str) -> dict:
    out, unit, word = {}, None, None
    for line in prompt.split("\n"):
        m = re.match(r"^\[(\d+(?:\.\d+)*)\] (.*)$", line)
        if m:
            unit, word = m.group(1), None
            out[unit] = {"source": m.group(2), "words": {}}
            continue
        m = re.match(r"^  (\d+)\. (.+)$", line)
        if m and unit:
            word = int(m.group(1))
            out[unit]["words"][word] = {"word": m.group(2).strip(), "cands": []}
            continue
        m = re.match(r"^     (\d+)\. (.+)$", line)
        if m and unit and word:
            out[unit]["words"][word]["cands"].append(m.group(2).split(" — ")[0].strip())
    return out


def main() -> int:
    folder = Path(sys.argv[1])
    only = None
    if "--calls" in sys.argv:
        a, _, b = sys.argv[sys.argv.index("--calls") + 1].partition("-")
        only = range(int(a), int(b or a) + 1)
    rows, words, units = [], 0, 0
    for reply in sorted(folder.glob("[0-9][0-9][0-9].reply.txt")):
        n = int(reply.name[:3])
        if only and n not in only:
            continue
        prompt = (folder / f"{reply.name[:3]}.prompt.md").read_text(encoding="utf-8")
        if "candidate parses" not in prompt:
            continue                                       # a call that asks compound glosses again
        cands = candidates(prompt)
        try:
            answer = json.loads(reply.read_text(encoding="utf-8"))
        except ValueError:
            continue
        for u in answer.get("units", []):
            units += 1
            c = cands.get(str(u.get("n")), {"source": "", "words": {}})
            for w in u.get("words", []):
                words += 1
                k = w.get("parse")
                offered = c["words"].get(w.get("n"), {"cands": []})["cands"]
                if isinstance(k, int) and k != 1 and offered:
                    first = offered[0]
                    chosen = offered[k - 1] if 1 <= k <= len(offered) else f"(no candidate {k})"
                    rows.append((n, str(u.get("n")), c["source"], w.get("word", ""), first, chosen, w.get("form", ""), w.get("gloss", "")))
    print(f"# Stage 2: the model's choice of candidate where it is not the lexicon's first\n")
    print(f"{units} units, {words} words answered; the model named another candidate than the first for {len(rows)} words ({100 * len(rows) / max(1, words):.1f}%).\n")
    print("| call | unit | word | the lexicon's first candidate | the model's candidate | the model's gloss | the sentence |")
    print("| ---: | :--- | :--- | :--- | :--- | :--- | :--- |")
    for n, unit, source, word, first, chosen, form, gloss in rows:
        print(f"| {n} | {unit} | {word} | {first} | {chosen} | {gloss} | {source} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
