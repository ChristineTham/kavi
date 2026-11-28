# Stages 2 and 3 improved on the Prajñāpāramitāstotra: the loops of 2026-11-14

This records the improvement loops of Stage 2 (the per-sentence analysis grounded on the dictionary's parses) and Stage 3 (the
review) of `kavi translate --interlinear`, run on the Prajñāpāramitāstotra with the Stage 1 draft held fixed. It is the history of
the changes and the reasons for them. The Stage 1 loops are in `Prajñāpāramitāstotra-stage1-loops.md`, the comparison of the models'
Stage 1 drafts in `Prajñāpāramitāstotra-comparison.md`. The final output of Stage 3 on the default model is
`Prajñāpāramitāstotra-qwen-27b-stage3.md` (the interlinear page) and `-stage3.en.md` (the plain English).

## The procedure

- **Fixed input.** Stage 1's draft is qwen3.8:27b-mlx's (the default model's) reply of the final Stage 1 prompt, recorded once and
  handed back to the pipeline's own Stage 1 pass in every iteration, so that only Stages 2 and 3 differ between iterations. Stage 1's
  prompt and drafts stayed byte-identical throughout (the hymn's Stage 1 prompt hash `d47f7e35b4d84556`; the eight recorded replies of
  the Stage 1 loops replayed through the code give their saved drafts).
- **Fastest model first, then the default** (the author's order: most of the improvements happen early). Iterations `g0`..`g6` ran
  Stages 2 and 3 on gemma4:26b-mlx (a run took 15 minutes, then 4); `q0`..`q2` on qwen3.8:27b-mlx, the default (28 minutes, then 12).
  The changes are cumulative and were never reset; there was no cap on iterations. Between graded iterations I made changes that
  needed no model (offline replays of the recorded answers through the new code showed what the deterministic changes do).
- **Grading.** A separate reviewer agent grades, for every one of the 42 verse lines, the Stage 2 sentence and the Stage 3 final
  (OK / SENSE / CONV against the reference translation and the author's conventions), and, for every word, the parse Stage 2 chose
  and its gloss (PARSE / GLOSS / CONV), says where each defect came from (Stage 1's draft, Stage 2, Stage 3, the lexicon), and says
  for each change since the previous graded iteration whether it helped, did nothing or hurt. From the second grading on, a line or
  word whose text is unchanged keeps the previous verdict. The brief, the packets and the reports are scratch files
  (`/private/tmp/claude-501/…/scratchpad/s23/`); the numbers are below.
- **Objective numbers** beside the grades (the form check of the Stage 1 loops, chrF and word F1 against the reference, calls, time).
- The reference translation is `Prajñāpāramitāstotra-ref.md` (written by Claude at the author's instruction); there is no reference
  interlinear, so the reviewers graded the words by their own knowledge of the Sanskrit and the dictionary text the prompt shows.

## What the loops found (read this first)

1. **A model that reviews its own translation makes it worse.** The baseline's review (gemma, g0) improved 1 line of 42 and made 13
   worse; with the first round of repairs 3 better and 9 worse; the reviewer's issues were real in about one case in ten (5 of 54, 5 of 38),
   the rest were "this is a paraphrase of the dictionary phrase", a dictionary's first sense, a misreading of a rule, or the reviewer restating its own
   earlier fix, and each accepted revision kept the loop going (a line changed five times in five rounds). The same was found for qwen (13
   issues, none verifiable). So a revision is now taken **only as a verified small improvement** (it keeps at least 70 percent of the
   line's words, loses no term, describing word of address or negation, and removes a checker finding or a form fault or renders a particle the
   line left out), and **the review model is opt-in** (`--model-review`): off, Stage 3 is the checker, the program's own issue (a particle
   whose English the sentence leaves out), the translator's revision under that gate, and the deterministic first-use pass. It cost 55 percent of
   qwen's first run and 38 percent of gemma's, and changed one line in forty-two.
2. **Why the token caps were hit.** The review sent the whole 44-line text with the dictionary table of every word in one prompt of about 31,800
   tokens, nearly all of the 32,768-token window kavi asked Ollama for (the models offer 262,144), and asked for a rewrite of every line; its reply
   cap, `min(--max-tokens, 256 per segment)`, was clamped to 2,048 (512 for a small batch). Now: the window is 65,536 (`$KAVI_OLLAMA_NUM_CTX`);
   `--max-tokens` is a ceiling (8,192) and each call asks for what its own work needs (Stage 2 45 tokens a word + 300; the review 500 + 250 a
   segment); the review reads a verse or paragraph at a time (at most 8 segments); and **Stage 2, the review and a revision ask the server to hold the
   reply to a JSON schema** (Ollama's structured output works on its MLX runner). On a word list the lexicon had got wrong, qwen wrote prose for
   about 100 seconds a call, three times over; held to the schema it answers in 10 seconds. A revision's reply was cut by the token limit in 12 of 26
   calls for qwen (it reasoned aloud after its translation); now it is one JSON line.
3. **Conventions are kept by code, not by the model.** In the baseline, Stage 1 had the eight describing words of address in form (8 of 8),
   Stage 2 had 1 and Stage 3 2; Stage 3 had 13 daṇḍas, 47 backticks on ordinary words, lines without a capital or a full stop. The text of Stage 2
   and of every accepted revision is now finished as the discourse draft is: no layout marks or brackets, backticks only on a glossary term or a
   describing word of address (the draft's `word` (English) is restored where the model dropped its English; a word written beside its English, or in its
   lemma or stem form, is folded into the sentence; a name or honorific is written in its bare form), a capital and a full stop where a paragraph or verse
   begins and ends, no daṇḍa shown to the model, a title left as the discourse pass gave it. The first-use pass (`term` (rendering) at a glossary term's
   first use in the text) now takes the terms inside compounds (rāgadveṣa) and after the privative nis- (niṣprapañca), plural renderings (selves), and
   a backticked term with no rendering.
4. **The checker's false findings drove the damage.** "Present tense may have been rendered as past" fired on any English "-ed" ("indeed", "is attained");
   "honorific/vocative does not appear untranslated" on a word the lexicon wrongly reads as a vocative; a glossary rendering was forced on an adverbial
   instrumental (sukhena "easily", bhāvena); another term's rendering (designation, prajñapti's) was rewritten as a different term. Each was narrowed, and the
   checker's own findings now go to the translator directly instead of through the reviewer.
5. **Stage 2.** The model chose a name reading the dictionaries list after a word's ordinary readings (ekā "N. of Durgā", bhīmadarśanā, anindite): now
   the ordinary reading unless the text capitalises the word. It dropped the English of a describing word of address and took a locative parse for a vocative:
   the draft's span is restored, a vocative reading is taken for a word the draft addresses, and the preposition before it goes. The prompt's rule 3 said
   "leave any vocative untranslated" beside rule 4's `word` (English): it now names honorifics, names, titles and customary forms. A word gloss is English, not
   `source word` (English); a describing word's gloss is its English alone. Rule 8 keeps every draft phrase that agrees with the parses; rule 1 says an
   accusative is never the subject. (A sentence saying that the candidates are listed best first, tried in q2, moved 5 of 165 parse choices, one for the worse because
   the lexicon lists the ablative of an -oḥ form before the genitive, and was taken out again.)
6. **gemma and qwen as Stage 2.** gemma re-translates from the words and so repairs some of Stage 1's errors and damages some right drafts (six); qwen keeps
   the draft (word F1 of 95 or more with it in 25 of 42 lines; gemma in 4), damages one, and leaves 14 of Stage 1's errors standing. The sense counts are about
   the same (SENSE 19 to 20 of 42 in Stage 3), qwen is 2.3 times slower per call (20 s against 5), and qwen never leaves a source word bare.
7. **What is left is not a prompt matter.** Stage 3's SENSE lines are almost all Stage 1's errors left standing (19 of qwen's 20: 14 plain, 5 with a lexicon cause),
   with the model's dictionary-first glosses and the lexicon (26 of the 53 wrong words: see "For the author").

## The iterations

Grades are the reviewers' (lines of 42; words of 263); "chrF" is Stage 3's text against the reference (Stage 1's draft: 60.4; word F1 70.5).

| iteration | model | what changed | time, calls | Stage 3: OK / SENSE / CONV | Stage 2: OK / SENSE / CONV | wrong words | chrF |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| g0 | gemma4:26b-mlx | the committed code (the baseline) | 912 s, 84 | 2 / 29 / 11 | 12 / 22 / 8 | 66 | 56.2 |
| g1 | gemma4:26b-mlx | caps and schemas; issues-alone review, 8 segments a call; form of the text; the checker narrowed; names; prompt rules | 628 s, 122 | 13 / 25 / 4 | 18 / 19 / 5 | 55 | 60.0 |
| g2 | gemma4:26b-mlx | the review gate takes a verified improvement only | 579 s, 89 | (not graded) | | | 59.9 |
| g3 | gemma4:26b-mlx | gate on particles, not model glosses; overlap floor; describing words; titles kept | 393 s, 84 | (not graded) | | | 61.8 |
| g4 | gemma4:26b-mlx | bare terms wrapped; a source word beside its English folded | 413 s, 81 | (not graded) | | | 61.1 |
| g5 | gemma4:26b-mlx | lemma and stem forms folded; names in bare form | 392 s, 83 | 20 / 19 / 3 | 18 / 20 / 4 | 54 | 62.3 |
| g6 | gemma4:26b-mlx | compound members' first use; the review model off; JSON revisions | 222 s, 44 | (not graded) | | | 63.1 |
| q0 | qwen3.8:27b-mlx | = g5's code | 1,699 s, 78 | (not graded; 13 replies cut) | | | 61.9 |
| q1 | qwen3.8:27b-mlx | = g6's code | 915 s, 46 | 22 / 20 / 0 | 15 / 20 / 7 | 53 | 61.9 |
| q2 | qwen3.8:27b-mlx | titles and names; candidates "best first"; "O" and plural in glosses; the kinship word | 730 s, 44 | 20 / 22 / 0 | 14 / 22 / 6 | 53 | 62.1 |
| q3 | qwen3.8:27b-mlx | the final code: q2 without the "best first" sentence, and a bracketed spelling remark is no word's meaning | 750 s, 44 | (not graded; its output is `…-stage3.md`) | | | 62.3 |

Stage 2's OK count falls from 18 to 15 for qwen only because first-use forms (which Stage 3 supplies) are CONV in its column. q2's two lines lost against q1 (35, 38) are
borderline and noise-sized (the same prompt gives different answers on different runs: about 3 lines in any count); both reviewers judged that no prompt or code change
since q1 can be shown to move a verdict, and that what is left is Stage 1's errors, the lexicon and the model's limit.

## For the author (decisions and scans these loops could not make)

- **The lexicon**, 26 of the 53 wrong words in the last graded run, unchanged since the first iteration: 13 passive verbs shown reflexive
  (`interlinear.candidates()` sets `voice = "reflx"` where the headword's own grammar says passive: nirīkṣyase, prāpyate, īḍyase, upalabhyase,
  vimucyante, badhyate, mucyate, dṛśyase, ucyase; the reviewers counted them apart; the author's pages mark dṛśyate both ways, so a ruling and a
  scan against the corrected interlinears are needed); and 13 wrong cuts or missing readings: cārye (ca + ārye), ayānti (āyānti), nānānāmabhir
  (nānā + nāman), prāpyā (prāpyeva), avaśyāyā (the compound), tvat (a bahuvrīhi member), apaśyann (a negated participle), vismayanīya (feminine), māyeva
  (mai + eva beats māyā + iva), puraskṛtya, yan; the title word `stotra` is read as staḥ + atra by `analyse` though the direct headword exists. Two
  general rules had new evidence: a sense that is wholly a bracketed remark must not be shown first (`aho`'s first sense is a spelling remark, so the
  model went to ahu "alas!"); and the frequency of a word, not only the number of its parts, should rank a sandhi cut.
- **The review model is off by default** (`--model-review` turns it on; `--rounds 0` skips Stage 3's revisions altogether). The numbers above are the case
  for it; whether the default stays is the author's call. A stronger reviewer than the 26B to 27B models tried here might do better; the gate would still
  hold back what it cannot verify.
- **Only Sanskrit ran against a real model in the loops** (the hymn; then, as the first real use, the whole Catuṣpariṣat Sūtra, 39 units, 28 minutes on the default model, into
  `meobtis-en`). Its first run showed three small defects, since fixed in code: the title of the text was translated outright instead of kept with its English in parentheses
  (a heading now stays as Stage 1 gave it, and the H1 title is written `source title (English)` when the draft lacks the source); the glossary's English noun "being" was
  replaced by `sattva` inside the participle ("sattva endowed"); and "a `āryasatya`" lacked the "an". The changes are in code shared with Pāḷi: a Pāḷi smoke run on
  `tests/samples/dn15-short.md` (204 s, default model) completed and read sensibly; a reviewed Pāḷi run is still to be made.
- Left alone, each small: a negation test that counts "un-" and "without"; a mend that fetches the draft's English for a word instead of dropping the grounded
  sentence; the honorific `ambā` for `amba` where the model wrote the stem (the checker now mends the English "mother").
- One hymn, one reference, model reviewers; two models; thinking off throughout (kavi's default). Because Stage 1's errors stand in Stage 3, the next gain is in Stage 1
  or in a stronger Stage 2 model, not in these stages' prompts.
