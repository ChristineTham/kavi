#!/usr/bin/env python3
"""Clean merged Aṣṭasāhasrikā Prajñāpāramitā pages and verify every invariant."""
from __future__ import annotations

import re
import shutil
from collections import Counter
from pathlib import Path

ROOT = Path("/Users/christie/Repositories/Pali/kavi")
OUT_ROOT = ROOT / "docs/eval/Aṣṭasāhasrikā-neon/2026-12-23"
RAW_DIR = OUT_ROOT / "merged-raw"
MERGED_DIR = OUT_ROOT / "merged"

NEW_FRONTMATTER = """---
title: "Aṣṭasāhasrikā Prajñāpāramitā"
english_title: "The Perfection of Wisdom in Eight Thousand Lines"
edition: bdrc:P7EA81115
bdrc_id: P7EA81115
gretil_id: sa_aSTasAhasrikA-prajJApAramitA
language: sa
script: iast
buddhist: true
source_edition: "P. L. Vaidya (1960), Buddhist Sanskrit Texts 4, via word-separated bdrc:P7EA81115 (opening homage and 32 Sanskrit chapter titles aligned with gretil:sa_aSTasAhasrikA-prajJApAramitA; includes the Chapter 28 passage restored by Seishi Karashima, ARIRIAB XVI, 2013, pp. 189–192)"
source_repository: "https://github.com/Openpecha-Data/P7EA81115"
source_url: "https://github.com/Openpecha-Data/P7EA81115"
---"""


def replace_frontmatter(text: str) -> str:
    m = re.match(r"^---\n.*?\n---", text, re.S)
    if m:
        return NEW_FRONTMATTER + text[m.end():]
    return NEW_FRONTMATTER + "\n\n" + text


