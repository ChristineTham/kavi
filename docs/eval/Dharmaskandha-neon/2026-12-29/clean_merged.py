#!/usr/bin/env python3
"""Clean merged Dharmaskandha pages and verify every invariant."""
from __future__ import annotations

import re
import shutil
from collections import Counter
from pathlib import Path

ROOT = Path("/Users/christie/Repositories/Pali/kavi")
OUT_ROOT = ROOT / "docs/eval/Dharmaskandha-neon/2026-12-29"
RAW_DIR = OUT_ROOT / "merged-raw"
MERGED_DIR = OUT_ROOT / "merged"

BHSD_GRHAPATI_LEAK = "gṛhapati (= Pali gahapati), lit. householder, in ˚tiratna, as one of the 7 ‘jewels’ of a cakravartin: LV"


def clean_prose_line(line: str) -> str:
    # 1. English outflows (2x)
    line = line.replace("exhaustion of the outflows", "exhaustion of the `āsrava` (defilements)")
    # 2. A bhikṣavo, bhikṣus, -> A bhikṣu, bhikṣus,
    line = line.replace("A bhikṣavo, bhikṣus,", "A bhikṣu, bhikṣus,")
    # 3. Missing period after 'Feeling has contact as cause'
    if line.endswith("Feeling has contact as cause"):
        line = line + "."
    # 4. bandhanapālakāḥ occupation polish
    line = line.replace("keepers of `bandhana` (bondage)", "jailers")
    line = line.replace("keepers of bondage", "jailers")
    # 5. Sentence-initial lowercase fixes (5x)
    line = re.sub(
        r'([.?!]\s+"?)(for|tṛṣṇā|vedanā|sparśa|upādāna)\b',
        lambda m: m.group(1) + m.group(2)[0].upper() + m.group(2)[1:],
        line,
    )
    return line


def clean_l3_line(line: str) -> str:
    line = line.replace(BHSD_GRHAPATI_LEAK, "householder")
    line = re.sub(r"\bclinging\b", "fuel", line)
    line = re.sub(r"\bClinging\b", "Fuel", line)
    line = re.sub(r"\boutflows\b", "defilements", line)
    line = re.sub(r"\boutflow\b", "defilement", line)
    return line


def deduplicate_first_use(lines: list[str], is_interlinear: bool = False) -> tuple[list[str], int]:
    seen: set[str] = set()
    removed = 0
    rx = re.compile(r"`([^`]+)`\s*\(([^)]+)\)")

    def sub_fn(m: re.Match) -> str:
        nonlocal removed
        term = m.group(1)
        key = term.lower()
        if key not in seen:
            seen.add(key)
            return m.group(0)
        removed += 1
        gloss = m.group(2).strip()
        gloss_last = gloss.split()[-1].lower() if gloss else ""
        is_plural_gloss = (
            gloss_last.endswith("s")
            and not gloss_last.endswith(("ss", "us", "is", "ness", "as"))
            and gloss_last not in {"focus", "thus"}
        )
        if is_plural_gloss and not term.endswith("s"):
            return term + "s"
        return term

    out: list[str] = []
    in_fm = False
    for idx, ln in enumerate(lines):
        if idx == 0 and ln == "---":
            in_fm = True
            out.append(ln)
            continue
        if in_fm:
            out.append(ln)
            if ln == "---":
                in_fm = False
            continue
        if ln.startswith("#"):
            out.append(ln)
            continue
        if is_interlinear:
            if re.match(r"^\d+\.\d+\s+", ln) or " | " in ln or any(ch in ln for ch in ("⏏️", "🚹", "🚺", "🚻", "🟢", "🔵", "*️⃣")):
                out.append(ln)
                continue
        new_ln = rx.sub(sub_fn, ln)
        new_ln = re.sub(
            r'([.?!]\s+"?|^"?)(rūpa|vedanā|saṃjñā|saṃskāras?|vijñāna|citta|avidyā|tṛṣṇā|upādāna|bhava|jāti|sparśa|duḥkha|sukha|dharma|sattvas?|āsrava|hetu|pratyaya|śīla|samādhi|dhyāna|prajñā|nirvāṇa|saṃsāra|ākāśa|karman|skandhas?|dhātu|āyatana|ṣaḍāyatana|indriya|dṛṣṭi|puṇya|smṛti|moha|rāga|dveṣa)\b',
            lambda m: m.group(1) + m.group(2)[0].upper() + m.group(2)[1:],
            new_ln,
        )
        out.append(new_ln)
    return out, removed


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


