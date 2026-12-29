#!/usr/bin/env python3
"""Merge all 37 Aṣṭasāhasrikā sections into 32 chapters and run full audit."""
from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("/Users/christie/Repositories/Pali/kavi")
OUT_ROOT = ROOT / "docs/eval/Aṣṭasāhasrikā-neon/2026-12-23"
MANIFEST = json.loads((OUT_ROOT / "manifest.json").read_text(encoding="utf-8"))
MERGED_DIR = OUT_ROOT / "merged"
MERGED_DIR.mkdir(parents=True, exist_ok=True)

FRONTMATTER = """---
title: "Aṣṭasāhasrikā Prajñāpāramitā"
bdrc_id: P7EA81115
gretil_id: sa_aSTasAhasrikA-prajJApAramitA
language: sa
script: iast
buddhist: true
source_edition: "P. L. Vaidya (1960), Buddhist Sanskrit Texts 4 (word-separated text via bdrc:P7EA81115; opening homage and 32 Sanskrit chapter titles aligned with gretil:sa_aSTasAhasrikA-prajJApAramitA)"
source_repository: "https://github.com/Openpecha-Data/P7EA81115"
source_url: "https://github.com/Openpecha-Data/P7EA81115"
---
"""


def clean_chapter_title(raw_title: str) -> str:
    # "Chapter 1 (Part 1): sarvākārajñatācaryā prathamaḥ parivartaḥ"
    # -> "Chapter 1: sarvākārajñatācaryā prathamaḥ parivartaḥ"
    return re.sub(r"\s*\(Part \d+\)", "", raw_title).strip()


def split_english_body(text: str) -> list[str]:
    lines = text.splitlines()
    # Strip leading H1
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and lines[i].startswith("# "):
        i += 1
    body = "\n".join(lines[i:]).strip()
    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
    return paras


def split_interlinear_blocks(text: str) -> list[list[str]]:
    lines = text.splitlines()
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and lines[i].startswith("# "):
        i += 1
    body = "\n".join(lines[i:]).strip()
    raw_blocks = [b for b in re.split(r"\n\s*\n", body) if b.strip()]
    blocks = []
    for b in raw_blocks:
        blines = [ln.rstrip() for ln in b.splitlines() if ln.strip()]
        blocks.append(blines)
    return blocks


