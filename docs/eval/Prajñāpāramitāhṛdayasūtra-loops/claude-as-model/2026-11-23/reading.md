# kavi with Claude as the model: the first run, read (the Heart Sūtra, 2026-11-23)

My own reading; no reviewer. The run: `run/` (the pages `english.md`, `interlinear.md`, `out.md`; `stage1.txt`, `stage2.json`, `stage3.txt`, `report.md`, `calls.jsonl`); every prompt and every answer: `exchange/`.
Inputs as for the pages delivered on 2026-11-23: the emended copy of the source (8.1) and the glossary with its six new lines; the code is Stage 3 design D6, iteration 6.

## The calls

| call | stage | answered by | effort | seconds | subagent tokens |
| :--- | :--- | :--- | :--- | ---: | ---: |
| 1 | Stage 1, the free translation | a general-purpose subagent with the brief | the session's (max) | 979 | 217,206 |
| 2 | Stage 2, 140 words | `kavi-model` | high | 157 | 82,440 |
| 3 | Stage 2, two compound glosses asked again | `kavi-model` | high | 8 | 37,415 |
| 4 | Stage 3, the copy | `kavi-model` | high | 15 | 40,245 |
| 5 | Stage 3, the edit call | `kavi-model` | high | 31 | 52,262 |
| | | | | **1,190** | **429,568** |

The four calls at high effort: 211 s and 212,362 tokens. Each call carries about 37,000 tokens whatever its size (calls 3 and 4 are small). The run's own clock (26,713 s) includes seven hours in which it waited for the author's ruling on the effort.
No answer was refused, no call was asked again, no sentence or word was left unanswered.

## What the stages did

- **Stage 1** wrote the whole translation; every sentence of the page is its sentence.
- **Stage 2** answered all 140 words in one call. It took the lexicon's first candidate for every word (the report: the model's number named another candidate for 0 words). Against the reference analysis: the symbols differ in the same 8
  words as with every model (the lexicon's), and 28 glosses differ in wording (qwen: 59; gemma: 68), none of them in sense by my reading but two: `satyam` "truth" (the glossary's noun, where the word is the adjective) and the two halves
  of the lexicon's wrong cut in 8.2, which the subagent reported itself ("the list cuts `cittāvaraṇanāstitvāt` as `cittāvaraṇana` + `astitvāt` and offers only `citta + avara + nanā` for the first"): line 3 there reads "of obstruction of
  mind, non- | because of existence".
- **Stage 3**: the copy gave all 21 sentences their own words; the code's checks found no problem in any; the edit call answered `{"edits": []}`. Nothing was changed: on this text, with this model, the free translation already agrees with the
  analysis, and Stages 2 and 3 confirm it and build the interlinear.

## The page

By my reading every one of the 21 sentences is right (the delivered page, qwen's: 19). Against the delivered page it has "looked closely" (3.1; there: "looked back"), "the incantation equal to the unequalled, the allayer of all
dissatisfaction, the truth because it is not false" (9.1; there: "true and not false"), "It is as follows:" (9.2; there: "It is thus—."), "no form, sound, smell, taste, tangible, or phenomenon" (6.3), and the same reading of 6.1 (the six
terms), 8.1 ("And a bodhisattva, relying on the prajñāpāramitā, dwells without obstruction of the `citta` (mind).") and 8.3 ("the three times").

Blemishes, none of them the model's choice of sense:
- 9.1 "the `satya` (truth) because it is not false": the glossary's noun where the text has the adjective (true).
- 6.2 "no rūpa, no vedanā, no saṃjñā, no mental constructions, no vijñāna": the plural is not written as the term (the open ruling on plurals after first use).
- The heading: "(The Discourse of the Heart of the Perfection of Wisdom the concise text)": Stage 1 wrote "[the concise text]" and the brackets were lost on the way to the page.
- 4.2 begins with a lower-case term ("śūnyatā is not separate from rūpa; …"): the convention's form after first use.
- 8.2, lines 2 and 3 of the interlinear: the lexicon's wrong cut of `cittāvaraṇanāstitvāt` stands (line 4 is right).

Warnings of the report: the title's source words in the heading (by design); "particle not rendered: sma" in 3.1 and 3.2 (false alarms: both are in the past tense).

## What this run does not show

- The Heart's reference was made by the same model from the same kind of prompt, so that this page is close to the reference says little. A text the model has not been graded on would say more.
- The subagents may be shown the project's instructions, which discuss this text's faults; on another text that cannot matter.
- Stage 1 ran at maximum effort (before the author's ruling), the other calls at high: this is not yet a whole run at high effort.