def main() -> None:
    if not RAW_DIR.exists():
        RAW_DIR.mkdir(parents=True, exist_ok=True)
        shutil.copy2(MERGED_DIR / "english.md", RAW_DIR / "english.md")
        shutil.copy2(MERGED_DIR / "interlinear.md", RAW_DIR / "interlinear.md")
        print("Backed up raw merged files to merged-raw/")

    # --- English ---
    eng_lines = (RAW_DIR / "english.md").read_text(encoding="utf-8").splitlines()
    fm_end = eng_lines.index("---", 1) + 1 if eng_lines[0] == "---" else 0
    cleaned_eng = [
        ln if (i < fm_end or ln.startswith("#") or not ln.strip()) else clean_prose_line(ln)
        for i, ln in enumerate(eng_lines)
    ]
    cleaned_eng, eng_dedup = deduplicate_first_use(cleaned_eng, is_interlinear=False)
    eng_final = "\n".join(cleaned_eng).rstrip() + "\n"
    (MERGED_DIR / "english.md").write_text(eng_final, encoding="utf-8")

    # --- Interlinear ---
    inter_raw = (RAW_DIR / "interlinear.md").read_text(encoding="utf-8")
    # Fix 169.1 bhaga+yuṣmad -> bhagavat
    inter_raw = inter_raw.replace("*️⃣🤟🚹⨁①🆎(bhaga+yuṣmad)", "🚹⨀①(bhagavat)")

    out_blocks: list[str] = []
    for b in re.split(r"\n\s*\n", inter_raw.strip()):
        bl = b.splitlines()
        if not bl:
            continue
        if re.match(r"^\d+\.\d+\s+", bl[0]):
            if len(bl) != 4:
                raise RuntimeError(f"Expected 4-line block, got {len(bl)}: {bl[0][:60]}")
            l1 = bl[0].rstrip() + "  "
            l2 = bl[1].rstrip() + "  "
            l3 = clean_l3_line(bl[2].rstrip()) + "  "
            l4 = clean_prose_line(bl[3].rstrip())
            out_blocks.append("\n".join([l1, l2, l3, l4]))
        else:
            out_blocks.append("\n".join(bl))

    inter_lines = "\n\n".join(out_blocks).splitlines()
    inter_lines, inter_dedup = deduplicate_first_use(inter_lines, is_interlinear=True)
    inter_final = "\n".join(inter_lines).rstrip() + "\n"
    (MERGED_DIR / "interlinear.md").write_text(inter_final, encoding="utf-8")

    # --- Verification ---
    eng_body = "\n".join(eng_final.splitlines()[fm_end:])
    eng_paras = [p for p in re.split(r"\n\s*\n", eng_body.strip()) if p.strip() and not p.strip().startswith("#")]
    inter_paras = set()
    inter_sents, non_4, l2_l3_bad = 0, 0, 0
    for b in re.split(r"\n\s*\n", inter_final.strip()):
        bl = [ln.rstrip() for ln in b.splitlines() if ln.strip()]
        if not bl or bl[0].startswith("#") or bl[0].startswith("---"):
            continue
        if len(bl) != 4:
            non_4 += 1
            continue
        m = re.match(r"^(\d+)\.(\d+)\s+", bl[0])
        if not m:
            non_4 += 1
            continue
        inter_paras.add(int(m.group(1)))
        inter_sents += 1
        if len(split_l2(bl[1])) != len([t.strip() for t in bl[2].split("|")]):
            l2_l3_bad += 1

    print(f"Cleaned merged/english.md (deduplicated {eng_dedup} repeat first-use glosses)")
    print(f"Cleaned merged/interlinear.md (deduplicated {inter_dedup} repeat first-use glosses)")
    checks = {
        "english_paragraphs": len(eng_paras),
        "interlinear_paragraphs": len(inter_paras),
        "interlinear_sentences": inter_sents,
        "interlinear_non_4line": non_4,
        "interlinear_l2_l3_mismatch": l2_l3_bad,
        "inter_bhaga_yusmad": inter_final.count("bhaga+yuṣmad"),
        "inter_bhsd_leak": inter_final.count("˚tiratna"),
        "inter_l3_avoid": len(re.findall(r"\b(?:clinging|outflows?|monks?)\b", "\n".join(ln for ln in inter_final.splitlines() if " | " in ln), re.I)),
        "eng_outflows": len(re.findall(r"\boutflows?\b", eng_body, re.I)),
        "eng_a_bhiksavo": len(re.findall(r"\bA bhikṣavo\b", eng_body)),
        "eng_lower_after_punct": len(re.findall(r'[.?]\s+"?(?:for|tṛṣṇā|vedanā|sparśa|upādāna)\b', eng_body)),
        "eng_missing_period_feeling": len(re.findall(r"Feeling has contact as cause$", eng_body, re.M)),
        "eng_duplicate_first_use": sum(1 for _, c in Counter(m.group(1).lower() for m in re.finditer(r"`([^`]+)`\s*\([^)]+\)", eng_body)).items() if c > 1),
        "eng_odd_backticks": eng_body.count("`") % 2,
    }
    print("=== POST-CLEAN VERIFICATION ===")
    for k, v in checks.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