def clean_prose_line(line: str) -> str:
    # 1. Normalise curly quotes to straight quotes
    line = line.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")

    # 2. Raw MW dictionary leak for devaputra
    line = line.replace("deva—putra the son of a god, Hariv. (also ˚traka, Kathās.)", "devaputras")

    # 3. Homage 1.1 bhagavatyai -> Bhagavatī
    line = line.replace(
        "Om, homage to the exalted ārya `prajñāpāramitā` (perfection of wisdom).",
        "Om, homage to Bhagavatī, the ārya `prajñāpāramitā` (perfection of wisdom).",
    )

    # 4. Ch. 28 Karashima splice artifacts
    line = line.replace(
        "If, Ānanda, as one belonging to the śrāvaka vehicle, you were to teach the Dharma in Śrāvakabhūmi to `pudgala` (persons) belonging to the śrāvaka vehicle",
        "If, Ānanda, you were to teach the Dharma in Śrāvakabhūmi to `pudgala` (persons) belonging to the śrāvaka vehicle",
    )
    line = line.replace(
        "If, Ānanda, as one belonging to the śrāvaka vehicle, you were to teach the Dharma in Śrāvakabhūmi to pudgalas belonging to the śrāvaka vehicle",
        "If, Ānanda, you were to teach the Dharma in Śrāvakabhūmi to pudgalas belonging to the śrāvaka vehicle",
    )
    line = line.replace(
        'mahāsattvas. "Even more merit than that, Ānanda, does a bodhisattva, a mahāsattva, generate.',
        "mahāsattvas. Even more merit than that, Ānanda, does a bodhisattva, a mahāsattva, generate.",
    )
    line = line.replace(
        "Leave aside teaching for a forenoon, Ānanda even for a single hour",
        "Leave aside teaching for a forenoon, Ānanda—even for a single hour",
    )
    line = re.sub(r"\bmahāsatva\b", "mahāsattva", line)

    # 5. Christine ruling #2: solitary Buddha(s) -> pratyekabuddha(s), solitary Jinas -> pratyekajinas
    line = re.sub(r"\bpratyeka-Buddhas?\b", lambda m: "pratyekabuddhas" if m.group(0).endswith("s") else "pratyekabuddha", line)
    line = re.sub(r"\bsolitary Buddhas\b", "pratyekabuddhas", line)
    line = re.sub(r"\bsolitary Buddha\b", "pratyekabuddha", line)
    line = re.sub(r"\bsolitary Jinas\b", "pratyekajinas", line)
    line = re.sub(r"\bsolitary Jina\b", "pratyekajina", line)

    # 6. Words to avoid (docs/words-to-avoid.md)
    # outflows: 4x kṣīṇāsrava, 2x niṣyanda
    line = line.replace("whose outflows were exhausted", "whose `āsrava` (defilements) were exhausted")
    line = line.replace("whose outflows are exhausted", "whose āsravas are exhausted")
    line = line.replace("with exhausted outflows", "with exhausted āsravas")
    line = line.replace("through the outflow of the perfection of wisdom", "through the natural outcome of the perfection of wisdom")
    line = line.replace("is not the outflow of the prajñāpāramitā", "is not the natural outcome of the prajñāpāramitā")

    # corruptions (doctrinal āsrava, NOT ordinary English 'corruption of other such ones')
    line = line.replace("whose corruptions are exhausted", "whose āsravas are exhausted")
    line = line.replace("freed from corruptions without grasping", "freed from āsravas without fuel")

    # grasping / non-grasping / non-appropriation
    line = line.replace("without grasping", "without fuel")
    line = line.replace("non-grasping", "non-seizing")
    line = line.replace("non-appropriation", "non-seizing")
    line = line.replace("poorly grasping", "poorly taking up")
    line = line.replace("grasping at", "seizing upon")
    line = re.sub(r"\bgrasping\b", "seizing", line)

    # perception -> apperception (saṃjñā)
    line = re.sub(r"\bthe perception of\b", "the apperception of", line)
    line = re.sub(r"\bperceptions\b", "apperceptions", line)
    line = re.sub(r"\bperception\b", "apperception", line)

    # Dhamma -> Dharma, Saṅgha -> Saṃgha
    line = line.replace("Dhamma Eyes", "Dharma Eyes")
    line = line.replace("Dhamma Eye", "Dharma Eye")
    line = line.replace("Saṅgha", "Saṃgha")

    # mindfulness (1x kṛtaveditā)
    line = line.replace("gratitude and mindfulness of what has been done", "gratitude and remembrance of what has been done")

    # saṃkleśa (2x doctrinal affliction -> defilement; leave physical illness 'affliction')
    line = line.replace("afflicted with non-affliction", "defiled with non-defilement")
    line = line.replace("as non-affliction, as non-purification", "as non-defilement, as non-purification")

    # 7. Broken preposition/article phrases verified against Sanskrit
    line = line.replace("knows the of the loka", "knows the suchness of the loka")
    line = line.replace("of the of suchness of the Tathāgata", "of the suchness of the Tathāgata")
    line = line.replace("through that by suchness", "through that suchness")
    line = line.replace("In that of suchness which is the of, āyuṣmān Śāriputra", "In that suchness which is the suchness of suchness, āyuṣmān Śāriputra")
    line = line.replace("expounded in terms of in suchness", "expounded in terms of suchness")
    line = line.replace("whatever is the of all dharmas", "whatever is the suchness of all dharmas")
    line = line.replace("Well done, well done, to kulaputra!", "Well done, well done, kulaputra!")

    # 8. Lexical & typo fixes
    line = line.replace("made of rūpa", "made of silver")
    line = re.sub(r"\bbodhisattvā\b", "bodhisattva", line)
    line = re.sub(r"\bmahāsattvā\b", "mahāsattva", line)
    line = line.replace("is not not the tathatā", "is not the tathatā")
    line = line.replace("Māra Māra:", "Māra:")
    line = line.replace("having `abhisaṃbuddha` (fully awakened) to", "having fully awakened to")
    line = line.replace("having abhisaṃbuddha to", "having fully awakened to")
    line = line.replace("become abhisaṃbuddha to", "fully awakened to")
    line = line.replace("`abhisaṃbuddha` (fully awakened) to", "fully awakened to")
    line = line.replace("with Ṣaḍvikāramahādaśamahānimitta", "in six ways with eighteen great signs")
    line = line.replace("put forth Akālapuṣpas", "put forth out-of-season flowers")
    line = line.replace("the merchant's daughter Alaṃkārabhūṣita", "the merchant's daughter adorned with all ornaments")
    line = line.replace("how mahānubhāva,", "of what great majesty,")
    line = line.replace("I am a nātha of all sattvas", "I am a protector of all sattvas")
    line = line.replace("providing a nātha for the unprotected", "providing a protector for the unprotected")
    line = line.replace("Sarvakuśalamūlābhisaṃskāraprayogas", "exertions in constructing all roots of wholesome merit")
    line = line.replace("Parīttabuddhikas", "those of meagre intelligence")
    line = line.replace("Janapadakṛtyas", "provincial tasks")

    # 9. Indefinite article mismatches after glossary substitution
    def fix_an(m: re.Match) -> str:
        art = m.group(1)
        word = m.group(2)
        bare = word.strip("`").lower()
        if bare.startswith(("hon", "hour", "heir", "herb")):
            return m.group(0)
        new_art = "A" if art == "An" else "a"
        return f"{new_art} {word}"

    line = re.sub(
        r"\b(An|an)\s+(`?(?:bh|c|d|g|j|k|l|m|n|p|r|s|ś|ṣ|t|v)[a-zāīūṛṃḥṅñṭḍṇśṣ]+`?)",
        fix_an,
        line,
    )
    line = re.sub(
        r"\b(A|a)\s+(`?(?:āsrava|ātman|ākāśa|āyatana|avidyā|arhat|anitya|abhisaṃskāra|upādāna|upāya|indriya|ātmadṛṣṭi|ārya)[a-zāīūṛṃḥṅñṭḍṇśṣ]*`?)",
        lambda m: ("An " if m.group(1) == "A" else "an ") + m.group(2),
        line,
    )

    # 10. Capitalise sentence-initial lowercase words after . / ? / !
    # Matches `. for,`, `? for,`, `. rūpa`, `. suchness`, `. bodhisattvas`, etc.
    def cap_after_punct(m: re.Match) -> str:
        punct_sp = m.group(1)
        word = m.group(2)
        if word.startswith("`"):
            return m.group(0)
        # Keep genuine abbreviations like e.g. or i.e. untouched (none match here anyway)
        return punct_sp + word[0].upper() + word[1:]

    line = re.sub(
        r'([.?!]\s+"?)(for|suchness|bodhisattvas?|rūpa|vedanā|saṃjñā|saṃskāras?|vijñāna|citta|tathatā|prajñāpāramitā|dharmas?|sattvas?|hetu|pratyaya|duḥkha|sukha|śīla|samādhi|dhyāna|prajñā|śūnyatā|nirvāṇa|saṃsāra|ākāśa|karman|skandhas?|dhātu|kāla|loka|lokadhātu|mārga|nimitta|jñāna|bodhi|utpāda|nirodha|āsrava|kleśa|upādāna|ātman|dṛṣṭi|puṇya|satya|phala|śraddhā|vīrya|maitrī|karuṇā|pratyekabuddhas?)\b',
        cap_after_punct,
        line,
    )
    # Also handle start of paragraph/line lowercase (`"for, Ānanda,` or `for, `)
    line = re.sub(
        r'^("?)(for|suchness|bodhisattvas?|rūpa|vedanā|saṃjñā|saṃskāras?|vijñāna|citta|tathatā)\b',
        lambda m: m.group(1) + m.group(2)[0].upper() + m.group(2)[1:],
        line,
    )

    return line


