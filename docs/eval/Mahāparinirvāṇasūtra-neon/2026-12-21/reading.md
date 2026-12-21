# Reading: Mahāparinirvāṇasūtra (kavi-translate with Gemini Neon)

*(This reading is my own audit of the `agent-neon` run on 2026-12-21/22.)*

## Run summary

- **Source:** `/Users/christie/Repositories/Sanskrit/gretil/texts/religious-literature/buddhist/m/Mahāparinirvāṇasūtra.md` (Ernst Waldschmidt's 1950–1951 Berlin edition via GRETIL, Vorgänge 1–51, 21,720 body words).
- **Preparation:** Split at Waldschmidt's Vorgang boundaries into five restartable parts (`sections/p01.md`–`sections/p05.md`). Waldschmidt's manuscript-restoration parentheses `(` `)` and stray `*` were removed so Sanskrit words stay intact for vidyut/Cologne lookup; all Vorgang numbers (`1.1`–`51.27`), lacuna markers (`........`, `+ + +`), and editorial notes (`Nur im Tib.`, `Sondertext I/II`) were preserved.
- **Model:** `agent-neon` (fresh Gemini Neon subagent per call via `.agents/skills/kavi-translate`, orchestrated by `run_part.py`)
- **Parse policy:** `model` across all five parts (including `p04/run-final`, rebuilt with `--parse-policy model` from `p04`'s completed `stage1.txt`, `stage2.json`, and judged `stage3.pass2b.txt`).
- **Merged outputs:**
  - `docs/eval/Mahāparinirvāṇasūtra-neon/2026-12-21/merged/english.md` (1,565 lines, 224,975 bytes)
  - `docs/eval/Mahāparinirvāṇasūtra-neon/2026-12-21/merged/interlinear.md` (9,985 lines, 931,082 bytes)
- **Delivery:** Not delivered to `meobtis-en` (awaiting author instruction).

| Part | Scope | Words | Units | Final-run calls | Wall time (s) | Parse departures (`model`) | Stage 3 kept / reverted | Problems start → end |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `p01` | Vorgänge 1–13 (Rājagṛha to Vaiśālī & Āmrapālī) | 4,406 | 391 | 30 | 4,105.8 | 787 | 50 / 40 | 163 → 139 |
| `p02` | Vorgänge 14–27 (Veṇugrāmaka, Cāpāla, Mahāpadeśa, Cunda) | 4,422 | 410 | 34 | 3,856.1 | 700 | 25 / 20 | 141 → 135 |
| `p03` | Vorgänge 28–33 (Putkasa, Kuśinagarī, Sondertext II) | 4,878 | 418 | 16 *(Stage 3)* | 1,402.2 *(+2,448.6 S1–S2)* | 743 | 33 / 8 | 201 → 176 |
| `p04` | Vorgänge 34–40 (Mahāsudarśana, Funeral honours, Subhadra) | 4,418 | 388 | 0 *(built from 28-call pass 2b)* | 20.6 *(+4,416.7 S1–S3p2)* | 937 | — *(pass 2b)* | — |
| `p05` | Vorgänge 41–51 (Final instructions, Parinirvāṇa, Relics) | 3,596 | 370 | 23 | 3,163.9 | 764 | 20 / 15 | 131 → 126 |
| **Total** | **Vorgänge 1–51 (full text)** | **21,720** | **1,977** | **103** *(+41 prior S1–S3)* | **19,414.0** *(incl. resumed stages)* | **3,931** | **128 / 83** *(p01–03, p05)* | — |

## Stage 1 vs Stage 3

- **Stage 1:** All five parts translated in a single whole-text pass each (0 continuations, 0 tails).
- **Stage 3:** Converged cleanly in 3 edit passes on `p01`, `p02`, `p03`, and `p05` (`converged: True`, 4 edits refused out of 1,589 units in those four parts); `p04` completed Stage 3 passes 1 and 2 (judged `stage3.pass2b.txt`) before a 429 quota pause on the final pass 3 call and was assembled directly from `stage1.txt` + `stage2.json` + `stage3.pass2b.txt` with `--parse-policy model`.
- Code-detected problems decreased on every Stage 3 run (`p01` 163 → 139, `p02` 141 → 135, `p03` 201 → 176, `p05` 131 → 126).

## Warnings in `report.md` (766 total across all five parts)

- **314** `source word left in the English` — overwhelmingly proper names (`Rājagṛha`, `Gṛdhrakūṭa`, `Ajātaśatru`, `Vaidehīputra`, `Varṣākāra`, `Vṛji`, `Vaiśālī`, `Kuśinagarī`, `Malla`, `Pippalāyana`, `Droṇagrāmaka`, etc.) and untranslated honorifics/vocatives (`Bhagavān`, `Bhadanta`, `āyuṣmān`, `bhikṣus`, `bhavat`, `bhavantaḥ`, `bho Gautama`).
- **184** `the same line as ...` — legitimate canonical refrains (e.g. the repeated seven principles of non-decline and the relic-division refrain).
- **170** `describing word of address` — false positives on ordinary vocatives.
- **57** `particle not rendered` — mostly `eva`, `ca`, `api` absorbed naturally into English.
- **32** `dictionary-entry text`, **6** `a negation of the analysis`, **3** `the line copies the source` (damaged lacunose lines).

## Minor items to check before delivery to `meobtis-en`

1. **`merged/english.md` line 21:** Heading reads `# Mahāparinirvāṇasūtra 1.1` because `1.1` was pulled onto the title line; move `1.1` down to line 23 (`# Mahāparinirvāṇasūtra\n\n1.1 Thus heard by me.`).
2. **`merged/english.md` line 1528 & 1532 (51.2, 51.6):** `"that bhavantas Gautama"` (plural-looking `bhavantas` from genitive `bhavato` / `bhavataḥ` — should be `bhavat Gautama` as in 51.20).
3. **`merged/english.md` line 1530 (51.4):** `"brāhmaṇā"` (long final `ā` in `"the brāhmaṇā of the Dhūmra clan"` / `"the brāhmaṇā chief minister"` — minor typos for `brāhmaṇa`).
4. **German editorial notes (`Nur im Tib.`, `Nur Tib. u. Chin.`):** Rendered cleanly in English (`Only in Tibetan.`, `Only Tibetan and Chinese; Pāli.`) throughout.
5. **Frontmatter `english_title`:** Add `english_title: "The Great Final Extinguishment Sūtra"` (or your preferred English title) if delivering to `meobtis-en` and indexing in `meobtis.github.io`.
