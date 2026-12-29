# Audit reading: Saṅghabhedavastu s19 (King Ajātaśatru repents and is gained over)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s19.md` (lines 4437–4642 of GRETIL `Saṅghabhedavastu.md`, 4,794 words, 74 blocks, 154 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py`
- **Wall time:** 7,734.5 s (~2 h 09 m), 42 model calls in one uninterrupted run (0 refusals, 0 halvings, 0 thinking overruns)
- **Token estimates (`run.json`):** ~2,024,388 prompt tokens, ~173,066 output tokens

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 | 1 | 432.9 | 74 blocks in 1 pass, 4,433 source → 8,860 English words, complete & matched |
| Stage 2 | 11 | 3,460.7 | 10 passes + 1 compound-gloss call (5 asked, 0 changed); `parse_policy: model`, 804 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 10 | 584.4 | 141 baselines extracted + 13 missing written |
| Stage 3 (`edit`) | 21 | 2,922.8 | 3 edit passes, converged cleanly (0 oscillation); 46 edits proposed/applied (12 grammar, 21 meaning, 13 written), 0 ungrounded, 19 sentences edited (33 kept, 8 reverted); problems 243 → 226 |
| Stage 3 (`judge`) | 2 | 307.3 | 2 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Smooth, faithful narrative and Vinaya legal prose covering King Ajātaśatru's repentance and conversion, Devadatta striking Utpalavarṇā, the old sheep story, Devadatta's alliance with Pūraṇa Kāśyapa, Devadatta's death and descent into Avīci, Śāriputra and Maudgalyāyana visiting him in hell, the bull/ass, bull/jackal, and master-mechanic stories, and Upāli's eighteen-case legal taxonomy of Sangha schism through the final colophon (*"Here ends the Saṅghabhedavastu in the Vinaya."*).
2. **Interlinear (`interlinear.md`):** 845 lines; grammatical symbols and word-by-word glosses align cleanly with all 154 sentence units.
3. **Stage 1 vs Stage 3:** 122/154 sentences unchanged; 19 sentences kept surgical edits (33 kept, 8 reverted); problems reduced from 243 → 226; converged cleanly on pass 3 with 0 oscillation.
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **No dictionary-gloss leaks** detected (`Pāṇ.`, `Siddh`, `MW`, `fr. ` all absent).
   - **Vocative stem form:** `Upālin` (vocative of *Upāli* in Sanskrit) is preserved throughout the final legal catechism.
   - **Minor variation across parallel cases:** Cases 7–13 render `ānantaryeṇa karmaṇā` as `"a karman with an immediate fault"`, shifting to `"a karman with the fault of immediate retribution"` in cases 14–18.
   - **Recurring untranslated terms:** `kāla` (12) and `citta` (6).
