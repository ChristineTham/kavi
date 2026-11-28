# The rerun after the author's notes, read (2026-11-22, 22:10)

My own reading, no reviewer. The run: `run/` (all three stages on `qwen3.8:27b-mlx`, frozen code, 21:16 to 22:06, 2,993 s on a quiet machine: Stage 1 893 s, Stage 2 530 s, Stage 3 1,557 s with its copy and judge calls).
It differs from the final run (`../final-qwen/run`, the delivered pages) in two inputs: six glossary lines, and 8.1 emended in a copy of the source (`source/EMENDATION.md`). Stage 1 is a new draw: 3 of 21 final lines are the same.

## What was asked for

| | the delivered page | this rerun |
| :--- | :--- | :--- |
| 6.1, the six predicates | … characterised by emptiness — not arisen, not ceasing, without stain, not pure, not diminished, not complete. | … have emptiness as their `lakṣaṇa` (characteristic): they are `anutpanna` (unarisen), `aniruddha` (unceased), `amala` (unstained), not `vimala` (pure), not `ūna` (deficient), not `paripūrṇa` (complete). |
| 6.1, lines 2 and 3 | 🆎(na+utpanna) … "unborn \| unobstructed \| stainless \| not \| stainless \| not \| deficient \| not \| full" | the same line 2 (na+utpanna, as on the author's tab); "unarisen \| unceased \| unstained \| not \| pure \| not \| deficient \| not \| complete" |
| 8.1 | For the bodhisattva, relying on the prajñāpāramitā, one abides with no obstruction of `citta` (mind). (lines 1 to 3: the printed `cittāvaraṇaḥ`, no negation) | And the bodhisattva, relying on the prajñāpāramitā, dwells with no mental hindrance. (line 1 `bodhisattvaśca … viharaty acittāvaraṇaḥ`; line 2 🚹⨀①🆎(na+citta+āvaraṇa); line 3 "without hindrance of mind") |
| "looked out" (3.1) | looked out | **looked back** (worse; Stage 3 proposed "examined" twice and its judge put it back) |

"hindrance" for `āvaraṇa` is the model's word: there is no glossary line for it, and the glossary gives "hindrance" to `nīvaraṇa`.

## What else changed, because Stage 1 is a new draw

- Better: 8.3 "established in the three times" (the delivered page: "three vehicles"); `Ārya` kept (the delivered page: "The noble"); 8.2 "he is fearless, having gone beyond distortion, and is in final extinguishment".
- Worse: 3.1 and 3.2 (below); 9.1 and 9.2 (below); 4.2 "From rūpa, śūnyatā is not separate"; 6.3 "no tangibility"; the title "in brief outline".

## Two faults that are Stage 3's, not the model's free translation

1. **Four sentences were written anew although Stage 1 had them (3.2, 9.1, 9.2, 10.1).** The copy call's reply gave all 21 sentences correctly and then went on arguing with itself ("Wait, I need to check 9.2. …") until its limit, twice. Lines of
   that argument that begin with a sentence number ("9.1 ends with …", "9.2 is …") were read as copies, were refused because they are not Stage 1's words, and the four sentences were taken as missing from the free translation
   (`stage3.baselines.txt` has 17). Stage 3 then wrote them from the analysis, and a written sentence is not judged:
   - 9.1: Stage 1 "… that soothes all dissatisfaction, true and not false, the incantation spoken in the perfection of wisdom." became "… having the pacifying of all dissatisfaction, being `satya` (truth), free from falsity, …" (Stage 2's
     glosses strung together; worse than Stage 1's own sentence);
   - 9.2: Stage 1's "gone beyond", "gone completely beyond" became Stage 2's "gone to the other shore", "fully gone to the other shore";
   - 3.2: written as "There are five `skandha` (collections), and he sees them as …" (present tense), while 3.1 kept Stage 1's first half.
2. **A sentence of Stage 1 that renders two numbered sentences came apart.** Stage 1: "…, looked back and saw that the five collections are empty of intrinsic nature." 3.1 kept "… looked back and saw that"; 3.2 was replaced; the page reads
   "… looked back and saw that There are five collections, and he sees them as empty of intrinsic nature." The mend of 3.1 to "… examined." was proposed twice and put back by the judge (it "says less" than a 3.1 that still held "saw that").

In the final run the copy reply was clean and Stage 1 had 3.1 and 3.2 as two sentences, so neither fault showed. **On this draw Stage 3 made 9.1 and the pair 3.1/3.2 worse than Stage 1's own text, which the author's rule forbids.**

## By the count used before (my grades)

19 of 21 sentences pass (failing: 3.1, not a sentence, "looked back"; 9.1, the cause lost and unnatural), the same number as the delivered page (19; failing 8.1 by the printed text and 8.3), with different faults. The rerun has what was
asked for and two errors of the delivered page mended by chance of the draw; the delivered page reads soundly in every sentence. Neither replaces the other as it stands.

## Form and warnings

Front matter the source's; every unit present; no placeholder or mark left. Warnings: the title's source words (by design); "particle not rendered: sma" in 3.1 and 3.2 (3.2's "sees" is indeed present tense; 3.1's is a false alarm).

## Stage 3 again on this draw, with the two faults mended (2026-11-23, `run-stage3-mended/`)

Stage 3 alone (design D6, iteration 6: `../stage3/gemma-26b/D6/i6/changes.md`) on the same Stage 1 and Stage 2, 06:40 to 07:04, 1,470 s. My own reading; no reviewer.

- **The copy:** 21 of 21 sentences have Stage 1's own words; nothing is missing and nothing was written anew.
- **3.1 and 3.2** (one sentence of Stage 1) were decided as one: the edit of 3.2 for the nominative kept the join, and the judge, given the pair, kept it. The page: "Ārya Avalokiteśvara bodhisattva, practising the practice of the profound
  `prajñāpāramitā` (perfection of wisdom), looked back and saw that there are five `skandha` (collections), and he saw them `śūnya` (empty) of `svabhāva` (intrinsic nature)."
- **9.1 and 9.2** are Stage 1's own again: "… that soothes all dissatisfaction, true and not false, the incantation spoken in the prajñāpāramitā. It is thus—. `gate` (gone), `gate` (gone), `pāragate` (gone beyond), `pārasaṃgate` (gone
  completely beyond), `bodhi` (awakening). Hail!" The edit that pasted Stage 2's "gone to the other shore" was put back, twice.
- 6.1 and 8.1 as in the rerun (the six terms; `acittāvaraṇaḥ`). 20 of 21 sentences are Stage 1's unchanged; no sentence is worse than Stage 1's.

**Still wrong or weak, all from this draw's Stage 1:** 3.1 "looked back" (the author: "observed" or "discerned"; Stage 2 has "examines"; no edit was proposed this time); 9.1 "true and not false" (the text gives the cause: true because not
false); "It is thus—."; 8.1 "hindrance" (the author's tab: "obscurations"; the glossary gives "hindrance" to `nīvaraṇa` and has no line for `āvaraṇa`); 6.3 "no tangibility"; the title's "in brief outline"; 4.2 "From rūpa, śūnyatā is not separate".

**Against the delivered page** (the final run): this page has the six Sanskrit terms in 6.1, 8.1 with its analysis and the bodhisattva as subject, 8.3's "three times", and `Ārya`; the delivered page has the better 9.1 ("true because it is
not false"), "Namely:" before the mantra, "tangibles", and "looked out" where this has "looked back". By the count used before, with "looked out" and "looked back" both counted as faults at the author's note: 19 of 21 here (3.1, 9.1) and 18
of 21 there (3.1, 8.1's subject, 8.3).
