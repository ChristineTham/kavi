#!/usr/bin/env python3
"""The word glosses of line 3 brought to the author's rulings for this text, where kavi's glossary says otherwise or says nothing.

  python3 gloss_rulings.py STAGE2.json TERM_COUNTS.json OUT.json LOG.md

The rulings are those of the author's brief for the page (buddhavacana `tools/mmk/BRIEF.md`, `RECORD.md`), the same ones the English lines were
corrected to: duḥkha "suffering" (kavi's Sanskrit glossary has "dissatisfaction"), viparyaya "distortion", yujyate and yukta "fitting", upapadyate
"possible", vidyate "is found", prasajyate "follows", saṃbhavati "comes to be", gamyate "is traversed", gamyamāna "the being gone", antavat "finite"
and ananta "infinite", upādāya "taking up", and the titles tathāgata "thus-gone one", śāstṛ "the Teacher", jina "the Conqueror". A word is known by
its lemma as kavi reads it (`TERM_COUNTS.json`, kavi's own count, whose words line up one to one with Stage 2's) or by its letters; a gloss is
changed only by the substitutions below, and every change is logged. Nothing else of the analysis is touched."""
import json
import re
import sys
from pathlib import Path

RULES = [
    (lambda w: "duḥkh" in w["surface"].lower(), [(r"\bdissatisfaction\b", "suffering")]),
    (lambda w: "viparyay" in w["surface"].lower(), [(r"\berrors\b", "distortions"), (r"\bnon-error\b", "non-distortion"), (r"\berror\b", "distortion")]),
    (lambda w: w["lemma"] in ("yujyate", "yukta"), [(r"\btenable\b", "fitting"), (r"\breasonable\b", "fitting"), (r"\bapplicable\b", "fitting")]),
    (lambda w: w["lemma"] == "upapadyate", [(r"\btenable\b", "possible")]),
    (lambda w: w["lemma"] == "vidyate", [(r"^exists$", "is found"), (r"^exist$", "are found")]),
    (lambda w: w["lemma"] in ("prasajyate", "prasakta"), [(r"\bis entailed\b", "follows"), (r"\bare entailed\b", "follow"), (r"\bwould be entailed\b", "would follow"),
                                                         (r"^entailed$", "follows"), (r" as a consequence\b", "")]),
    (lambda w: w["lemma"] == "saṃbhavati", [(r"^arise$", "come to be"), (r"^they arise$", "they come to be"), (r"^will come about$", "will come to be")]),
    (lambda w: w["lemma"] == "gamyate", [(r"^is gone$", "is traversed")]),
    (lambda w: w["lemma"] == "gamyamāna", [(r"\bwhat is being gone\b", "the being gone")]),
    (lambda w: w["lemma"] == "tathāgata", [(r"^Tathāgata$", "thus-gone one")]),
    (lambda w: w["lemma"] == "śāstṛ", [(r"^(?:the )?Śāstṛ$", "the Teacher")]),
    (lambda w: w["lemma"] == "jina", [(r"^by the Jina$", "by the Conquerors")]),
    (lambda w: "ant" in w["surface"].lower(), [(r"^not having an end$", "infinite"), (r"^without an extreme$", "infinite"), (r"^having an (?:end|extreme)$", "finite")]),
    (lambda w: w["lemma"] == "upādadāti", [(r"^depending$", "taking up"), (r"^not depending$", "not taking up")]),
]


def main() -> int:
    d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    words = {u["n"]: u["words"] for u in json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))}
    log = []
    for u in d["units"]:
        known = words.get(u["n"], [])
        if [w["word"] for w in u["words"]] != [w["surface"] for w in known]:
            raise SystemExit(f"unit {u['n']}: Stage 2's words do not line up with kavi's reading of the unit")
        for w, k in zip(u["words"], known):
            old = new = w.get("gloss", "")
            for test, subs in RULES:
                if test(k):
                    for pat, rep in subs:
                        new = re.sub(pat, rep, new)
            if new != old:
                log.append(f"- {u['n']} #{w['n']} {w['word']} ({k['lemma']}): \"{old}\" → \"{new}\"")
                w["gloss"] = new
    Path(sys.argv[3]).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    Path(sys.argv[4]).write_text("# The word glosses of line 3 changed to the author's rulings for this text\n\n" + f"{len(log)} glosses changed.\n\n" + "\n".join(log) + "\n", encoding="utf-8")
    print(len(log), "glosses changed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
