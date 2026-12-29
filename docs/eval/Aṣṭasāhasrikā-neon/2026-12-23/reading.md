# Reading & Audit — *Aṣṭasāhasrikā Prajñāpāramitā* (`agent-neon`)

**Date:** 2026-12-23 – 2026-12-29
**Source edition:** P. L. Vaidya (1960), *Buddhist Sanskrit Texts* 4, via word-separated `bdrc:P7EA81115` (with opening homage `om namo bhagavatyai āryaprajñāpāramitāyai |` and the 32 Sanskrit chapter titles aligned to `gretil:sa_aSTasAhasrikA-prajJApAramitA`; Vaidya page numbers, 4 stray footnote digits, and brackets stripped).
**Scope:** Complete 32 chapters, 37 restartable sections (`ch01a`–`ch32`), 1,202 paragraphs, 82,239 source words → 152,093 words in [merged/english.md](file:///Users/christie/Repositories/Pali/kavi/docs/eval/Aṣṭasāhasrikā-neon/2026-12-23/merged/english.md) and 6,458 interlinear sentences (80,976 analysed tokens) in [merged/interlinear.md](file:///Users/christie/Repositories/Pali/kavi/docs/eval/Aṣṭasāhasrikā-neon/2026-12-23/merged/interlinear.md).

---

## 1. Run Metrics (All 37 Sections Combined)

| Metric | Value |
|---|---|
| Chapters / sections | 32 chapters across 37 sections (`ch01`, `ch03`, `ch05`, `ch06`, `ch30` split in two) |
| Source / English / Interlinear parity | **1,202 / 1,202 / 1,202 paragraphs** (0 mismatches) |
| Interlinear sentences & tokens | 6,458 sentences, 80,976 tokens (386 `?()` unknown = 0.48%) |
| Model calls (final + 3 resumed prior runs) | **648 calls** (626 final + 22 prior across resumed `ch06a`, `ch28`, `ch32`): 37 `stage1`, 187 `stage2`, 104 `stage3.copy`, 261 `stage3`, 59 `stage3.judge` |
| Elapsed time (all calls) | **127,563.9 s** (35h 26m total; 121,695.1 s final + 5,868.8 s prior resumed calls) |
| Tokens (all calls) | **28,679,914** (25,654,509 prompt + 3,025,405 output) |
| Stage 2 coverage | 0 words unanswered; 168 compound glosses re-asked (24 changed); 8,779 model parse overrides vs lexicon candidate 1 |
| Stage 3 surgical loop | 6,495 units (6,293 unchanged, 199 edited, 3 written new, 0 glosses stood in); 499 edits proposed & applied (190 grammar-grounded, 306 meaning-grounded, 0 refused); 59 judge calls (**202 kept**, 225 put back); problems reduced 2,078 → 2,006; **36/37 sections converged** (only `ch05a` reached the pass backstop) |

---

## 2. Overall Translation Quality & Stage 1 vs Stage 3 Assessment

- **Prose flow and register:** Across both the dense *Prajñāpāramitā* dialectic (Ch. 1 *sarvākārajñatācaryā*, Ch. 16 *tathatāparivarta*, Ch. 18 *śūnyatāparivarta*) and the extended narrative chapters (Ch. 30–31 *Sadāprarudita* & *Dharmodgata*, Ch. 32 *parīndanā*), the English reads naturally and stays faithful to the Sanskrit syntax and repetitive cadences.
- **Stage 3 surgical accuracy:** Spot checks of `stage3.edits.json` confirm genuine grammatical and semantic repairs grounded in Stage 2, with zero degradation from ungrounded rewrites:
  - `ch01a` `5.3`: `yo` (nom. sg. agreeing with `dharmo deśitaḥ`) — removed an erroneous `"in"` before `"whatever Dharma"`.
  - `ch10` `2.1`: `apy` — repositioned `"even"` onto `śrotrāvabhāsam` (`"within whose range of hearing this perfection of wisdom will even come"`).
  - `ch30a` `7.2`: `antikāc` (abl. sg.) — corrected `"in whose presence"` → `"from whose presence"`.
  - `ch30a` `20.3`: `dharmāṇāṃ` (gen. pl.) — corrected singular `"the Dharma"` → plural `"the dharmas"`.
- **Clean baselines verified across the entire text:**
  - **0** US spellings across 80+ checked patterns (consistent Australian English throughout).
  - **0** occurrences of `enlightenment`, `noble truth`, `clinging`, `fetter`, `element` / `great element`, `aggregate`, `volitional formation`, `dependent origination`, `worldling`, `Blessed One`, `Venerable`, `monk`, `nun`, `mendicant`, `Thus have I heard`, `loving-kindness`, `holy life`, `faith`, `concentration`, `trance`, `morality`, `soul`, or vocative `O`.
  - **0** `bhaga+yuṣmad` misparses in Line 2.
  - **0** real Line 2 / Line 3 token count mismatches across all 6,458 sentences (16 apparent space-split discrepancies are all single L2 tokens containing a space inside lemma parentheses such as `(sa+saṅga+na+saṅga; asaṅga)`).

---

## 3. Minor Items to Clean Up Before Delivery to `meobtis-en`

### A. Dictionary Leaks (High Priority — Mechanical)
1. **Monier-Williams `devaputra` leak:** Raw MW string `deva—putra the son of a god, Hariv. (also ˚traka, Kathās.)` leaked into **14 places in `merged/english.md`** (e.g. Ch. 2, Ch. 16) and **43 places in `merged/interlinear.md` Line 3**. Replace with `devaputras` (English vocative) / `sons of devas` (L3). No other MW/BHSD leaks exist anywhere in the text.
2. **One grammar tag in L3:** `1183.3` has `(1st sg. opt.)` in L3 (`might shower | (1st sg. opt.)`); replace with plain gloss.

### B. Terminology & Words-to-Avoid Cleanup (`docs/words-to-avoid.md`)
3. **`outflows` (6× in English; 12× in L3):** 4× render `kṣīṇāsrava` (`whose outflows were exhausted` → `whose āsravas were exhausted`, with first-use `` `āsrava` (defilements) ``); 2× render `niṣyanda` (lines 347, 788 → `natural outcome`, matching Ch. 1 line 25).
4. **`corruptions` (6× in English) & `grasping` (24× in English; 22× `clinging` in L3):** Mostly the stock liberation formula `anupādāyāsravebhyaś cittāni vimuktāni` (`freed from corruptions without grasping` → `freed from āsravas without upādāna` / `without fuel`), plus `non-grasping` (`aparigraha` → `non-seizing` / `non-holding`) and 3× `non-appropriation`.
5. **`perception` (26× in English):** Almost all are `upalambhasaṃjñā` (`perception of apprehension` → `saṃjñā of apprehension` / `apperception of apprehension`).
6. **`Dhamma` (4×) & `Saṅgha` (3×):** Pāḷi forms in Sanskrit text — `dharmacakṣus (Dhamma Eye)` → `dharmacakṣus (Dharma Eye)` (also worth checking `src/kavi/glossaries/sanskrit.txt`), and Ch. 7 `Saṅgha` → `Saṃgha`.
7. **`mindfulness` (1×, line 2302):** `kṛtaveditā` (`gratitude and mindfulness of what has been done` → `gratitude and remembrance of what has been done`).
8. **L3 `monks` (3×):** In Ch. 32 (`2.1`, `2.2` etc.) `bhikṣusaṃghaparivṛta` glossed as `assembly of monks` → `assembly of bhikṣus`.
9. **Homage `bhagavatyai` (`1.1`):** Currently `the exalted ārya prajñāpāramitā` (Stage 3 proposed `Bhagavatī` and the judge reverted it) → `Bhagavatī, the ārya prajñāpāramitā`.
10. **Optional consistency harmonisations (confirm preference):**
    - `son(s) / daughter(s) of good family` (243× / 238× in non-vocative prose; vocatives already use `kulaputra` / `kuladuhitṛ`) — keep in descriptive prose or standardise to `kulaputra` / `kuladuhitṛ`?
    - `solitary Buddha(s)` (44×) & `solitary Jina(s)` (1×) — standardise to `pratyekabuddha(s)` / `pratyekajina(s)`?
    - Note: `suffering` (1×, ordinary English illness), `becoming` (2×, ordinary English gerund), and `affliction` (5/7 physical illness; 2/7 `saṃkleśa` in Ch. 12/16) are mostly non-doctrinal; only the 2 `saṃkleśa` occurrences need changing to `defilement`.

### C. Mechanical / Lint Glitches in English
11. **Cross-section duplicate first-use glosses:** Because 37 sections ran independently, 111 glossary terms carry `` `term` (gloss) `` more than once (1,190 total occurrences). Deduplicate cleanly so each term is glossed on its single first occurrence in the whole book.
12. **Sentence-initial lowercase after `.` / `?` (~260×):** Primarily `. for, ` (170×) and lowercase Sanskrit glossary terms starting a sentence (`. rūpa `, `. vijñāna `, `. suchness `, `. bodhisattvas `). Capitalise cleanly.
13. **Indefinite article mismatches after glossary substitution:** 70× `an + consonant` (mainly `an karman`, plus `an kāraka`, `an śūnya`) → `a ...`; 1× `a ātman` (line 2238) → `an ātman`.
14. **8 broken preposition/article phrases** (from lint/substitution around `tathatā` in Ch. 12, 16, 31): `the of the loka` (L1244), `of the of suchness` & `through that by suchness` (L1424), `which is the of` (L1476), `in terms of in suchness` (L1478, L1480), `whatever is the of all dharmas` (L2398), `Well done, well done, to kulaputra!` (L2432) — repair each against the Sanskrit source.
15. **Small lexical/typo fixes:**
    - `made of rūpa` (Ch. 30b, line 2366, translating `rūpyamayā` = silver!) → `made of silver`.
    - `bodhisattvā` / `mahāsattvā` singular typo (16×) → `bodhisattva` / `mahāsattva`.
    - 2 real doubled words: `is not not the tathatā` (L1428), `Māra Māra` (L2312).
    - 3× `having abhisaṃbuddha` (L1244, L1432) → `having fully awakened`.
    - ~6 rare untranslated Sanskrit compounds in prose (`Ṣaḍvikāramahādaśamahānimitta`, `Akālapuṣpas`, `Alaṃkārabhūṣita`, `mahānubhāva`, `nātha`, `Sarvakuśalamūlābhisaṃskāraprayogas`).
    - Normalise curly quotes (`“”‘’`, 134× in Ch. 28 & Ch. 31) to straight quotes (`""''`) to match the rest of the book.

### D. Interlinear Formatting
16. **6 grouped paragraphs** (`ch07` ¶373 & ¶381, `ch09` ¶437, `ch11` ¶525, `ch12` ¶595, `ch19` ¶803): Each has `N` three-line sentence blocks followed by `N` English lines in a separate block (exact 1:1 count: 2, 2, 6, 3, 3, 3). Re-attach each English line onto its matching sentence block so all 6,458 blocks are uniform 4-line interlinear stanzas.

---

## 4. Chapter 28 Karashima Supplement & Post-Cleanup Verification

- **Karashima (2013) Ch. 28 passage already included in `bdrc:P7EA81115`:** Diffing [astasahasrika-missing-portion.md](file:///Users/christie/Repositories/Sanskrit/iriab/texts/romanized/astasahasrika-missing-portion.md) against `sections/ch28.md` (lines 41–49) confirmed that `bdrc:P7EA81115` already splices in the complete 260-word Karashima restoration word-for-word (with Karashima's own `(read: ...)` emendations applied), so it was already translated in full inside Chapter 28! The four minor splice artifacts from `bdrc:P7EA81115` (`śrāvakayāni` duplicated lemma prefix, 2× `mahāsatva`, `pratyeka-Buddha`, stray `“` and missing `—`) have been cleaned up, and the YAML frontmatter now notes the Karashima (2013) restoration explicitly.
- **Cleanup completed (`clean_merged.py`, raw backup preserved in `merged-raw/`):** Applied Christine's rulings (kept 481× `son(s)/daughter(s) of good family`; standardised all 44× `solitary Buddha(s)` + `pratyeka-Buddha` → `pratyekabuddha(s)` and `solitary Jinas` → `pratyekajinas`) and every item in Section 3 above. Post-clean verification across both [merged/english.md](file:///Users/christie/Repositories/Pali/kavi/docs/eval/Aṣṭasāhasrikā-neon/2026-12-23/merged/english.md) and [merged/interlinear.md](file:///Users/christie/Repositories/Pali/kavi/docs/eval/Aṣṭasāhasrikā-neon/2026-12-23/merged/interlinear.md):
  - **1,202 / 1,202 paragraphs**, **6,458 / 6,458 uniform 4-line interlinear blocks** (all 6 grouped paragraphs zipped), **0** L2/L3 token mismatches.
  - **0** dictionary leaks (`deva—putra`, `(1st sg. opt.)`), **0** `outflows` / doctrinal `corruptions` / `grasping` / `perception` / `Dhamma` / `Saṅgha` / `mindfulness` / L3 `clinging`/`monks`, **0** US spellings, **0** curly quotes, **0** `bodhisattvā` typos, **0** `a/an` mismatches, **0** broken `the of`/`of in` phrases, **0** lowercase `. for`, **126** unique single-occurrence first-use glossary glosses (1,049 cross-section duplicates unwrapped cleanly).