def deduplicate_first_use(lines: list[str], is_interlinear: bool = False) -> tuple[list[str], int]:
    """Keep `term` (gloss) only on the single first occurrence across the entire document."""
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
        # Preserve plural/singular naturally: if gloss ends in 's' and term is a bare stem in plural slot,
        # wait: kavi's first-use wrapper uses `stem` (gloss) even for plurals (e.g. `sattva` (beings), `saṃskāra` (mental constructions)).
        # If the gloss is plural (ends with 's' and not 'ss'/'us'/'is'/'consciousness'/'emptiness'/'suchness'/'happiness'/'mindfulness'/'awakeness'),
        # pluralise the bare term with 's' when stripping the gloss!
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
            # Only deduplicate L4 lines (not L1, L2, L3)
            if re.match(r"^\d+\.\d+\s+", ln) or " | " in ln or "⏏️" in ln or "🚹" in ln or "🚺" in ln or "🚻" in ln or "🟢" in ln or "🔵" in ln or "*️⃣" in ln:
                out.append(ln)
                continue
        new_ln = rx.sub(sub_fn, ln)
        # Re-check sentence-initial capitalisation after unwrapping backticked term
        new_ln = re.sub(
            r'([.?!]\s+"?|^"?)(rūpa|vedanā|saṃjñā|saṃskāras?|vijñāna|citta|tathatā|prajñāpāramitā|dharmas?|sattvas?|hetu|pratyaya|duḥkha|sukha|śīla|samādhi|dhyāna|prajñā|śūnyatā|nirvāṇa|saṃsāra|ākāśa|karman|skandhas?|dhātu|kāla|loka|lokadhātu|mārga|nimitta|jñāna|bodhi|utpāda|nirodha|āsrava|kleśa|upādāna|ātman|dṛṣṭi|puṇya|satya|phala|śraddhā|vīrya|maitrī|karuṇā|pratyekabuddhas?)\b',
            lambda m: m.group(1) + m.group(2)[0].upper() + m.group(2)[1:],
            new_ln,
        )
        out.append(new_ln)
    return out, removed


