#!/usr/bin/env python3
"""Merge Dharmaskandha p01–p04 into unified English & interlinear pages and run full audit."""
from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("/Users/christie/Repositories/Pali/kavi")
OUT_ROOT = ROOT / "docs/eval/Dharmaskandha-neon/2026-12-29"
MANIFEST = json.loads((OUT_ROOT / "manifest.json").read_text(encoding="utf-8"))
MERGED_DIR = OUT_ROOT / "merged"
MERGED_DIR.mkdir(parents=True, exist_ok=True)

FRONTMATTER = """---
title: "Dharmaskandha"
english_title: "Collection of Dharmas"
edition: gretil:sa_dharmaskandha
gretil_id: sa_dharmaskandha
language: sa
script: iast
buddhist: true
source_url: "https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_dharmaskandha.xml"
source_edition: 'Siglinde Dietz: Fragmente des Dharmaskandha - Ein Abhidharma-Text in Sanskrit aus Gilgit. Göttingen 1984 (Abhandlungen der Akademie der Wissenschaften in Göttingen, 142) = DhskD: fols. 3-20, 26, and Kazunobu Matsuda: "Newly Identified Sanskrit Fragments of the Dharmaskandha in the Gilgit manuscripts" (1), Kyoto 1986, GBM 151-156; DhskM = fols. 21, 22, 27.'
contributors:
- 'data entry: Klaus Wille'
- 'contribution to GRETIL: Klaus Wille'
- 'initial normalization and conversion to legacy GRETIL formats: Reinhold Grünendahl'
- 'normalization and conversion to TEI-conformant markup: Maximilian Mehner'
licence: Distributed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License.
---"""


def split_l2(line: str) -> list[str]:
    toks, buf, depth = [], [], 0
    for ch in line.strip():
        if ch == "(":
            depth += 1
            buf.append(ch)
        elif ch == ")":
            depth = max(0, depth - 1)
            buf.append(ch)
        elif ch.isspace() and depth == 0:
            if buf:
                toks.append("".join(buf))
                buf = []
        else:
            buf.append(ch)
    if buf:
        toks.append("".join(buf))
    return toks


def strip_h1(text: str) -> str:
    lines = text.splitlines()
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and lines[i].startswith("# "):
        i += 1
    return "\n".join(lines[i:]).strip()


