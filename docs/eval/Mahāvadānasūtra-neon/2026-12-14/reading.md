# Reading: Mahāvadānasūtra (kavi-translate with Gemini Neon)

*(This reading is my own audit of the `agent-neon` run on 2026-12-14.)*

## Run summary

- **Source:** `/Users/christie/Repositories/Sanskrit/gretil/texts/religious-literature/buddhist/m/Mahāvadānasūtra.md` (Takamichi Fukita's 2003 Göttingen edition via GRETIL, 9,508 words total).
- **Preparation:** Split at the natural `Part Three` boundary into two restartable parts (`sections/p01.md`: 5,705 words; `sections/p02.md`: 3,772 words). Inline italics `*...*` (Fukita's damaged/restored-letter markers) were stripped so Sanskrit words remain intact for lookup; bold English headings `**...**` were placed on separate `###` lines; manuscript lacuna markers (`X`, `\_`, `^`, `+`) were preserved.
- **Model:** `agent-neon` (fresh Gemini Neon subagent per call via `.agents/skills/kavi-translate`, orchestrated by `run_part.py`)
- **Merged outputs:**
  - `docs/eval/Mahāvadānasūtra-neon/2026-12-14/merged/english.md` (778 lines, 92,158 bytes)
  - `docs/eval/Mahāvadānasūtra-neon/2026-12-14/merged/interlinear.md` (2,432 lines, 370,821 bytes)
- **Delivery:** Not delivered to `meobtis-en` (awaiting author instruction).

| Part | Scope | Units | Calls | Wall time (s) | Prompt tokens | Completion tokens | Parse departures (`model`) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `p01` | I. Prologue; II.A Seven Buddhas; II.B Vipaśyin Parts 1–2 | 289 | 37 | 4,563.6 | 1,944,842 | 170,724 | 763 (0 overridden) |
| `p02` | II.B Vipaśyin Part 3; III. How Did the Devatā Preach? | 178 | 23 | 2,910.2 | 1,030,391 | 101,432 | 532 (0 overridden) |
| **Total** | **Full Mahāvadānasūtra** | **467** | **60** | **7,473.8** | **2,975,233** | **272,156** | **1,295 (0 overridden)** |

*(Note: Both parts hit a 429 individual quota pause during their first pass and resumed cleanly via `--stage1-from` without re-running Stage 1.)*

## Stage 1 vs Stage 3

- **Stage 1:** Both `p01` and `p02` completed in a single whole-text pass each (0 continuations, 0 tails).
- **Stage 3:** Both parts converged cleanly in 3 edit passes (`converged: True`, 0 edits refused/ungrounded):
  - **`p01`:** 242 of 289 units unchanged; 36 edited (47 kept, 17 reverted; 64 words replaced out of 8,729; problems reduced from 248 to 224).
  - **`p02`:** 163 of 178 units unchanged; 9 edited (15 kept, 5 reverted; 7 words replaced out of 5,969; problems reduced from 151 to 144).
  - Useful surgical fixes included `jñānadarśanaṃ` `"vision of knowledge"` → `"knowledge and vision"`, `evaṃrūpo` `"conversation"` → `"conversation of such a kind"`, `vadata` grammar fix in `p02` unit 37.1, and `sukhaiṣi` `"accustomed to"` → `"seeker of"` / `"bent on seeking"`.

## Warnings in `report.md` (184 in `p01`, 95 in `p02`)

- **146** `source word left in the English` — overwhelmingly proper names (`Śrāvastī`, `Jetavana`, `Anāthapiṇḍada`, `Karīrikamaṇḍalavāṭa`, `Vipaśyin`, `Bandhumatī`, `Abṛha`, `Atapa`, `Sudṛśa`, `Sudarśana`, `Akaniṣṭha`, etc.) and untranslated honorifics (`Bhagavān`, `Bhadanta`, `āyuṣmāns`, `bhikṣus`).
- **49** `describing word of address` — mostly false positives on ordinary vocatives.
- **42** `particle not rendered` — mostly `eva`, `ca`, `api` absorbed naturally into English.
- **18** `dictionary-entry text` in `p01` (e.g. `sārathe`) and **17** `the same line as ...` (canonical refrains) + **6** `the line copies the source` (heavily lacunose metrical lines `X \_ ^ ...`).

## Items to fix before delivery to `meobtis-en`

1. **`merged/english.md` line 63 (II.A.3 Caste):** `"The Samyaksaṃbuddha Vipaśyin was a by `jāti` (birth)"` — dropped `kṣatriya` (should be `"was a kṣatriya by `jāti` (birth)"`).
2. **`merged/english.md` line 65 (II.A.3 verse):** `"from the from the kṣatriya lineage"` — doubled `"from the"`.
3. **`merged/english.md` lines 81–83 (II.A.7 Pair of Disciples):** Proper name **Saṃbhava** (chief disciple of Buddha Śikhin) was matched by `lint.py` against the glossary term `saṃbhava` and wrapped as `` `saṃbhava` (coming to be) `` / `saṃbhava`.
4. **`merged/english.md` line 71 (II.A.6 heading):** Source typo `"The Aśembly of Bhikṣus"` carried over from GRETIL.
5. **`merged/english.md` line 29 (Prologue):** `"an `bhāva` (existent)"` — article `"an"` before `"bhāva"`.
6. **Interlinear line 26 (`bhagavāṃ`):** BHS nominative `bhagavāṃ` (for `bhagavān`) was parsed as `*️⃣🤟🚹⨁①🆎(bhaga+yuṣmad)` instead of `🚹⨀①(bhagavat)`.
