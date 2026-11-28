# Reading: Ajitasenavyākaraṇa (kavi-translate with Gemini Neon)

*(This reading is my own audit of the `agent-neon` run on 2026-11-28, not an independent reviewer pass.)*

## Run summary

- **Source:** `/Users/christie/Repositories/Sanskrit/gretil/texts/religious-literature/buddhist/a/Ajitasenavyākaraṇa_sa_ajitasenavyAkaraNa.md` (513 lines, 3,779 source words, 654 units)
- **Model:** `agent-neon` (fresh Gemini 4 Neon subagent per call, strictly 1 subagent at a time, via `.agents/skills/kavi-translate`)
- **Parse policy:** `model` (757 model departures from lexicon #1, **0 overridden**)
- **Total calls:** 39 (`stage1`: 1, `stage2`: 8 + 1 compound glosses, `stage3.copy`: 10, `stage3`: 16 across 4 passes, `stage3.judge`: 3)
- **Wall time:** 6,256.1 s (~104 min)
- **Kept run folder:** `docs/eval/Ajitasenavyākaraṇa-neon/2026-11-28/run/`
- **Exchange folder:** `docs/eval/Ajitasenavyākaraṇa-neon/2026-11-28/exchange/`
- **Timing log:** `docs/eval/Ajitasenavyākaraṇa-neon/2026-11-28/timing.jsonl`
- **Previous `meobtis-en` pages backed up to:** `docs/eval/Ajitasenavyākaraṇa-neon/previous-meobtis/`
- **Delivered to (uncommitted, verified byte-for-byte):**
  - `/Users/christie/Repositories/Sanskrit/meobtis-en/en/sūtrapiṭaka/mahāyānasūtra/Ajitasenavyākaraṇam.md` (501 lines, 7,158 words)
  - `/Users/christie/Repositories/Sanskrit/meobtis-en/interlinear/sūtrapiṭaka/mahāyānasūtra/Ajitasenavyākaraṇam.md` (3,360 lines)

## Stage 1 → Stage 2 → Stage 3

- **Stage 1:** Completed the entire 3,779-word text in a single pass (7,016 English words, `complete: True`, `paragraphs matched to blocks: True`).
- **Stage 2:** Analysed all 645 units across 8 chunks (+ 1 compound-gloss call) with **0 halvings, 0 re-asks, and 0 unanswered words**. All 757 of Gemini Neon's parse departures from lexicon #1 were kept.
- **Stage 3:** 605 of 654 units kept verbatim from Stage 1; 39 units surgically edited (52 proposed, 52 applied, 0 refused; 41 kept by judge, 10 reverted; 170 words replaced out of 7,143); `converged: True`, `oscillations refused: 0`.

## Earlier `kavi` fixes verified on this Gilgit text

- `(Asv 104)` inline edition markers were skipped cleanly by `EDITION_MARKER_RE` (not parsed as Sanskrit words).
- Trailing `*` (`bhagavān*`, `prāviśat*`) was stripped cleanly by `tokenise()`.
- `/` and `//` daṇḍas split cleanly into units.
- `--parse-policy auto` → `model` preserved 757 Neon Stage 2 parse choices.

## Items to check first (mostly Gilgit manuscript markup)

1. **Square brackets `[...]` inside words (`tokenise()`):**
   - Editorial restoration brackets inside words (`śāripu[treṇa]`, `pātracīvaramā[traḥ]`, `maitrāyaṇī[putreṇa]`) split those words into fragments in Stage 2 line 2 (`śa | ripu | tra`, `?(pātracīvaramā) | tra`), similar to how `*...*` previously shattered words. Stripping inline `[` and `]` for Sanskrit in `tokenise()` would fix this generally.
2. **Curly-brace `{...}` editorial deletions and `/–MS: ...` inline apparatus notes:**
   - Line 40 `{vimocayeyaṃ tava lokanāyakāḥ}` was kept untranslated in braces in `english.md`, and line 32 `/–MS: vimocayeyaṃ ... uttārayeyaṃ` produced a separate `5.2` unit (`May I ferry across.`).
3. **Standalone `(Asv NNN)` page-marker lines:**
   - Standalone lines like `(Asv 106)`, `(Asv 128)` (`[116.13]`), and `(Asv 136)` (`[158.2]`) had 0 words in their analysis (noted by Stage 3 subagents 24 and 25) and were carried through as bare `(Asv NNN)`.
4. **Minor prose items to spot-check:**
   - Line 48: `"What is the `hetu` (primary cause), what is the primary `pratyaya` (cause)"` (had `"primary"` before `pratyaya` from `hetu` alternative replacement before `pratyaya` was wrapped).
   - Line 50: `"arhataḥ"` kept in inflected Sanskrit genitive form inside English prose.
   - Line 28: `"cakrikaṃ"` rendered `"the ring"` rather than `"bowl stand"` (`cakrikā` vs `cakrika` stem).
