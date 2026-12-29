# Audit reading: Saṅghabhedavastu s11 (Story of Śaṅkha and Likhita)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s11.md` (lines 2506–2690 of GRETIL `Saṅghabhedavastu.md`, 5,130 words, 75 blocks, 123 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py`
- **Wall time:** 8,929.5 s (~2 h 29 m), 41 model calls in one uninterrupted run (0 refusals, 0 halvings, 0 thinking overruns)
- **Token estimates (`run.json`):** ~2,389,667 prompt tokens, ~193,069 output tokens

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 | 1 | 547.6 | 75 blocks in 1 pass, 4,968 source → 9,697 English words, complete & matched |
| Stage 2 | 12 | 4,421.9 | 11 passes + 1 compound-gloss call (16 asked, 0 changed); `parse_policy: model`, 829 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 6 | 515.4 | 123/123 baselines extracted, 0 missing |
| Stage 3 (`edit`) | 24 | 3,084.9 | 4 edit passes, converged; 34 edits proposed/applied (12 grammar, 22 meaning), 0 ungrounded, 17 sentences edited (17 kept, 9 reverted); problems 161 → 155 |
| Stage 3 (`judge`) | 3 | 326.4 | 3 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Smooth, faithful prose across Śaṅkha and Likhita, the beggar story (King Bhadrika's previous birth), the barber story, Ānanda's birth, conversion, mathematical exhibition, previous births (astronomer, physician, prince attending a pratyekabuddha), appointment as the Buddha's attendant, and his foremost rank among learned monks.
2. **Interlinear (`interlinear.md`):** 665 lines; grammatical symbols and word-by-word glosses align cleanly with all 123 sentence units.
3. **Stage 1 vs Stage 3:** 106/123 sentences unchanged; 17 sentences kept surgical edits (9 reverted); problems reduced from 161 → 155; converged cleanly on pass 4.
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **No dictionary-gloss leaks** detected (`Pāṇ.`, `Siddh`, `MW`, `fr. ` all absent).
   - **Honorific/lint over-substitutions in the final paragraphs:**
     - `in this very Bhagavān aeon` (for *bhadrakalpa*, "auspicious/fortunate aeon", likely rewritten from "blessed aeon").
     - `this bhikṣavo Ānanda` / `By the bhikṣavo Ānanda` (vocative plural `bhikṣavo` substituted where singular `bhikṣu` belongs).
     - `arhataḥ` (inflected genitive) kept in `Tathāgata, arhataḥ, Samyaksaṃbuddha`.
   - **Recurring untranslated terms:** `kāla` (31), `citta` (8), `puṇya`, `phala` (used for literal tree fruit in `1.1`), and lowercased `"deva,"`.