def main() -> None:
    eng_out: list[str] = [FRONTMATTER.strip(), "", "# Aṣṭasāhasrikā Prajñāpāramitā", ""]
    inter_out: list[str] = [FRONTMATTER.strip(), "", "# Aṣṭasāhasrikā Prajñāpāramitā", ""]

    seen_chapters: set[int] = set()
    global_para = 0
    total_eng_paras = 0
    total_inter_sentences = 0
    per_sec_parity: list[dict] = []

    for sec in MANIFEST["sections"]:
        sec_id = sec["id"]
        ch = sec["chapter"]
        ch_title = clean_chapter_title(sec["title"])
        run_dir = ROOT / sec["run_dir"] / "run"

        eng_text = (run_dir / "english.md").read_text(encoding="utf-8")
        inter_text = (run_dir / "interlinear.md").read_text(encoding="utf-8")

        eng_paras = split_english_body(eng_text)
        inter_blocks = split_interlinear_blocks(inter_text)

        if ch not in seen_chapters:
            seen_chapters.add(ch)
            eng_out.append(f"## {ch_title}")
            eng_out.append("")
            inter_out.append(f"## {ch_title}")
            inter_out.append("")

        for p in eng_paras:
            eng_out.append(p)
            eng_out.append("")
        total_eng_paras += len(eng_paras)

        # Renumber interlinear blocks by local paragraph index
        local_para_map: dict[int, int] = {}
        grouped_paras: list[dict] = []
        for idx_b, blines in enumerate(inter_blocks):
            m = re.match(r"^(\d+)\.(\d+)\s+(.*)$", blines[0])
            if m:
                lp = int(m.group(1))
                ls = int(m.group(2))
                rest = m.group(3)
                if lp not in local_para_map:
                    global_para += 1
                    local_para_map[lp] = global_para
                gp = local_para_map[lp]
                if len(blines) == 4:
                    new_l1 = f"{gp}.{ls} {rest}  "
                    new_l2 = blines[1] + "  "
                    new_l3 = blines[2] + "  "
                    new_l4 = blines[3]
                    inter_out.extend([new_l1, new_l2, new_l3, new_l4, ""])
                elif len(blines) == 3:
                    new_l1 = f"{gp}.{ls} {rest}  "
                    new_l2 = blines[1] + "  "
                    new_l3 = blines[2]
                    inter_out.extend([new_l1, new_l2, new_l3, ""])
                else:
                    raise RuntimeError(f"{sec_id}: unexpected {len(blines)}-line block: {blines[0]!r}")
                total_inter_sentences += 1
            else:
                # Grouped paragraph L4 lines (trailing English lines after 3-line L1/L2/L3 blocks)
                grouped_paras.append({"sec": sec_id, "global_para": global_para, "lines": len(blines)})
                for ln in blines:
                    inter_out.append(ln)
                inter_out.append("")

        per_sec_parity.append({
            "id": sec_id,
            "expected_paras": sec["paragraphs"],
            "eng_paras": len(eng_paras),
            "inter_paras": len(local_para_map),
            "inter_sentences": sum(1 for b in inter_blocks if re.match(r"^\d+\.\d+\s+", b[0])),
            "grouped_paras": grouped_paras,
        })

    eng_merged_text = "\n".join(eng_out).rstrip() + "\n"
    inter_merged_text = "\n".join(inter_out).rstrip() + "\n"

    (MERGED_DIR / "english.md").write_text(eng_merged_text, encoding="utf-8")
    (MERGED_DIR / "interlinear.md").write_text(inter_merged_text, encoding="utf-8")

    # ============================================================
    # AUDIT 1: Run statistics across all 37 sections (including prev runs)
    # ============================================================
    total_calls_final = 0
    total_calls_prev = 0
    total_secs_final = 0.0
    total_secs_prev = 0.0
    total_in_toks = 0
    total_out_toks = 0
    stage_call_counts: Counter[str] = Counter()
    s3_kept_total = 0
    s3_putback_total = 0
    s3_refused_total = 0
    s3_judge_yes = 0
    s3_judge_no = 0
    warnings_total = 0
    s2_totals: Counter[str] = Counter()
    s3_totals: Counter[str] = Counter()
    sec_stats: list[dict] = []

    for sec in MANIFEST["sections"]:
        sec_id = sec["id"]
        rroot = ROOT / sec["run_dir"]
        run_json_p = rroot / "run/run.json"
        rj = json.loads(run_json_p.read_text(encoding="utf-8"))
        calls_final = [
            json.loads(line)
            for line in (rroot / "run/calls.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        prev_calls = []
        for prev_dir in sorted(rroot.glob("run-prev-*")):
            pc = prev_dir / "calls.jsonl"
            if pc.exists():
                prev_calls.extend(
                    json.loads(line)
                    for line in pc.read_text(encoding="utf-8").splitlines()
                    if line.strip()
                )

        done_p = rroot / "exchange/DONE"
        done_secs = json.loads(done_p.read_text(encoding="utf-8")).get("seconds", 0.0)
        prev_secs = sum(c.get("seconds", 0.0) for c in prev_calls)

        total_calls_final += len(calls_final)
        total_calls_prev += len(prev_calls)
        total_secs_final += done_secs
        total_secs_prev += prev_secs

        for c in calls_final + prev_calls:
            st = c.get("stage", "unknown")
            stage_call_counts[st] += 1
            total_in_toks += int(c.get("prompt_tokens") or 0)
            total_out_toks += int(c.get("output_tokens") or 0)

        rep_text = (rroot / "run/report.md").read_text(encoding="utf-8")
        # Parse Stage 2 summary line
        m_s2 = re.search(
            r"(\d+)\s+unit\(s\)\s+asked.*?words unanswered:\s*(\d+);\s*compound glosses asked again:\s*(\d+),\s*changed:\s*(\d+).*?named another candidate than the first for\s*(\d+)\s*word\(s\)",
            rep_text,
        )
        if m_s2:
            s2_totals["units"] += int(m_s2.group(1))
            s2_totals["words_unanswered"] += int(m_s2.group(2))
            s2_totals["compound_reasked"] += int(m_s2.group(3))
            s2_totals["compound_changed"] += int(m_s2.group(4))
            s2_totals["parse_overrides"] += int(m_s2.group(5))

        # Parse Stage 3 summary line
        m_s3 = re.search(
            r"(\d+)\s+unit\(s\):\s*(\d+)\s+are the free translation's own words unchanged,\s*(\d+)\s+were edited.*?(\d+)\s+written new.*?glosses stood in for\s*(\d+).*?Edit passes\s*(\d+).*?(\d+)\s+edit\(s\)\s+proposed,\s*(\d+)\s+applied\s*\((\d+)\s+grounded on the grammar.*?(\d+)\s+on its meaning\),\s*(\d+)\s+refused.*?judge calls\s*(\d+),\s*edited sentences kept\s*(\d+),\s*put back\s*(\d+);\s*problems the checks found:\s*(\d+)\s+at the start,\s*(\d+)\s+at the end;\s*converged:\s*(True|False);\s*backstop reached:\s*(True|False);.*?warnings\s*(\d+)",
            rep_text,
        )
        sec_s3_edited = 0
        sec_s3_kept = 0
        sec_s3_putback = 0
        sec_warns = 0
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
                s3_totals["converged_sections"] += 1
            if m_s3.group(18) == "True":
                s3_totals["backstop_sections"] += 1
            s3_totals["warnings"] += int(m_s3.group(19))
            sec_s3_edited = int(m_s3.group(3))
            sec_s3_kept = int(m_s3.group(13))
            sec_s3_putback = int(m_s3.group(14))
            sec_warns = int(m_s3.group(19))

        sec_stats.append({
            "id": sec_id,
            "words": sec["words"],
            "paras": sec["paragraphs"],
            "calls_final": len(calls_final),
            "calls_prev": len(prev_calls),
            "secs_final": round(done_secs, 1),
            "secs_prev": round(prev_secs, 1),
            "s3_edited": sec_s3_edited,
            "s3_kept": sec_s3_kept,
            "s3_putback": sec_s3_putback,
            "warnings": sec_warns,
        })

    # ============================================================
    # AUDIT 2: English merged text checks
    # ============================================================
    eng_body_lines = eng_merged_text.splitlines()
    # Skip frontmatter
    fm_end = 0
    if eng_body_lines[0] == "---":
        for idx in range(1, len(eng_body_lines)):
            if eng_body_lines[idx] == "---":
                fm_end = idx + 1
                break
    eng_prose = "\n".join(eng_body_lines[fm_end:])

    avoid_patterns = {
        "outflows": r"\boutflows?\b",
        "effluents": r"\beffluents?\b",
        "cankers": r"\bcankers?\b",
        "taints": r"\btaints?\b",
        "influxes": r"\binflux(?:es)?\b",
        "non-inflow": r"\bnon-inflow\b",
        "clinging": r"\bclinging\b",
        "fetters": r"\bfetters?\b",
        "enlightenment": r"\benlighten(?:ment|ed|ing)?\b",
        "noble_truth": r"\bnoble\s+truths?\b",
        "great_element": r"\b(?:great|primary)\s+elements?\b",
        "element": r"\belements?\b",
        "aggregate": r"\baggregates?\b",
        "volitional_formation": r"\bvolitional\s+formations?\b",
        "mental_formation": r"\bmental\s+formations?\b",
        "dependent_origination": r"\bdependent(?:ly)?\s+(?:origination|originated|arising|arisen|co-arising)\b",
        "worldling": r"\bworldlings?\b",
        "Blessed_One": r"\bBlessed\s+One\b",
        "Venerable": r"\bVenerable\b",
        "monk": r"\bmonks?\b",
        "nun": r"\bnuns?\b",
        "mendicant": r"\bmendicants?\b",
        "Thus_have_I_heard": r"\bThus\s+have\s+I\s+heard\b",
        "Dhamma": r"\bDhamma\b",
        "Nibbana": r"\bNibbāna\b",
        "Sangha": r"\bSaṅgha\b",
        "loving-kindness": r"\bloving-kindness\b",
        "holy_life": r"\bholy\s+life\b",
        "mindfulness": r"\bmindfulness\b",
        "superknowledge": r"\bsuper-?(?:knowledge|normal)\b",
        "son_of_good_family": r"\bsons?\s+of\s+good\s+family\b",
        "daughter_of_good_family": r"\bdaughters?\s+of\s+good\s+family\b",
        "noble_son_daughter": r"\bnoble\s+(?:son|daughter|youth)s?\b",
        "Worthy_One": r"\bWorthy\s+Ones?\b",
        "solitary_Buddha": r"\bsolitary\s+Buddhas?\b",
        "solitary_Jina": r"\bsolitary\s+Jinas?\b",
        "vocative_O": r"\bO\s+(?:Subhūti|Śāriputra|Bhagavān|Ānanda|Kauśika|Śakra|bhikṣus|kulaputra|kulaputras|devaputra|Pūrṇa|Maitreya)\b",
        "faith": r"\bfaith\b",
        "concentration": r"\bconcentration\b",
        "trance": r"\btrances?\b",
        "morality": r"\bmorality\b",
        "affliction": r"\bafflictions?\b",
        "suffering": r"\bsuffering\b",
        "perception": r"\bperceptions?\b",
        "becoming": r"\bbecoming\b",
        "rebirth": r"\brebirths?\b",
        "inherent_existence": r"\binherent\s+existence\b",
        "own-being": r"\bown-?being\b",
        "self-nature": r"\bself-nature\b",
        "soul": r"\bsouls?\b",
    }

    avoid_hits: dict[str, list[tuple[int, str]]] = {}
    for name, pat in avoid_patterns.items():
        rx = re.compile(pat, re.I if name not in {"Blessed_One", "Venerable", "Dhamma", "Nibbana", "Sangha", "Worthy_One", "vocative_O"} else 0)
        hits = []
        for ln_no, line in enumerate(eng_body_lines, 1):
            if ln_no <= fm_end or line.startswith("#"):
                continue
            for m in rx.finditer(line):
                ctx = line[max(0, m.start() - 35):min(len(line), m.end() + 35)]
                hits.append((ln_no, m.group(0), ctx))
        if hits:
            avoid_hits[name] = hits

    us_patterns = {
        "realize": r"\brealiz(?:e|es|ed|ing|ation)\b",
        "recognize": r"\brecogniz(?:e|es|ed|ing|ation)\b",
        "analyze": r"\banalyz(?:e|es|ed|ing)\b",
        "honor": r"\bhonor(?:s|ed|ing|able)?\b",
        "favor": r"\bfavor(?:s|ed|ing|able|ite)?\b",
        "color": r"\bcolor(?:s|ed|ing)?\b",
        "behavior": r"\bbehavior(?:s)?\b",
        "aging": r"\baging\b",
        "traveling": r"\btravel(?:ing|ed|er|ers)\b",
        "defense": r"\bdefens(?:e|es)\b",
        "offense": r"\boffens(?:e|es)\b",
        "center": r"\bcenter(?:s|ed|ing)?\b",
        "splendor": r"\bsplendor(?:s)?\b",
        "odor": r"\bodor(?:s)?\b",
        "savor": r"\bsavor(?:s|ed|ing)?\b",
        "endeavor": r"\bendeavor(?:s|ed|ing)?\b",
        "labor": r"\blabor(?:s|ed|ing)?\b",
        "neighbor": r"\bneighbor(?:s|ing|hood)?\b",
        "marvelous": r"\bmarvelous\b",
        "skillful": r"\bskillful(?:ly|ness)?\b",
        "fulfill": r"\bfulfill(?:s)?\b",
        "worshiped": r"\bworship(?:ed|ing|er|ers)\b",
        "practiced": r"\bpracticed\b",
        "practicing": r"\bpracticing\b",
        "traveled": r"\btraveled\b",
        "canceled": r"\bcanceled\b",
        "labeled": r"\blabeled\b",
        "characterize": r"\bcharacteriz(?:e|es|ed|ing)\b",
        "actualize": r"\bactualiz(?:e|es|ed|ing)\b",
        "conceptualize": r"\bconceptualiz(?:e|es|ed|ing)\b",
        "stabilize": r"\bstabiliz(?:e|es|ed|ing)\b",
        "harmonize": r"\bharmoniz(?:e|es|ed|ing)\b",
        "materialize": r"\bmaterializ(?:e|es|ed|ing)\b",
        "visualize": r"\bvisualiz(?:e|es|ed|ing)\b",
        "emphasize": r"\bemphasiz(?:e|es|ed|ing)\b",
        "utilize": r"\butiliz(?:e|es|ed|ing)\b",
        "organize": r"\borganiz(?:e|es|ed|ing)\b",
        "summarize": r"\bsummariz(?:e|es|ed|ing)\b",
        "memorize": r"\bmemoriz(?:e|es|ed|ing)\b",
        "symbolize": r"\bsymboliz(?:e|es|ed|ing)\b",
        "vitalize": r"\bvitaliz(?:e|es|ed|ing)\b",
        "equalize": r"\bequaliz(?:e|es|ed|ing)\b",
        "categorize": r"\bcategoriz(?:e|es|ed|ing)\b",
        "scrutinize": r"\bscrutiniz(?:e|es|ed|ing)\b",
        "criticize": r"\bcriticiz(?:e|es|ed|ing)\b",
        "apologize": r"\bapologiz(?:e|es|ed|ing)\b",
        "paralyze": r"\bparalyz(?:e|es|ed|ing)\b",
        "crystalize": r"\bcrystall?iz(?:e|es|ed|ing)\b",
        "tranquilize": r"\btranquiliz(?:e|es|ed|ing)\b",
        "tranquility": r"\btranquility\b",
        "vigor": r"\bvigor\b",
        "ardor": r"\bardor\b",
        "fervor": r"\bfervor\b",
        "flavor": r"\bflavor(?:s)?\b",
        "harbor": r"\bharbor(?:s|ed|ing)?\b",
        "rumor": r"\brumor(?:s)?\b",
        "tumor": r"\btumor(?:s)?\b",
        "glamor": r"\bglamor\b",
        "armor": r"\barmor(?:s|ed|ing)?\b",
        "luster": r"\bluster\b",
        "scepter": r"\bscepter(?:s)?\b",
        "specter": r"\bspecter(?:s)?\b",
        "theater": r"\btheater(?:s)?\b",
        "somber": r"\bsomber\b",
        "meager": r"\bmeager\b",
        "caliber": r"\bcaliber\b",
        "fiber": r"\bfiber(?:s)?\b",
        "sabre_saber": r"\bsaber(?:s)?\b",
        "skeptic": r"\bskeptic(?:s|al|ism)?\b",
        "judgment": r"\bjudgment(?:s)?\b",
        "counselor": r"\bcounselor(?:s)?\b",
        "jeweler": r"\bjewel(?:er|ers|ry)\b",
        "benefited_ok": r"\bmarvel(?:ed|ing)\b",
    }
    us_hits: dict[str, list[tuple[int, str]]] = {}
    for name, pat in us_patterns.items():
        rx = re.compile(pat, re.I)
        hits = []
        for ln_no, line in enumerate(eng_body_lines, 1):
            if ln_no <= fm_end or line.startswith("#"):
                continue
            for m in rx.finditer(line):
                hits.append((ln_no, m.group(0)))
        if hits:
            us_hits[name] = hits

    # Lint / mechanical glitches in English
    glitches: dict[str, list[tuple[int, str]]] = defaultdict(list)
    rx_prep_of = re.compile(r"\b(of|to|in|by|with|from|for|at|on|into|unto|upon|through)\s+of\b", re.I)
    rx_doubled = re.compile(r"\b([a-zāīūṛṝḷṃḥṅñṭḍṇśṣ]+)\s+\1\b", re.I)
    rx_placeholder = re.compile(r"%%\d+%%")
    rx_brace = re.compile(r"[{}]")
    rx_lower_after_q = re.compile(r"[.?]\s+(for|because|and|but|or|yet|so|then|thus),\s")
    rx_bodhisattva_typo = re.compile(r"\bbodhisattvā\b")
    rx_first_use = re.compile(r"`([^`]+)`\s*\(([^)]+)\)")

    first_use_counts: Counter[str] = Counter()
    first_use_examples: dict[str, set[str]] = defaultdict(set)

    for ln_no, line in enumerate(eng_body_lines, 1):
        if ln_no <= fm_end or line.startswith("#"):
            continue
        for m in rx_prep_of.finditer(line):
            glitches["prep_of"].append((ln_no, line[max(0, m.start()-20):m.end()+25]))
        for m in rx_doubled.finditer(line):
            w = m.group(1).lower()
            if w not in {"that", "had", "very", "well", "more", "so"}:
                glitches["doubled_word"].append((ln_no, line[max(0, m.start()-20):m.end()+25]))
        if rx_placeholder.search(line):
            glitches["placeholder"].append((ln_no, line[:100]))
        if rx_brace.search(line):
            glitches["brace"].append((ln_no, line[:100]))
        if line.count("`") % 2 != 0:
            glitches["odd_backticks"].append((ln_no, line[:120]))
        for m in rx_lower_after_q.finditer(line):
            glitches["lower_after_punct"].append((ln_no, line[max(0, m.start()-20):m.end()+25]))
        for m in rx_bodhisattva_typo.finditer(line):
            glitches["bodhisattvā_typo"].append((ln_no, line[max(0, m.start()-20):m.end()+25]))
        for m in rx_first_use.finditer(line):
            term = m.group(1)
            gloss = m.group(2)
            first_use_counts[term] += 1
            first_use_examples[term].add(gloss)

    # ============================================================
    # AUDIT 3: Interlinear merged text checks
    # ============================================================
    inter_lines = inter_merged_text.splitlines()
    # Skip frontmatter
    ifm_end = 0
    if inter_lines[0] == "---":
        for idx in range(1, len(inter_lines)):
            if inter_lines[idx] == "---":
                ifm_end = idx + 1
                break
    inter_body = "\n".join(inter_lines[ifm_end:])
    # Parse 4-line blocks
    l2_l3_mismatch = []
    bhaga_yusmad = []
    l3_dict_leaks = []
    l3_avoid = Counter()
    l2_unknown_q = 0
    total_tokens = 0

    rx_l3_leak = re.compile(
        r"\b(?:mfn\.|indecl\.|ifc\.|BHSD|MW\b|Pali\b|cf\.|v\.l\.|patr\.|pl\.|sg\.|du\.|nom\.|acc\.|gen\.|loc\.|dat\.|abl\.|instr\.|voc\.|q\.v\.|s\.v\.|scil\.|f\.n\.|esp\.)"
    )
    rx_l3_avoid = re.compile(
        r"\b(monks?|outflows?|effluents?|cankers?|taints?|clinging|fetters?|enlightenment|noble truth|great element|primary element|aggregates?|worldlings?|Blessed One|Venerable)\b",
        re.I,
    )

    cur_blocks = [b for b in re.split(r"\n\s*\n", inter_body.strip()) if b.strip()]
    for b in cur_blocks:
        bl = [ln.rstrip() for ln in b.splitlines() if ln.strip()]
        if bl[0].startswith("#"):
            continue
        if not re.match(r"^\d+\.\d+\s+", bl[0]):
            continue
        if len(bl) not in (3, 4):
            l2_l3_mismatch.append((bl[0][:40], f"unexpected-lines ({len(bl)})"))
            continue
        ref = bl[0].split(" ", 1)[0]
        l2_toks = bl[1].split()
        l3_toks = [t.strip() for t in bl[2].split("|")]
        total_tokens += len(l2_toks)
        l2_unknown_q += sum(1 for t in l2_toks if t.startswith("?("))
        if len(l2_toks) != len(l3_toks):
            l2_l3_mismatch.append((ref, f"L2={len(l2_toks)} vs L3={len(l3_toks)}"))
        if "bhaga+yuṣmad" in bl[1] or "bhagav+yuṣmad" in bl[1]:
            bhaga_yusmad.append(ref)
        for m in rx_l3_leak.finditer(bl[2]):
            l3_dict_leaks.append((ref, m.group(0), bl[2][max(0, m.start()-25):m.end()+25]))
        for m in rx_l3_avoid.finditer(bl[2]):
            l3_avoid[m.group(1).lower()] += 1

    all_grouped = [g for p in per_sec_parity for g in p["grouped_paras"]]

    # Save full machine-readable audit JSON
    audit = {
        "totals": {
            "chapters": len(seen_chapters),
            "sections": len(MANIFEST["sections"]),
            "expected_paragraphs": MANIFEST["total_paragraphs"],
            "merged_english_paragraphs": total_eng_paras,
            "merged_interlinear_paragraphs": global_para,
            "merged_interlinear_sentences": total_inter_sentences,
            "merged_interlinear_tokens": total_tokens,
            "l2_unknown_tokens": l2_unknown_q,
            "calls_final": total_calls_final,
            "calls_prev_resumed": total_calls_prev,
            "calls_all": total_calls_final + total_calls_prev,
            "seconds_final": round(total_secs_final, 1),
            "seconds_prev_resumed": round(total_secs_prev, 1),
            "seconds_all": round(total_secs_final + total_secs_prev, 1),
            "prompt_tokens_all": total_in_toks,
            "output_tokens_all": total_out_toks,
            "stage_call_counts": dict(stage_call_counts),
            "stage2_summary": dict(s2_totals),
            "stage3_summary": dict(s3_totals),
        },
        "parity_mismatches": [
            p for p in per_sec_parity
            if p["eng_paras"] != p["expected_paras"]
            or p["inter_paras"] != p["expected_paras"]
        ],
        "grouped_interlinear_paragraphs": all_grouped,
        "avoid_hit_counts": {k: len(v) for k, v in avoid_hits.items()},
        "avoid_hits_sample": {k: v[:10] for k, v in avoid_hits.items()},
        "us_hit_counts": {k: len(v) for k, v in us_hits.items()},
        "glitch_counts": {k: len(v) for k, v in glitches.items()},
        "glitch_samples": {k: v[:10] for k, v in glitches.items()},
        "duplicate_first_use_terms": len([k for k, v in first_use_counts.items() if v > 1]),
        "total_first_use_glosses": sum(first_use_counts.values()),
        "top_first_use_duplicates": first_use_counts.most_common(25),
        "interlinear": {
            "l2_l3_mismatches": len(l2_l3_mismatch),
            "l2_l3_mismatch_samples": l2_l3_mismatch[:20],
            "bhaga_yusmad_count": len(bhaga_yusmad),
            "bhaga_yusmad_refs": bhaga_yusmad[:20],
            "l3_dict_leak_count": len(l3_dict_leaks),
            "l3_dict_leak_samples": l3_dict_leaks[:20],
            "l3_avoid_counts": dict(l3_avoid.most_common()),
        },
        "per_section": sec_stats,
    }
    (OUT_ROOT / "audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print("=== MERGE & AUDIT SUMMARY ===")
    print(json.dumps(audit["totals"], ensure_ascii=False, indent=2))
    print("Parity mismatches:", len(audit["parity_mismatches"]), audit["parity_mismatches"])
    print("Avoid hit counts:", json.dumps(audit["avoid_hit_counts"], ensure_ascii=False))
    print("US spelling counts:", json.dumps(audit["us_hit_counts"], ensure_ascii=False))
    print("Glitch counts:", json.dumps(audit["glitch_counts"], ensure_ascii=False))
    print("First-use glosses total:", audit["total_first_use_glosses"], "terms duplicated across sections:", audit["duplicate_first_use_terms"])
    print("Interlinear L2/L3 mismatches:", audit["interlinear"]["l2_l3_mismatches"])
    print("Interlinear bhaga+yuṣmad:", audit["interlinear"]["bhaga_yusmad_count"])
    print("Interlinear L3 dict leaks:", audit["interlinear"]["l3_dict_leak_count"])
    print("Interlinear L3 avoid:", json.dumps(audit["interlinear"]["l3_avoid_counts"], ensure_ascii=False))


if __name__ == "__main__":
    main()