def clean_l3_line(line: str) -> str:
    line = line.replace("deva—putra the son of a god, Hariv. (also ˚traka, Kathās.)", "sons of devas")
    line = re.sub(r"\bsolitary Buddhas\b", "pratyekabuddhas", line)
    line = re.sub(r"\bsolitary Buddha\b", "pratyekabuddha", line)
    line = re.sub(r"\bsolitary Jinas\b", "pratyekajinas", line)
    line = re.sub(r"\bsolitary Jina\b", "pratyekajina", line)
    line = re.sub(r"\bwith exhausted outflows\b", "with exhausted defilements", line)
    line = re.sub(r"\bexhausted outflows\b", "exhausted defilements", line)
    line = re.sub(r"\boutflows\b", "defilements", line)
    line = re.sub(r"\boutflow\b", "defilement", line)
    line = re.sub(r"\bclinging\b", "fuel", line)
    line = re.sub(r"\bClinging\b", "Fuel", line)
    line = re.sub(r"\bassembly of monks\b", "assembly of bhikṣus", line)
    line = re.sub(r"\bmonks\b", "bhikṣus", line)
    line = line.replace("in Ṣaḍvikāramahādaśamahānimitta", "in six ways with eighteen great signs")
    line = line.replace("| Akālapuṣpa |", "| out-of-season flowers |")
    line = line.replace("Akālapuṣpa |", "out-of-season flowers |")
    line = line.replace("| Alaṃkārabhūṣita |", "| adorned with ornaments |")
    return line