def main() -> None:
    eng_out: list[str] = [FRONTMATTER, "", "# Dharmaskandha", ""]
    inter_out: list[str] = [FRONTMATTER, "", "# Dharmaskandha", ""]

    global_para = 0
    total_eng_paras = 0
    total_inter_sents = 0
    grouped_paras: list[dict] = []
    parity: list[dict] = []

    for part in MANIFEST["parts"]:
        pid = part["id"]
        rdir = ROOT / part["run_dir"] / "run"

        eng_body = strip_h1((rdir / "english.md").read_text(encoding="utf-8"))
        inter_body = strip_h1((rdir / "interlinear.md").read_text(encoding="utf-8"))

        eng_blocks = [b.strip() for b in re.split(r"\n\s*\n", eng_body) if b.strip()]
        p_eng_paras = 0
        for b in eng_blocks:
            eng_out.append(b)
            eng_out.append("")
            if not b.startswith("#"):
                p_eng_paras += 1
        total_eng_paras += p_eng_paras

        inter_blocks = [
            [ln.rstrip() for ln in b.splitlines() if ln.strip()]
            for b in re.split(r"\n\s*\n", inter_body)
            if b.strip()
        ]
        local_para_map: dict[int, int] = {}
        p_inter_sents = 0
        for bl in inter_blocks:
            if bl[0].startswith("#"):
                inter_out.extend(bl)
                inter_out.append("")
                continue
            m = re.match(r"^(\d+)\.(\d+)\s+(.*)$", bl[0])
            if m:
                lp = int(m.group(1))
                ls = int(m.group(2))
                rest = m.group(3)
                if lp not in local_para_map:
                    global_para += 1
                    local_para_map[lp] = global_para
                gp = local_para_map[lp]
                if len(bl) == 4:
                    inter_out.extend([f"{gp}.{ls} {rest}  ", bl[1] + "  ", bl[2] + "  ", bl[3], ""])
                elif len(bl) == 3:
                    inter_out.extend([f"{gp}.{ls} {rest}  ", bl[1] + "  ", bl[2], ""])
                else:
                    raise RuntimeError(f"{pid}: unexpected {len(bl)}-line block: {bl[0]!r}")
                p_inter_sents += 1
                total_inter_sents += 1
            else:
                grouped_paras.append({"part": pid, "global_para": global_para, "lines": len(bl)})
                inter_out.extend(bl)
                inter_out.append("")

        parity.append({
            "id": pid,
            "expected_paras": part["paragraphs"],
            "eng_paras": p_eng_paras,
            "inter_paras": len(local_para_map),
            "inter_sents": p_inter_sents,
        })

    eng_text = "\n".join(eng_out).rstrip() + "\n"
    inter_text = "\n".join(inter_out).rstrip() + "\n"
    (MERGED_DIR / "english.md").write_text(eng_text, encoding="utf-8")
    (MERGED_DIR / "interlinear.md").write_text(inter_text, encoding="utf-8")

    # --- Run stats ---
    calls_total = 0
    secs_total = 0.0
    in_toks = 0
    out_toks = 0
    stage_counts: Counter[str] = Counter()
    s2_totals: Counter[str] = Counter()
    s3_totals: Counter[str] = Counter()
    part_stats = []

    for part in MANIFEST["parts"]:
        rroot = ROOT / part["run_dir"]
        calls = [json.loads(l) for l in (rroot / "run/calls.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        done = json.loads((rroot / "exchange/DONE").read_text(encoding="utf-8"))
        calls_total += len(calls)
        secs_total += float(done.get("seconds", 0.0))
        for c in calls:
            stage_counts[c.get("stage", "?")] += 1
            in_toks += int(c.get("prompt_tokens") or 0)
            out_toks += int(c.get("tokens") or 0)
        rep = (rroot / "run/report.md").read_text(encoding="utf-8")
        m_s2 = re.search(
            r"(\d+)\s+unit\(s\)\s+asked.*?words unanswered:\s*(\d+);\s*compound glosses asked again:\s*(\d+),\s*changed:\s*(\d+).*?named another candidate than the first for\s*(\d+)\s*word\(s\)",
            rep,
        )
        if m_s2:
            s2_totals["units"] += int(m_s2.group(1))
            s2_totals["words_unanswered"] += int(m_s2.group(2))
            s2_totals["compound_reasked"] += int(m_s2.group(3))
            s2_totals["compound_changed"] += int(m_s2.group(4))
            s2_totals["parse_overrides"] += int(m_s2.group(5))
        m_s3 = re.search(
            r"(\d+)\s+unit\(s\):\s*(\d+)\s+are the free translation's own words unchanged,\s*(\d+)\s+were edited.*?(\d+)\s+written new.*?glosses stood in for\s*(\d+).*?Edit passes\s*(\d+).*?(\d+)\s+edit\(s\)\s+proposed,\s*(\d+)\s+applied\s*\((\d+)\s+grounded on the grammar.*?(\d+)\s+on its meaning\),\s*(\d+)\s+refused.*?judge calls\s*(\d+),\s*edited sentences kept\s*(\d+),\s*put back\s*(\d+);\s*problems the checks found:\s*(\d+)\s+at the start,\s*(\d+)\s+at the end;\s*converged:\s*(True|False);\s*backstop reached:\s*(True|False);.*?warnings\s*(\d+)",
            rep,
        )
        if m_s3:
            s3_totals["units"] += int(m_s3.group(1))
            s3_totals["unchanged"] += int(m_s3.group(2))
            s3_totals["edited"] += int(m_s3.group(3))
            s3_totals["written_new"] += int(m_s3.group(4))
            s3_totals["glosses_stood_in"] += int(m_s3.group(5))
            s3_totals["edit_passes"] += int(m_s3.group(6))
            s3_totals["edits_proposed"] += int(m_s3.group(7))
            s3_totals["edits_applied"] += int(m_s3.group(8))
            s3_totals["grounded_grammar"] += int(m_s3.group(9))
            s3_totals["grounded_meaning"] += int(m_s3.group(10))
            s3_totals["edits_refused"] += int(m_s3.group(11))
            s3_totals["judge_calls"] += int(m_s3.group(12))
            s3_totals["kept"] += int(m_s3.group(13))
            s3_totals["put_back"] += int(m_s3.group(14))
            s3_totals["problems_start"] += int(m_s3.group(15))
            s3_totals["problems_end"] += int(m_s3.group(16))
            if m_s3.group(17) == "True":
                s3_totals["converged_parts"] += 1
            if m_s3.group(18) == "True":
                s3_totals["backstop_parts"] += 1
            s3_totals["warnings"] += int(m_s3.group(19))
        part_stats.append({
            "id": part["id"],
            "words": part["words"],
            "paras": part["paragraphs"],
            "calls": len(calls),
            "seconds": round(float(done.get("seconds", 0.0)), 1),
        })

    # --- English audit ---
    eng_lines = eng_text.splitlines()
    fm_end = eng_lines.index("---", 1) + 1 if eng_lines[0] == "---" else 0

    patterns = {
        "mw_dict_leak": (r"(?:Hariv\.|Kathās\.|MBh\.|Pāṇ\.|ŚBr\.|Divyāv\.|Lalit\.|SaddhP\.|BHSD|MW\b|˚|deva—putra)", 0),
        "outflows": (r"\boutflows?\b", re.I),
        "effluents_cankers_taints": (r"\b(?:effluents?|cankers?|taints?|influx(?:es)?|non-inflow)\b", re.I),
        "clinging_grasping_approp": (r"\b(?:clinging|grasping|appropriation)\b", re.I),
        "fetters_shackles": (r"\b(?:fetters?|shackles?|chains?)\b", re.I),
        "enlightenment": (r"\benlighten(?:ment|ed|ing)?\b", re.I),
        "noble_truth": (r"\bnoble\s+truths?\b", re.I),
        "element": (r"\belements?\b", re.I),
        "aggregate": (r"\baggregates?\b", re.I),
        "volitional_mental_form": (r"\b(?:volitional|mental)\s+formations?\b", re.I),
        "dependent_orig": (r"\bdependent(?:ly)?\s+(?:origination|originated|arising|arisen|co-arising)\b", re.I),
        "worldling": (r"\bworldlings?\b", re.I),
        "Blessed_Venerable_monk": (r"\b(?:Blessed\s+One|Venerable|monks?|nuns?|mendicants?)\b", 0),
        "Dhamma_Nibbana_Sangha": (r"\b(?:Dhamma|Nibbāna|Saṅgha)\b", 0),
        "mindfulness": (r"\bmindfulness\b", re.I),
        "loving_kindness_holy": (r"\b(?:loving-kindness|holy\s+life|pure\s+life|celibacy)\b", re.I),
        "concentration_trance_moral": (r"\b(?:concentration|trances?|absorptions?|morality|precepts?|faith)\b", re.I),
        "corruptions_afflictions": (r"\b(?:corruptions?|afflictions?)\b", re.I),
        "suffering": (r"\bsuffering\b", re.I),
        "perception": (r"\bperceptions?\b", re.I),
        "becoming_rebirth": (r"\b(?:becoming|rebirths?|re-becoming)\b", re.I),
        "solitary_buddha": (r"\bsolitary\s+(?:Buddha|Jina)s?\b", re.I),
        "vocative_in_nom": (r"\b(?:[Aa]|the|that|this)\s+bhikṣavo\b|\bA\s+bhikṣuṇīs?\b", 0),
        "art_prep_glitch": (r"\b(?:the\s+of|of\s+the\s+of|in\s+terms\s+of\s+in|through\s+that\s+by|the\s+the|a\s+the|the\s+a|in\s+in|to\s+to|of\s+of)\b", re.I),
        "an_cons": (r"\b(?:An|an)\s+`?(?:bh|c|d|g|j|k|l|m|n|p|r|s|ś|ṣ|t|v)[a-zāīūṛṃḥṅñṭḍṇśṣ]+`?", 0),
        "a_vow_skt": (r"\b(?:A|a)\s+`?(?:āsrava|ātman|ākāśa|āyatana|avidyā|arhat|anitya|abhisaṃskāra|upādāna|upāya|indriya|ātmadṛṣṭi|ārya|upāsaka)[a-zāīūṛṃḥṅñṭḍṇśṣ]*`?", 0),
        "lower_after_punct": (r'[.?]\s+"?(?:for|suchness|bodhisattvas?|rūpa|vedanā|saṃjñā|saṃskāras?|vijñāna|citta|avidyā|tṛṣṇā|upādāna|bhava|jāti|sparśa|duḥkha|sukha|dharma|sattva)\b', 0),
        "curly_quotes": (r"[“”‘’]", 0),
        "doubled_word": (r"\b([a-zāīūṛṝḷṃḥṅñṭḍṇśṣ]{2,})\s+\1\b", re.I),
        "us_spelling": (r"\b(?:realiz|recogniz|analyz|characteriz|actualiz|conceptualiz|honor|favor|color|behavior|aging|traveling|traveled|defense|offense|center|splendor|odor|savor|endeavor|labor|neighbor|marvelous|skillful|fulfill|worshiped|practiced|practicing|canceled|labeled|judgment|armor)\w*\b", re.I),
        "placeholders_braces": (r"%%\d+%%|[{}]", 0),
    }

    eng_findings: dict[str, list] = {}
    for name, (pat, flags) in patterns.items():
        rx = re.compile(pat, flags)
        hits = []
        for i, ln in enumerate(eng_lines, 1):
            if i <= fm_end or ln.startswith("#"):
                continue
            for m in rx.finditer(ln):
                w = m.group(0)
                if name == "an_cons" and w.split()[-1].strip("`").lower().startswith(("hon", "hour", "heir", "herb")):
                    continue
                if name == "doubled_word" and m.group(1).lower() in {"that", "had", "very", "well", "more", "so"}:
                    continue
                hits.append((i, w, ln[max(0, m.start()-25):m.end()+30]))
        if hits:
            eng_findings[name] = hits

    first_use = Counter(
        m.group(1).lower()
        for i, ln in enumerate(eng_lines, 1)
        if i > fm_end and not ln.startswith("#")
        for m in re.finditer(r"`([^`]+)`\s*\([^)]+\)", ln)
    )

    # --- Interlinear audit ---
    l2_l3_bad = []
    bhaga_yusmad = []
    l3_leaks = []
    l3_avoid = Counter()
    total_toks = 0
    unknown_q = 0
    rx_l3_leak = re.compile(r"(?:Hariv\.|Kathās\.|MBh\.|Pāṇ\.|ŚBr\.|˚|deva—putra|\b(?:mfn|indecl|ifc|sg|pl|du|opt|impv|aor|pf|fut)\.)")
    rx_l3_avoid = re.compile(r"\b(monks?|outflows?|effluents?|cankers?|taints?|clinging|fetters?|enlightenment|noble truth|great element|primary element|aggregates?|worldlings?|Blessed One|Venerable)\b", re.I)

    for b in re.split(r"\n\s*\n", inter_text.strip()):
        bl = [ln.rstrip() for ln in b.splitlines() if ln.strip()]
        if not bl or bl[0].startswith("#") or bl[0] == "---" or not re.match(r"^\d+\.\d+\s+", bl[0]):
            continue
        ref = bl[0].split(" ", 1)[0]
        l2 = split_l2(bl[1])
        l3 = [t.strip() for t in bl[2].split("|")]
        total_toks += len(l2)
        unknown_q += sum(1 for t in l2 if t.startswith("?("))
        if len(l2) != len(l3):
            l2_l3_bad.append((ref, len(l2), len(l3)))
        if "bhaga+yuṣmad" in bl[1]:
            bhaga_yusmad.append(ref)
        for m in rx_l3_leak.finditer(bl[2]):
            l3_leaks.append((ref, m.group(0), bl[2][max(0, m.start()-25):m.end()+25]))
        for m in rx_l3_avoid.finditer(bl[2]):
            l3_avoid[m.group(1).lower()] += 1

    audit = {
        "totals": {
            "parts": len(MANIFEST["parts"]),
            "expected_paragraphs": MANIFEST["total_paragraphs"],
            "merged_english_paragraphs": total_eng_paras,
            "merged_interlinear_paragraphs": global_para,
            "merged_interlinear_sentences": total_inter_sents,
            "merged_interlinear_tokens": total_toks,
            "l2_unknown_tokens": unknown_q,
            "calls": calls_total,
            "seconds": round(secs_total, 1),
            "prompt_tokens": in_toks,
            "output_tokens": out_toks,
            "total_tokens": in_toks + out_toks,
            "stage_calls": dict(stage_counts),
            "stage2_summary": dict(s2_totals),
            "stage3_summary": dict(s3_totals),
        },
        "parity": parity,
        "grouped_interlinear_paragraphs": grouped_paras,
        "eng_finding_counts": {k: len(v) for k, v in eng_findings.items()},
        "eng_findings_sample": {k: v[:10] for k, v in eng_findings.items()},
        "first_use_total": sum(first_use.values()),
        "first_use_unique": len(first_use),
        "first_use_duplicates": sum(1 for _, c in first_use.items() if c > 1),
        "interlinear": {
            "l2_l3_mismatch": len(l2_l3_bad),
            "l2_l3_samples": l2_l3_bad[:10],
            "bhaga_yusmad": len(bhaga_yusmad),
            "l3_leaks": len(l3_leaks),
            "l3_leak_samples": l3_leaks[:10],
            "l3_avoid": dict(l3_avoid.most_common()),
        },
        "parts": part_stats,
    }
    (OUT_ROOT / "audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print("=== DHARMASKANDHA MERGE & AUDIT SUMMARY ===")
    print(json.dumps(audit["totals"], ensure_ascii=False, indent=2))
    print("Parity:", parity)
    print("Grouped interlinear paras:", grouped_paras)
    print("English findings:", json.dumps(audit["eng_finding_counts"], ensure_ascii=False))
    print("First-use glosses:", audit["first_use_total"], "unique:", audit["first_use_unique"], "duplicated across parts:", audit["first_use_duplicates"])
    print("Interlinear:", json.dumps(audit["interlinear"], ensure_ascii=False))
    for k, v in eng_findings.items():
        print(f"\n[{k}] ({len(v)}):")
        for item in v[:8]:
            print("  ", item)


if __name__ == "__main__":
    main()
