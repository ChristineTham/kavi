# Running kavi on other texts with the gemma model

Written 2026-11-15 for Chris, to test kavi yourself on texts other than the Heart Sūtra; brought up to date on 2026-11-22 (Stage 3 now edits Stage 1's sentences surgically: design D6, iteration 5). The model is `gemma4:26b-mlx` (served by Ollama), the one every calibration run and loop used. The default model, `qwen3.8:27b-mlx`, has run the Heart once with the final code (`docs/eval/Prajñāpāramitāhṛdayasūtra-calibration.md`, section 6): its free translation is the better one and it takes three to five times as long (give it room to think: `--thinking-headroom 65536`).

## 1. Check that it is ready (once)

Ollama must be running (the app, or `ollama serve`) and the model pulled (about 16 GB):

```bash
ollama pull gemma4:26b-mlx
```

Then, from the repository folder, the preflight. It must end with `all good` and show all three stages on `gemma4:26b-mlx` with a context of 262,144 tokens:

```bash
cd /Users/christie/Repositories/Pali/kavi
uv run kavi doctor --lang sa --model gemma4:26b-mlx
```

(If the data is missing, `uv run kavi setup --sanskrit` fetches the Sanskrit lexicon data and `uv run kavi setup --dpd` the Pāḷi one; both are already in `data/` on this machine.)

## 2. Run a text (the short way)

`tools/kavi-gemma.sh` runs the settings calibrated on the Heart and keeps everything in one folder:

```bash
cd /Users/christie/Repositories/Pali/kavi
tools/kavi-gemma.sh "/path/to/text.md" sa
```

The folder defaults to `~/kavi-runs/<name>-<date>-<time>/`; give a third argument to choose it. The input is a Markdown file (the DSBC, GRETIL and SARIT files are fine: the front matter and layout are kept). `sa` is Sanskrit and Buddhist Hybrid Sanskrit; `pi` is Pāḷi (see section 7 first).

The same thing by hand, which is what the script does:

```bash
uv run kavi translate "/path/to/text.md" --lang sa --model gemma4:26b-mlx --think2 off --no-cache --keep ~/kavi-runs/mytext -o ~/kavi-runs/mytext/out.md
```

- `--think2 off`: Stage 2 without thinking (calibrated: the same errors with thinking on, at three times the time). Stage 1 and Stage 3 think (the default).
- `--no-cache`: ask the model afresh. kavi caches an answer by its prompt; use `--no-cache` when comparing runs.
- `--keep DIR`: where every file of the run goes (without it, `~/.cache/kavi/runs/<time>-<name>/`).

Run one kavi job at a time: a model takes tens of GB and a second job, or another heavy program, slows the first (one Heart run went at a fifth of the speed while the machine was busy; check `uptime`).

## 3. How long it takes (the Heart: 119 words, 21 sentences, this machine)

Stage 1 about 4 minutes; Stage 2 about 3 to 5 minutes; Stage 3 about 6 to 18 minutes on a quiet machine (the copy step under a minute, the first edit pass 4 to 9 minutes, its judge 2 minutes, then a further edit pass for the sentences that still have a problem). A whole run is 15 to 30 minutes; several times that when the machine is busy with something else. A longer text takes proportionally longer, mostly in Stage 3's thinking, so try a short text first. The code cuts a text into passes only when the model's context window or output limit forces it; on the Heart it was a single pass at every stage, and a long text has not been run yet.

## 4. What you get in the folder

- `english.md`: the plain-English page (Stage 3's lines with the house conventions: a term is `term` (gloss) at its first use, bare after; names bare; titles as the source writes them with the English beside).
- `interlinear.md`: the four-line page for each sentence (source; symbols; glosses; English).
- `stage1.txt` and `stage1-page.md`: Stage 1's free translation of the whole text. **Stage 3 has to be better than this, sentence by sentence** (the rule).
- `report.md`: every sentence's analysis, the checker's findings and Stage 3's warnings (a source word left in the English, a lost negation, a describing word of address not in its form).
- `stage2.json`: Stage 2's answers (lines 2 and 3).
- `stage3.baselines.txt`: the free translation's own words for each numbered sentence (Stage 3's starting text, character for character from `stage1.txt`); `stage3.edits.json`: every edit the model gave (the sentence's number, the word of Stage 2's analysis it rests on, whether the issue is that word's grammar or its meaning, the fault, and the sentence with the mend made), the Stage 2 entry the code found for it (`ground`), what the code worked out that it changed (`find`, `replace`, `words_replaced`), whether it was applied or why it was refused (it named no word of the sentence's analysis), and whether it was kept or put back; `stage3.pass1.txt` the text with the first pass's edits and `stage3.pass1b.txt` after the judge (and so on for later passes); `stage3.passes.json` every pass in full (the problems the code found, the problems it found in each edited sentence, the judge's two answers, `sound` and `says`, and the decision for each sentence: `A` the sentence before, `B` the edited one); `stage3.txt` and `stage3.json` the final lines (`model` in the JSON is the accepted line before the conventions).
- `calls.jsonl`: every prompt as sent, every reply and the model's thinking. `run.json`: the settings, the statistics and the times.

## 5. How to judge a result

