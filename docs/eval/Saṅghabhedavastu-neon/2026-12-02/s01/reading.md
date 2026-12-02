# Audit reading: Saṅghabhedavastu s01 (Opening and Lineage of kings)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s01.md` (lines 22–189 of GRETIL `Saṅghabhedavastu.md`, 4,848 Sanskrit words, 70 blocks, 242 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py`
- **Wall time:** 6,379.7 s (~1 h 46 m), 44 model calls (0 refusals, 0 halvings, 0 reasks, 0 thinking overruns)
- **Token estimates (`run.json`):** ~2,440,567 prompt tokens, ~198,669 output tokens

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 | 1 | 238.9 | 70 blocks in 1 pass, 4,848 source → 8,895 English words, complete & matched |
| Stage 2 | 12 | 3,127.9 | 11 passes + 1 compound-gloss call (9 asked, 6 changed); `parse_policy: model`, 951 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 7 | 464.4 | 242/242 baselines extracted, 0 missing |
| Stage 3 (`edit`) | 28 | 2,259.8 | 4 edit passes, converged; 116 edits proposed/applied (45 grammar, 71 meaning), 0 ungrounded, 45 sentences kept, 28 reverted; problems 379 → 335 |
| Stage 3 (`judge`) | 3 | 263.0 | 3 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Smooth, faithful narrative prose across the opening *piṇḍoddāna*/*uddāna*, the Śākya origin inquiry, Maudgalyāyana's *Aggañña*-style cosmology, the Ikṣvāku/Gautama/Virūḍhaka lineage, and the founding of Kapilavastu and Devadṛśa. All 70 blocks and footnote `[^1]` are preserved.
2. **Interlinear (`interlinear.md`):** 1,256 lines; grammatical symbols and word-by-word glosses align cleanly with the Sanskrit tokens. `bhukpuha` (corrupt/unclear reading in the opening *piṇḍoddāna*) is appropriately marked `?(bhukpuha)`.
3. **Stage 1 vs Stage 3:** 197 of 242 sentences remained unchanged; 45 sentences had surgical edits kept. Most kept edits were genuine improvements (e.g. translating *uddāna* cue-words `niryūha` → withdrawal, `jīrṇa` → aged, `parṣat` → assembly, `ṛddhi` → psychic power, `chadana` → covering, `haṃsa` → the goose; restoring `[^1]` placeholder).
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **Dictionary gloss leak (1 occurrence):** In the final paragraph (`69.1`), `grāmaṇī` was rendered as `grāma—ṇī (fr. -nī, Pāṇ. viii, 4, 14, Siddh` (raw Monier-Williams etymology string).
   - **Untranslated common nouns:** `kāla` (3 occurrences, e.g. `"it is kāla for deva to see it"`) and `citta` (7 occurrences) were left untranslated in places where English ("time", "mind") is clearer.
   - **Capitalisation after opening quotes:** `deva` appears lowercased at the start of direct speech (`"deva, the park has been beautifully prepared..."`).
   - **Glossary / technical terms:** `jāti` (birth), `dhyāna` / mental disposition, `saṃjñā` / apperception, `samādhi` / focus, `brahmacarya` / optimal life, and `abhiññā` / experiential understanding follow kavi's glossary conventions.