def zip_grouped_interlinear(text: str) -> tuple[str, int]:
    """Attach trailing grouped L4 lines onto their preceding 3-line sentence blocks."""
    blocks = re.split(r"\n\s*\n", text.strip())
    out_blocks: list[str] = []
    pending_3: list[list[str]] = []
    zipped_count = 0

    for b in blocks:
        lines = [ln.rstrip() for ln in b.splitlines() if ln.strip()]
        if not lines:
            continue
        is_sent = bool(re.match(r"^\d+\.\d+\s+", lines[0]))
        if is_sent and len(lines) == 3:
            pending_3.append(lines)
        elif pending_3 and not is_sent and not lines[0].startswith("#") and not lines[0].startswith("---"):
            if len(lines) != len(pending_3):
                raise RuntimeError(
                    f"Grouped paragraph line count mismatch: {len(pending_3)} 3-line blocks vs {len(lines)} English lines"
                )
            for bl3, l4 in zip(pending_3, lines):
                out_blocks.append(f"{bl3[0]}  \n{bl3[1]}  \n{bl3[2]}  \n{l4}")
            zipped_count += 1
            pending_3 = []
        else:
            if pending_3:
                raise RuntimeError(f"Unmatched pending 3-line blocks before: {lines[0][:60]!r}")
            out_blocks.append("\n".join(lines))

    if pending_3:
        raise RuntimeError(f"Trailing unmatched 3-line blocks: {len(pending_3)}")
    return "\n\n".join(out_blocks) + "\n", zipped_count