1. Read `english.md` beside the source and beside `stage1.txt`. Stage 3 is right to leave a Stage 1 sentence as it is where that sentence is right.
2. Read `report.md` for the warnings and for how many sentences are Stage 1's own words unchanged, edited, or written new; read `stage3.edits.json` to see each edit, the Stage 2 word it rests on and the fault it was made for. Stage 3 does not rewrite the translation: every change has to rest on a grammar or meaning issue of a word in Stage 2's analysis, and it may be a word, a phrase or a complete sentence (the report says how many sentences were replaced whole).
3. Lines 2 and 3 (the parse and the word meanings) are in `interlinear.md`. The parse is the lexicon's first reading of each word (deterministic, from vidyut, the Cologne dictionaries and the rules in `src/kavi/sanskrit.py`); the meanings are the model's. Compounds and long sandhi chains are where it goes wrong most (the known faults of the Heart are in `docs/eval/Prajñāpāramitāhṛdayasūtra-loops/frozen/README.md`).
4. The model is not repeatable: the same prompt can give a different answer. Before you decide that a change helped, run twice.
5. With a translation of your own as the reference: `uv run kavi eval out.md reference.md --source text.md` gives chrF, word F1 and the convention findings (the numbers sit beside your reading, never in place of it).

## 6. Looking inside, without running a model

```bash
uv run kavi analyse --lang sa "bodhisattvaḥ prajñāpāramitām āśritya"
```

gives every word's headwords, forms and compound members from the lexicon alone (add `--full` for more). The exact prompt a stage would send, built by the code that sends it:

```bash
uv run kavi prompt --stage 3 "/path/to/text.md" --lang sa --model gemma4:26b-mlx --stage1-from RUN/stage1.txt --stage2-from RUN/stage2.json
```

(`--stage 1` and `--stage 2` need no recorded file.) To run only part of the work, or to repeat Stage 3 on a Stage 1 and a Stage 2 you have kept:

```bash
uv run kavi translate "/path/to/text.md" --lang sa --model gemma4:26b-mlx --until 1 --keep ~/kavi-runs/stage1-only
uv run kavi translate "/path/to/text.md" --lang sa --model gemma4:26b-mlx --think3 on --stage1-from RUN/stage1.txt --stage2-from RUN/stage2.json --keep ~/kavi-runs/stage3-again
```

`--until 1` is the free translation alone (about 4 minutes); `--until 2` is the analysis alone; `--no-refine` is Stage 3's first edit pass alone, without the judge; `--stage3-align` adds a call that looks, word by word, for words of the analysis the sentence has no English for (off by default: it finds them, and what it then prompts is not yet safe); `--plain-terms` leaves out the first-use `term` (gloss) form. `uv run kavi translate --help` lists everything.

## 7. What is not calibrated (expect faults here)

- **Only the Heart Sūtra has been calibrated end to end.** A new Sanskrit text runs through the same code, but the lexicon has been scanned whole only on the Heart, the Diamond Sūtra and the Mūlamadhyamakakārikā. Expect new lexicon faults (a compound cut wrongly, a sandhi chain, a word's meaning); they are fixed by general rules and a whole-text scan, not by a patch for one word (`docs/sanskrit-scope.md`, the skill `kavi-stage2-loop`).
- **Pāḷi (`--lang pi`) has not been run on a real text since the redesign**, only in unit tests with fake models. Several of Stage 3's checks (the list compounds, the `yāvat` formula, the gender of a compound's last member) read the Sanskrit lexicon and do nothing for Pāḷi. Try a short passage and expect more faults.
- **What the Heart's pages still get wrong** (so you know what to look for): `aniruddhā` is "unhindered" or "unobstructed" (both stages; the text means "unceased"); "three realms" for the three times; the one sentence Stage 2 cuts wrongly (`cittāvaraṇanāstitvād…`) stays as the free translation has it, broken; after a term's first use the page writes the bare Sanskrit term (your ruling is still needed on that, and on plurals and compound members). The page you read in `meobtis-en` is an earlier design's; the current one's pages are in `docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage3/gemma-26b/D6/i5/run/`.
- **Things that can go wrong with the model's JSON answers on this machine:** the server does not hold `gemma4:26b-mlx` to the JSON shape, and now and then an answer comes back as something else, or as blank space, or cut. kavi cuts such an answer short and asks again (`run.json` counts the re-asks); it costs minutes, not the run.
- **The Ollama app updates itself and restarts its server without asking.** If a run dies with "Connection refused", that is what happened: run it again.
- The Stage 1 prompt's hints were calibrated on one text; another text may need a hint added (a general one, never a word of the text).

## 8. If something goes wrong

- `doctor` says the model is missing: `ollama pull gemma4:26b-mlx`. Ollama not running: open the app or run `ollama serve`. kavi never falls back to another model on its own.
- A call that spends its whole budget thinking and writes no answer (finish `length`) is asked again without thinking, and `run.json` counts it (`thinking_overruns`). If it happens often, add `--thinking-headroom 32768`.
- Very slow: `uptime` and `ps -Ao pid,pcpu,comm -r | head` for other heavy jobs; one kavi job at a time.
- A wrong page, a surprising sentence: open `calls.jsonl` (one JSON record per line: stage, messages, reply, thinking, seconds) and read the prompt the model was given and what it thought.

## 9. Calibrating a new text properly

What you do here is a test. To calibrate a text the way the Heart was (a reference made by the best model at maximum effort, the Stage 2, Stage 1 and Stage 3 loops, a final run, the write-up), ask me to run the skill `kavi-calibrate-text`; send the run folder and what you found wrong.
