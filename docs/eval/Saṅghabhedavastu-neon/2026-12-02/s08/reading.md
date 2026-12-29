# Audit reading: Saṅghabhedavastu s08 (Dedication of Nyagrodhārāma)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s08.md` (lines 1930–2125 of GRETIL `Saṅghabhedavastu.md`, 5,045 words, 67 blocks, 106 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py`
- **Wall time:** 8,745.9 s (~2 h 26 m), 41 model calls in one uninterrupted run (0 refusals, 0 halvings, 0 thinking overruns)
- **Token estimates (`run.json`):** ~2,438,719 prompt tokens, ~206,852 output tokens

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 | 1 | 417.8 | 67 blocks in 1 pass, 4,878 source → 9,963 English words, complete & matched |
| Stage 2 | 12 | 4,125.0 | 11 passes + 1 compound-gloss call (21 asked, 0 changed); `parse_policy: model`, 903 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 7 | 472.0 | 104 baselines extracted + 2 missing written |
| Stage 3 (`edit`) | 20 | 3,166.4 | 4 edit passes (backstop reached); 66 edits proposed/applied (18 grammar, 46 meaning, 2 written), 0 ungrounded, 23 sentences edited (26 kept, 16 reverted); problems 153 → 142 |
| Stage 3 (`judge`) | 4 | 531.6 | 4 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Smooth, faithful narrative prose across the dedication of Nyagrodhārāma, the going forth of the Śākya princes, Devadatta's entrapment, and Appendix II (the *Catuṣpariṣatsūtra* miracles at Urubilvākāśyapa's hermitage, `CPS 24g`–`24q`).
2. **Interlinear (`interlinear.md`):** 598 lines; grammatical symbols and word-by-word glosses align cleanly with all 106 sentence units.
3. **Stage 1 vs Stage 3:** 81/106 sentences unchanged; 23 sentences kept surgical edits (26 kept, 16 reverted); problems reduced from 153 → 142.
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **No dictionary-gloss leaks** detected (`Pāṇ.`, `Siddh`, `MW`, `fr. ` all absent).
   - **Proper name caught by glossary (`4.1`):** The personal name *Aniruddha* (son of Droṇodana) was rendered `Unceased` in Stage 1 and wrapped as `` `aniruddha` (unceased) `` / lowercased `aniruddha` in Stage 3.
   - **Epithet substitution (`CPS 24q.1`):** Śakra's title *lord of devas* (`devānām indraḥ`) was rendered `"Śakra, Bhagavān of devas"` (likely from a lint/glossary rewrite of "lord" → `Bhagavān`).
   - **Recurring untranslated terms:** `kāla` (15) and `citta` (21) left untranslated in places.