def main() -> None:
    if not RAW_DIR.exists():
        RAW_DIR.mkdir(parents=True, exist_ok=True)
        shutil.copy2(MERGED_DIR / "english.md", RAW_DIR / "english.md")
        shutil.copy2(MERGED_DIR / "interlinear.md", RAW_DIR / "interlinear.md")
        print("Backed up raw merged files to merged-raw/")

    # --- Clean English ---
    eng_raw = (RAW_DIR / "english.md").read_text(encoding="utf-8")
    eng_raw = replace_frontmatter(eng_raw)
    eng_lines = eng_raw.splitlines()
    fm_end = 0
    if eng_lines[0] == "---":
        for i in range(1, len(eng_lines)):
            if eng_lines[i] == "---":
                fm_end = i + 1
                break

    cleaned_eng: list[str] = []
    for idx, ln in enumerate(eng_lines):
        if idx < fm_end or ln.startswith("#") or not ln.strip():
            cleaned_eng.append(ln)
        else:
            cleaned_eng.append(clean_prose_line(ln))

    cleaned_eng, eng_dedup = deduplicate_first_use(cleaned_eng, is_interlinear=False)
    eng_final = "\n".join(cleaned_eng).rstrip() + "\n"
    (MERGED_DIR / "english.md").write_text(eng_final, encoding="utf-8")

    # --- Clean Interlinear ---
    inter_raw = (RAW_DIR / "interlinear.md").read_text(encoding="utf-8")
    inter_raw = replace_frontmatter(inter_raw)
    inter_zipped, zipped_count = zip_grouped_interlinear(inter_raw)

    # Fix 1183.3 L2/L3 split on abhyavakireyam
    inter_zipped = inter_zipped.replace(
        "🟢⨀🤘⏹(abhyavakirati) *️⃣🤟🚺⨀①(idam)\n",
        "🟢⨀👆⏯(abhyavakirati)\n",
    )
    inter_zipped = inter_zipped.replace(
        "might shower | (1st sg. opt.)\n",
        "might shower\n",
    )

    inter_blocks = re.split(r"\n\s*\n", inter_zipped.strip())
    out_inter_blocks: list[str] = []
    for b in inter_blocks:
        bl = b.splitlines()
        if not bl:
            continue
        if re.match(r"^\d+\.\d+\s+", bl[0]):
            if len(bl) != 4:
                raise RuntimeError(f"Expected 4-line block after zipping, got {len(bl)}: {bl[0][:60]}")
            l1 = bl[0].rstrip() + "  "
            l2 = bl[1].rstrip() + "  "
            l3 = clean_l3_line(bl[2].rstrip()) + "  "
            l4 = clean_prose_line(bl[3].rstrip())
            out_inter_blocks.append("\n".join([l1, l2, l3, l4]))
        else:
            out_inter_blocks.append("\n".join(bl))

    inter_lines = "\n\n".join(out_inter_blocks).splitlines()
    inter_lines, inter_dedup = deduplicate_first_use(inter_lines, is_interlinear=True)
    inter_final = "\n".join(inter_lines).rstrip() + "\n"
    (MERGED_DIR / "interlinear.md").write_text(inter_final, encoding="utf-8")

    # --- Verification ---
    print(f"Cleaned merged/english.md (deduplicated {eng_dedup} repeat first-use glosses)")
    print(f"Cleaned merged/interlinear.md (zipped {zipped_count} grouped paras, deduplicated {inter_dedup} repeat first-use glosses)")

    # Verify invariants on cleaned outputs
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

    eng_body = "\n".join(eng_final.splitlines()[fm_end:])
    eng_paras = [p for p in re.split(r"\n\s*\n", eng_body.strip()) if p.strip() and not p.strip().startswith("#")]

    non_4, l2_l3_bad, inter_sents = 0, 0, 0
    inter_paras = set()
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

    checks = {
        "english_paragraphs": len(eng_paras),
        "interlinear_paragraphs": len(inter_paras),
        "interlinear_sentences": inter_sents,
        "interlinear_non_4line": non_4,
        "interlinear_l2_l3_mismatch": l2_l3_bad,
        "eng_deva_putra_leak": eng_final.count("deva—putra"),
        "inter_deva_putra_leak": inter_final.count("deva—putra"),
        "eng_outflows": len(re.findall(r"\boutflows?\b", eng_body, re.I)),
        "eng_corruptions_doctrinal": len(re.findall(r"\bcorruptions\b", eng_body, re.I)),
        "eng_grasping": len(re.findall(r"\bgrasping\b", eng_body, re.I)),
        "eng_perception": len(re.findall(r"\bperceptions?\b", eng_body, re.I)),
        "eng_solitary_buddha": len(re.findall(r"\bsolitary\s+(?:Buddha|Jina)s?\b", eng_body, re.I)),
        "eng_dhamma": len(re.findall(r"\bDhamma\b", eng_body)),
        "eng_sangha_pali": len(re.findall(r"\bSaṅgha\b", eng_body)),
        "eng_mindfulness": len(re.findall(r"\bmindfulness\b", eng_body, re.I)),
        "eng_curly_quotes": len(re.findall(r"[“”‘’]", eng_body)),
        "eng_bodhisattva_typo": len(re.findall(r"\bbodhisattvā\b|\bmahāsattvā\b", eng_body)),
        "eng_an_cons": len([m for m in re.finditer(r"\b(An|an)\s+(`?(?:bh|c|d|g|j|k|l|m|n|p|r|s|ś|ṣ|t|v)[a-zāīūṛṃḥṅñṭḍṇśṣ]+`?)", eng_body) if not m.group(2).strip("`").lower().startswith(("hon", "hour", "heir", "herb"))]),
        "eng_a_atman": len(re.findall(r"\ba\s+`?ātman\b", eng_body, re.I)),
        "eng_broken_the_of": len(re.findall(r"\b(?:the\s+of|of\s+the\s+of|in\s+terms\s+of\s+in|through\s+that\s+by|to\s+kulaputra)\b", eng_body, re.I)),
        "eng_lower_for": len(re.findall(r"[.?]\s+for,\s", eng_body)),
        "eng_duplicate_first_use": sum(1 for _, c in Counter(m.group(1).lower() for m in re.finditer(r"`([^`]+)`\s*\([^)]+\)", eng_body)).items() if c > 1),
        "inter_l3_avoid": len(re.findall(r"\b(?:outflows?|clinging|monks)\b", "\n".join(ln for ln in inter_final.splitlines() if " | " in ln), re.I)),
        "inter_l3_1st_sg_opt": inter_final.count("(1st sg. opt.)"),
        "eng_son_daughter_good_family_kept": len(re.findall(r"\b(?:sons?|daughters?)\s+of\s+good\s+family\b", eng_body, re.I)),
    }
    print("=== POST-CLEAN VERIFICATION ===")
    for k, v in checks.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
