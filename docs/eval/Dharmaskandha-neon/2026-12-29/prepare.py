#!/usr/bin/env python3
"""Prepare 4 restartable sections of Dharmaskandha (gretil:sa_dharmaskandha) for kavi-translate."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path("/Users/christie/Repositories/Pali/kavi")
SRC = Path("/Users/christie/Repositories/Sanskrit/gretil/texts/religious-literature/buddhist/d/Dharmaskandha.md")
OUT_ROOT = ROOT / "docs/eval/Dharmaskandha-neon/2026-12-29"
SEC_DIR = OUT_ROOT / "sections"
SEC_DIR.mkdir(parents=True, exist_ok=True)


def clean_line(ln: str) -> str:
    # Remove escaped asterisks (\* = virama/unclear akṣara) and italic restoration asterisks (*)
    ln = ln.replace("\\*", "")
    ln = ln.replace("*", "")
    # Remove escaped plus (\+)
    ln = ln.replace("\\+", "+")
    # Remove stray page/line number '(5)'
    ln = re.sub(r"\(5\)\s*", "", ln)
    # Replace /// (folio edge break) with ...
    ln = re.sub(r"\s*///\s*", " ... ", ln)
    # Replace // with || and single / with |
    ln = re.sub(r"\s*//\s*", " || ", ln)
    ln = re.sub(r"\s*/\s*", " | ", ln)
    # Collapse runs of + + + (damaged akṣaras) and .. .. into ...
    ln = re.sub(r"(?:\+\s*){2,}", "... ", ln)
    ln = re.sub(r"(?:\.\.\s*){2,}", "... ", ln)
    ln = re.sub(r"\.\.", "...", ln)
    # Normalise leading broken-word hyphen `-foo` -> `...foo` so markdown doesn't treat `- ` as a bullet
    ln = re.sub(r"^\s*-\s*", "...", ln)
    # Collapse multiple spaces and clean spacing before punctuation
    ln = re.sub(r"\s+", " ", ln).strip()
    ln = re.sub(r"\s+\|\|", " ||", ln)
    ln = re.sub(r"\s+\|", " |", ln)
    return ln


def main() -> None:
    raw = SRC.read_text(encoding="utf-8")
    body = raw.split("---", 2)[2].strip()
    lines = body.splitlines()

    sections_raw: list[tuple[int, str, list[str]]] = []
    cur_num = 0
    cur_title = ""
    cur_paras: list[str] = []

    for ln in lines:
        s = ln.strip()
        if not s or s == "# Dharmaskandha":
            continue
        m = re.match(r"^(\d+)\\?\.\s*\(([^)]+)\)(.*)$", s)
        if m:
            if cur_num > 0:
                sections_raw.append((cur_num, cur_title, cur_paras))
            cur_num = int(m.group(1))
            # Fix typo in heading 18: cetaḥsamadhiḥ -> cetaḥsamādhiḥ
            cur_title = m.group(2).strip().replace("cetaḥsamadhiḥ", "cetaḥsamādhiḥ")
            rest = m.group(3).strip()
            cur_paras = [clean_line(rest)] if rest else []
        else:
            cl = clean_line(s)
            if cl:
                cur_paras.append(cl)
    if cur_num > 0:
        sections_raw.append((cur_num, cur_title, cur_paras))

    parts_spec = [
        ("p01", "Part 1: Sections 1–6 (avidyāpratyayāḥ saṃskārāḥ – nāmarūpapratyayaḥ sparśaḥ)", range(1, 7)),
        ("p02", "Part 2: Sections 7–10 (ṣaḍāyatanapratyayaḥ sparśaḥ – tṛṣṇāpratyayam upādānam)", range(7, 11)),
        ("p03", "Part 3: Sections 11–16 (upādānapratyayo bhavaḥ – upāsakaḥ)", range(11, 17)),
        ("p04", "Part 4: Sections 17–19+ (pañcopāsakasya śikṣāpadāni – maitrī, karuṇā, muditā, upekṣā)", range(17, 25)),
    ]

    manifest_parts = []
    tot_paras = 0
    tot_words = 0

    for pid, ptitle, num_range in parts_spec:
        part_secs = [s for s in sections_raw if s[0] in num_range]
        out_lines = [f"# Dharmaskandha — {ptitle}", ""]
        p_paras = 0
        p_words = 0
        sec_nums = []
        for num, stitle, paras in part_secs:
            sec_nums.append(num)
            out_lines.append(f"## {num}. {stitle}")
            out_lines.append("")
            for para in paras:
                out_lines.append(para)
                out_lines.append("")
                p_paras += 1
                p_words += len(re.findall(r"[a-zA-ZāīūṛṝḷṃḥṅñṭḍṇśṣĀĪŪṚṜḶṂḤṄÑṬḌṆŚṢ']+", para))

        out_path = SEC_DIR / f"{pid}.md"
        out_path.write_text("\n".join(out_lines).rstrip() + "\n", encoding="utf-8")
        tot_paras += p_paras
        tot_words += p_words
        manifest_parts.append({
            "id": pid,
            "title": ptitle,
            "sections": sec_nums,
            "paragraphs": p_paras,
            "words": p_words,
            "input": str(out_path.relative_to(ROOT)),
            "run_dir": f"docs/eval/Dharmaskandha-neon/2026-12-29/runs/{pid}",
            "status": "pending",
        })
        print(f"{pid}: sections {sec_nums[0]}–{sec_nums[-1]}, {p_paras} paras, {p_words} words -> {out_path.name}")

    manifest = {
        "text": "Dharmaskandha",
        "source": str(SRC),
        "gretil_id": "sa_dharmaskandha",
        "edition": "Siglinde Dietz (1984) + Kazunobu Matsuda (1986), via gretil:sa_dharmaskandha",
        "date": "2026-12-29",
        "cleanup": {
            "stripped_editorial_restoration_asterisks": True,
            "stripped_escaped_virama_asterisks": True,
            "converted_dandas_slash_to_pipe": True,
            "converted_lacuna_markers_to_ellipsis": True,
            "converted_leading_fragment_hyphens_to_ellipsis": True,
            "stripped_stray_line_number_5": True,
            "converted_numbered_section_headers_to_h2": True,
        },
        "total_parts": len(manifest_parts),
        "total_paragraphs": tot_paras,
        "total_words": tot_words,
        "parts": manifest_parts,
    }
    (OUT_ROOT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"TOTAL: {len(manifest_parts)} parts, {tot_paras} paragraphs, {tot_words} words")


if __name__ == "__main__":
    main()
