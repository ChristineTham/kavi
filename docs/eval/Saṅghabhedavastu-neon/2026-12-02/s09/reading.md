# Audit reading: Saṅghabhedavastu s09 (Buddha's command on the element water)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s09.md` (lines 2126–2338 of GRETIL `Saṅghabhedavastu.md`, 5,249 words, 82 blocks, 144 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py`
- **Wall time:** 9,366.4 s (~2 h 36 m), 42 model calls in one uninterrupted run (0 refusals, 0 halvings, 0 thinking overruns)
- **Token estimates (`run.json`):** ~2,564,311 prompt tokens, ~206,065 output tokens

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 | 1 | 515.0 | 82 blocks in 1 pass, 5,082 source → 10,935 English words, complete & matched |
| Stage 2 | 13 | 4,511.2 | 12 passes + 1 compound-gloss call (22 asked, 1 changed); `parse_policy: model`, 1,042 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 8 | 605.9 | 141 baselines extracted + 3 missing written |
| Stage 3 (`edit`) | 18 | 3,339.9 | 3 edit passes, converged (0 oscillation); 47 edits proposed (46 applied/written, 1 refused: sentence not asked in pass), 0 ungrounded, 27 sentences edited (31 kept, 10 reverted); problems 201 → 177 |
| Stage 3 (`judge`) | 2 | 346.4 | 2 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Fluent, faithful prose across the completion of Appendix II (`CPS 24r`–`25b`, the water-element miracle and the conversion of Urubilvākāśyapa and his two brothers), the first announcement of the Great Man's birth, and the avadāna/jātaka stories of the two merchants, the thirsty caravan, the merchant Dhanaratha, and King Vajrabāhu with the five yakṣas.
2. **Interlinear (`interlinear.md`):** 778 lines; grammatical symbols and word-by-word glosses align cleanly with all 144 sentence units.
3. **Stage 1 vs Stage 3:** 114/144 sentences unchanged; 27 sentences kept surgical edits (31 kept, 10 reverted); problems reduced from 201 → 177; converged cleanly on pass 3 with 0 oscillation.
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **No dictionary-gloss leaks** detected (`Pāṇ.`, `Siddh`, `MW`, `fr. ` all absent).
   - **Unsplit dvandva compounds:** `Nadīgayākāśyapa` (for *Nadīkāśyapa and Gayākāśyapa* in `3.1`, `4.1`, `6.1`) and `śramaṇabrāhmaṇa` left joined.
   - **Source editorial markup:** One GRETIL angle-bracketed reading (`<na>` in `meat <na> or blood`) carried through verbatim.
   - **Recurring untranslated terms & speech-initial casing:** Occasional `kāla`, `citta`, `bhadra`, and `"deva,"` lowercased at speech opening.
