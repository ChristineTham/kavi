# Audit reading: Saṅghabhedavastu s04 (The sage Bhārgava)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s04.md` (lines 789–1067 of GRETIL `Saṅghabhedavastu.md`, 5,023 words, 98 blocks, 162 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py`
- **Wall time:** 5,435.2 s (~1 h 31 m), 49 model calls in one uninterrupted run (0 refusals, 0 halvings, 0 reasks, 0 thinking overruns)
- **Token estimates (`run.json`):** ~2,674,949 prompt tokens, ~201,544 output tokens

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 | 1 | 192.1 | 98 blocks in 1 pass, 4,841 source → 9,810 English words, complete & matched |
| Stage 2 | 12 | 2,295.7 | 11 passes + 1 compound-gloss call (9 asked, 1 changed); `parse_policy: model`, 1,055 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 8 | 456.4 | 162/162 baselines extracted, 0 missing |
| Stage 3 (`edit`) | 32 | 2,145.6 | 4 edit passes (backstop reached); 64 edits proposed/applied (15 grammar, 49 meaning), 0 ungrounded, 34 sentences edited (34 kept, 13 reverted); problems 177 → 131 |
| Stage 3 (`judge`) | 5 | 310.1 | 5 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Smooth, faithful narrative and doctrinal prose covering the sage Bhārgava, Rājagṛha and King Bimbisāra, the hermitage of the sages, the Nairañjanā austerities, the three similes, Nandā and Nandabalā, Svastika, the three watches of the night (supernormal knowledges and awakening), and Māra's defeat and the rumour at Kapilavastu.
2. **Interlinear (`interlinear.md`):** 893 lines; grammatical symbols and word-by-word glosses align cleanly with all 162 sentence units.
3. **Stage 1 vs Stage 3:** 128/162 sentences unchanged; 34 sentences kept surgical edits (13 reverted); problems reduced from 177 → 131.
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **No dictionary-gloss leaks** detected (`Pāṇ.`, `MW`, `fr. ` all absent).
   - **Source editorial angle brackets:** GRETIL editorial restorations in `<...>` (`<mārasya>`, `<avidyāśravāc cittaṃ vimucyate>`) were carried through verbatim; the second is a full clause that remains untranslated inside `<...>`.
   - **Repeated phrase in awakening passage:** `"Through the abhijñā of the \`āryasatya\` (realisation) of knowledge of the destruction of the defilements"—of the realisation of knowledge of the destruction of the defilements.` (minor duplication at the quote boundary).
   - **Glossary alignment:** `āryasatya` (realisation), `bhava` (existence), `jāti` (birth), `brahmacarya` (optimal life), `duḥkha` (dissatisfaction), `hetu` (primary cause), `pratyaya` (cause), `saṃsāra` (cycle of rebirth), and `dhātu` (component) follow kavi's glossary.
