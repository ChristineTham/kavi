# Reading and Audit: Pravrajyāvastu (Gemini Neon, 2026-12-22)

## Source & Preparation
- **Source:** `/Users/christie/Repositories/Sanskrit/gretil/texts/religious-literature/buddhist/p/Pravrajyāvastu.md` (`gretil_id: sa_pravrajyAvastu`; C. Vogel & K. Wille, *Pravr-v I–IV*, 1984–2002, Gilgit *Vinayavastu* manuscript folios 2–12 and 43–53; 242 paragraphs, 11,087 raw words / 11,040 cleaned words).
- **Pre-run cleanup** (recorded in [manifest.json](manifest.json)):
  1. Stripped 1,182 inline `*` manuscript-restoration italics markers inside words so kavi does not split tokens mid-syllable.
  2. Stripped 78 escaped `\*` virāma markers (`avocatām\*` → `avocatām`, `nidānam\*` → `nidānam`).
  3. Stripped 9 inline editorial critical-apparatus notes in `{...}` (`{emend to taṭṭvākārāṃ}`, `{read *taṭṭukaṃ* ...}`, etc.).
  4. Normalised 1 bracketed double daṇḍa (`[|]|` → `||`) and 1 mid-word capitalisation typo (`kalpEta` → `kalpeta`).
  5. Split cleanly at major folio/narrative boundaries (guided by `bdrc:PF1C00644`'s topical headings) into 3 restartable parts:
     - `p01`: Part 1 — Bimbisāra, Śāriputra, and Mahāmaudgalyāyana (Folios 2–12; paras 1–52; 4,193 words)
     - `p02`: Part 2 — Saṃgharakṣitāvadāna (Folios 43–49; paras 53–157; 3,645 words)
     - `p03`: Part 3 — Nāgakumārāvadāna, Ordination Rules, Mātṛghātaka, and Bodily Imperfections (Folios 49–53; paras 158–242; 3,202 words)

## Run Summary & Timings

All three parts ran sequentially through `kavi_agent.py` with fresh Gemini Neon subagents (`kavi-model`), zero errors, zero thinking overruns, and zero Stage 2 unanswered words or halvings.

| Part | Paras | Units | Calls (S1/S2/S3) | Stage 1 (s) | Stage 2 (s) | Stage 3 (s) | Wall Total (s) | Prompt / Output Tokens | S3 Edits Kept / Put Back |
|---|---:|---:|---|---:|---:|---:|---:|---|---|
| `p01` | 1–52 | 274 | 33 (1 / 9 / 23) | 461.8 | 3,175.3 | 3,780.7 | 7,449.1 | 1,532,692 / 144,313 | 29 / 19 (2 written new; converged) |
| `p02` | 53–157 | 303 | 32 (1 / 8 / 23) | 392.9 | 2,843.8 | 2,957.4 | 6,215.3 | 1,422,489 / 134,376 | 16 / 14 (converged) |
| `p03` | 158–242 | 297 | 27 (1 / 7 / 19) | 388.1 | 2,703.2 | 2,938.6 | 6,051.4 | 1,303,616 / 119,121 | 28 / 13 (4-pass backstop) |
| **Total** | **1–242** | **874** | **92 (3 / 24 / 65)** | **1,242.9** | **8,722.4** | **9,676.7** | **19,715.8 (~5h 29m)** | **4,258,797 / 397,810** | **73 / 46** |

*(89 distinct subagent calls logged by the workflow plus 3 internal retries/re-asks recorded in `calls.jsonl`.)*

- **Merged outputs:**
  - [merged/english.md](merged/english.md): 520 lines, 19,816 body words, **242 paragraphs** (exact 1:1 match with the 242 source paragraphs).
  - [merged/interlinear.md](merged/interlinear.md): 4,390 lines, 71,240 words, **242 numbered paragraphs** (874 interlinear units).

## Quality Audit

### What went well
- **Zero Victorian / avoided words in English:** Zero hits across all 19,816 words for `enlightenment`, `noble truth`, `clinging`, `element`, `fetter`, `effluent`, `canker`, `taint`, `influx`, `aggregate`, `volitional formation`, `dependent origination`, `dependently arisen`, `worldling`, `Blessed One`, `Venerable`, `monk`, `Thus have I heard`, `Dhamma`, `Nibbāna`, or `Saṅgha`.
- **Australian English & punctuation:** Zero US spelling hits (`realize`, `honor`, `favor`, `color`, `aging`, `offense`, `practiced`, etc.), zero `%%` placeholders, zero stray braces, and zero participle/verb collisions from first-use glossary enforcement.
- **Stage 3 surgical discipline:** Stage 3 reduced check problems across all three parts (`p01`: 201 → 191; `p02`: 61 → 49; `p03`: 79 → 65) with zero ungrounded edits refused and strong targeted repairs (e.g., `p01 42.1` fixing `bhavataḥ` `'of bhavat.'` → `'arise.'`; `p01 39.3` `anujñāpayiṣyāmo` `'grant'` → `'seek'`; `p03 42.1` `raśmibhis` `'flames'` → `'rays'`; `p03 66.1` `mā` `'Were they'` → `'Surely they were not'`; `p03 57.1` `utkṣepakena` `'an expelled'` → `'a suspended'`; `p03 69.2/69.4` `pārājika offences` → `offences entailing expulsion`).
- **Stage 2 parses:** Zero unanswered tokens across 874 units; `p01` and `p02` have zero `bhaga+yuṣmad` misparses and `p03` has zero line-3 dictionary leaks.
- **Narrative & doctrinal fidelity:** The surviving Gilgit episodes—Bimbisāra's conquest of Campā, the birth and education of Śāriputra and Mahāmaudgalyāyana, their examination of the six teachers, Saṃgharakṣita's journey through the solitary hells and his recitation of the *Nagaropamasūtra*, the *Nāgakumārāvadāna*, the sectarian-infiltrator and matricide ordination rules (*Mātṛghātaka*), and the list of bodily disqualifications—read smoothly and mark manuscript lacunae (`...`) cleanly.

### Minor items to clean up before delivery to `meobtis-en`
1. **One `prep+of` glitch (`p01` `1.3`, `english.md` & `interlinear.md` line 4):**
   - `that belong distinctively to of kṣatriyas kings...` → `that belong distinctively to kṣatriya kings...`.
2. **Terminology alignments (`english.md` & `interlinear.md` lines 3–4):**
   - `p01` `41.1` (`cāturmahābhautikaḥ`): `made of the four great primaries` (line 4) and `made of the four great elements` (line 3) → `made of the four great components` (`mahābhūta` → `great component`).
   - `p01` `45.3` (`anavasravo 'navasravāt`): `non-inflow` / `from non-inflow` (2× in line 3 & line 4) → `absence of defilement` / `from the absence of defilement` (avoiding `inflow`/`influx` for `āsrava`).
   - `p02` `27.2`, `27.6`, `27.10` (`merged` `79.2`, `79.6`, `79.10`): `` `bhagini` (sister) `` (3×) → `Bhagini` (kinship vocative, untranslated without parenthetical, matching `Amba`, `Tāta`, `Putra`).
3. **Two `bhaga+yuṣmad` misparses in `interlinear.md` line 2 (`p03` `70.1`, `72.1` = `merged` `227.1`, `229.1`):**
   - `*️⃣🤟🚹⨁①🆎(bhaga+yuṣmad)` (for `bhagavāṃ` in `buddho bhagavāṃ śrāvastyāṃ`) → `🚹⨀①(bhagavat)`.
4. **25 interlinear line-3 dictionary-entry leaks (`interlinear.md` only; 22 in `p01`, 3 in `p02`, 0 in `p03`):**
   - `p01` `9.5`, `17.3`: `bhāradvāja coming from or relating to Bharad-vāja, ŚBr` (2×) → `Bhāradvājas`; `17.3`: `kautsa relating to Kutsa, RPrāt` → `Kautsas`, `1. vātsa patr. fr. vatsa, VarBṛS. (v.l.)` → `Vātsas`, `śāṇḍilya derived from or composed by Śāṇḍilya` → `Śāṇḍilyas`.
   - `p01` `12.1`, `12.2`, `19.2`, `20.3`: `putraka a little son, boy, child (often used as a term of endearment` (4×) → `putrakāḥ`.
   - `p01` `28.7`, `29.1`, `40.1`: `Upatiṣya (= Pali Upatissa` (3×) → `Upatiṣya`.
   - `p01` `29.1`: `śāri (L. also written śārī or sāri) a partic. bird (= śār` → `Śāri`.
   - `p01` `34.4`, `34.8`, `35.1`, `35.3`, `35.4`, `40.3`, `42.2`, `43.1`: `māṇavaka a youth, lad, fellow (= prec.), Gobh` (8×) → `māṇavakāḥ`.
   - `p01` `40.1`: `Jain monk` (for `nigrantha`) → `nigrantha`.
   - `p02` `27.2`, `27.6`, `27.10` (`merged` `79.2`, `79.6`, `79.10`): `bhaginī a sister (‘the happy or fortunate one’, as having a brother), Mn` (3×) → `bhagini`.
5. **Cross-part first-use gloss deduplication on delivery:**
   - 33 glossary terms introduced in `p01` (or `p02`) were re-glossed as `` `term` (gloss) `` at the start of `p02`/`p03` because each part ran independently; deduplicate so each glossary term is glossed on its first occurrence in the merged text only.

## Status
- Kept under `docs/eval/Pravrajyāvastu-neon/2026-12-22/` (per-part runs in `runs/p01..p03/`, raw merged files in `merged/`, cleaned delivery files in `delivered/`).
- All listed minor items cleaned into `delivered/{english,interlinear}.md`, written to `meobtis-en/{en,interlinear}/Pravrajyāvastu.md`, and indexed in `meobtis.github.io` (`/translations/pravrajyavastu/`).
