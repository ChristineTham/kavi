#!/usr/bin/env python3
"""Mechanical checks of the two final pages (an aid for reading).

  python3 page_checks.py ENGLISH.md INTERLINEAR.md KAVI_ENGLISH.md OUT.md"""
import re
import sys
from pathlib import Path


def main() -> int:
    en = Path(sys.argv[1]).read_text(encoding="utf-8")
    il = Path(sys.argv[2]).read_text(encoding="utf-8")
    kv = Path(sys.argv[3]).read_text(encoding="utf-8")
    out = ["# Checks of the final pages", ""]
    def count(name, pat, text):
        hits = re.findall(pat, text)
        out.append(f"- {name}: {len(hits)}" + (f" ({', '.join(sorted(set(hits))[:8])})" if hits else ""))
    for name, text in (("english.md", en), ("interlinear.md", il)):
        out.append(f"## {name}")
        count("marks left by the build (⟦ ⟧)", r"[⟦⟧]", text)
        count("two backticks together", r"``", text)
        count("a term span whose gloss begins with an article", r"`[^`]+` \((?:the|a|an) [^)]*\)", text)
        count("a or an wrong before a term", r"\b(?:a `[aāiīuūṛeo]|an `[^aāiīuūṛeoAĀIĪUŪEO])", text)
        count("a doubled word", r"\b(\w+) \1\b", text)
        count("a full stop after a dash", r"—\.", text)
        count("a word left in Sanskrit outside backticks (diacritic, not a name)", r"(?<![`\w])(?!Bhagavān|Kātyāyana|Gautama|Saṃgha|Mūlamadhyamakakārikā|Nāgārjuna)[a-zāīūṛṝḷṅñṭḍṇśṣṃḥ]*[āīūṛṝḷṅñṭḍṇśṣṃḥ][a-zāīūṛṝḷṅñṭḍṇśṣṃḥ]*(?![`\w])", text.split("---", 2)[-1] if name == "english.md" else "")
    out.append("## the English page against kavi's")
    en_lines, kv_lines = en.split("\n"), kv.split("\n")
    out.append(f"- lines: {len(en_lines)} against {len(kv_lines)}; headings: {len(re.findall(r'^#', en, re.M))} against {len(re.findall(r'^#', kv, re.M))}")
    paras = [p for p in en.split("\n\n") if p.strip() and not p.lstrip().startswith(("#", "---"))]
    out.append(f"- paragraphs that are not two lines: {[p[:50] for p in paras if len(p.strip().split(chr(10))) != 2][:6]}")
    spans = re.findall(r"`([^`]+)` \(([^)]*)\)", en)
    out.append(f"- glossed term spans: {len(spans)}; bare term spans: {len(re.findall(r'`[^`]+`(?! \()', en))}")
    Path(sys.argv[4]).write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
