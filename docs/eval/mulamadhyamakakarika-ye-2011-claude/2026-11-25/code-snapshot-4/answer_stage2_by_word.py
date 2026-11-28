#!/usr/bin/env python3
"""Answer the Stage 2 calls of a `kavi_agent.py run` from a recorded run of the same text, with no model, when the code has changed between the two.

  answer_stage2_by_word.py EXCHANGE CALLS.jsonl [KAVI_AGENT.py]

(the third argument names the copy of the skill's `kavi_agent.py` to ask for the waiting call; the skill's own by default)

The calls that ask for parses and glosses are built from the text and the lexicon alone. Each must be the recorded call word for word: that is checked,
and the run is stopped if one is not; then it gets the recorded reply.

The short call that asks compound glosses again lists the words whose first gloss the code flags, and numbers them. When the code's treatment of the
first glosses changes, the list changes, and the recorded reply, which numbers its answers by the old list, would be given to other words (on 2026-11-29
ten words got "being existent together", the answer for sahabhāva, which was no longer on the list). So that call is answered word by word: a word that
was asked in the recorded call with the same first gloss gets the gloss the model gave it then; a word that was not asked then, or with another first
gloss, keeps its first gloss (what the model wrote in the first place), and is named in the output."""
import json
import re
import subprocess
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parents[5] / ".claude" / "skills" / "kavi-translate" / "scripts"
ITEM_RE = re.compile(r'^(\d+)\. (\S+) = .*; first gloss: "(.*)"$', re.M)


def main() -> int:
    exchange, record = sys.argv[1], sys.argv[2]
    agent = sys.argv[3] if len(sys.argv) > 3 else str(SKILL / "kavi_agent.py")
    calls = [json.loads(line) for line in Path(record).read_text(encoding="utf-8").splitlines() if line.strip()]
    calls = [c for c in calls if c.get("stage") == "stage2" and c.get("reply")]
    plain = [c for c in calls if c.get("part") != "compound glosses"]
    again: dict[tuple[str, str], list[str]] = {}             # (word, first gloss) -> the glosses the model gave when asked again, in order
    for c in calls:
        if c.get("part") == "compound glosses":
            asked = {int(n): (word, first) for n, word, first in ITEM_RE.findall(c["messages"][-1]["content"])}
            for w in json.loads(c["reply"]).get("words", []):
                if w.get("n") in asked:
                    again.setdefault(asked[w["n"]], []).append(w["gloss"])
    after = 0
    while True:
        out = subprocess.run([sys.executable, agent, "next", exchange, "--after", str(after), "--timeout", "300"], capture_output=True, text=True)
        head = out.stdout.strip().splitlines()[0] if out.stdout.strip() else ""
        print(head)
        if not head.startswith("CALL "):
            return out.returncode
        n = int(head.split()[1])
        paths = {key: line.split(":", 1)[1].split(" (")[0].strip() for line in out.stdout.splitlines() for key in ("prompt", "reply") if line.startswith(key + ":")}
        prompt = Path(paths["prompt"]).read_text(encoding="utf-8")
        if "compound glosses" in head:
            words = []
            for i, word, first in ITEM_RE.findall(prompt):
                known = again.get((word, first))
                if known:
                    gloss = known.pop(0) if len(known) > 1 else known[0]
                else:
                    gloss = first
                    print(f"   {i}. {word}: not asked in the recorded call with the first gloss {first!r}: the first gloss stands")
                words.append({"n": int(i), "gloss": gloss})
            reply = json.dumps({"words": words}, ensure_ascii=False)
            print(f"   {len(words)} compound glosses answered word by word")
        else:
            if not plain:
                print("no recorded reply left for stage2")
                (Path(exchange) / "ABORT").touch()
                return 3
            c = plain.pop(0)
            if any(m["content"].strip() not in prompt for m in c["messages"]):
                print(f"call {n} is not the recorded call {c.get('n')} word for word: its recorded reply is not an answer to it")
                (Path(exchange) / "ABORT").touch()
                return 4
            reply = c["reply"]
        tmp = Path(paths["reply"] + ".part")
        tmp.write_text(reply, encoding="utf-8")
        tmp.replace(paths["reply"])
        after = n


if __name__ == "__main__":
    sys.exit(main())
