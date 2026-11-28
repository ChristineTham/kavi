# What the subagents said they could not do as asked

Each model call of this run is answered by a fresh subagent that sees that call's prompt and nothing else. Its last line may say what the prompt asked that
could not be done as asked. Those remarks are kept here as they came (they are the model's words, not checked).

## Stage 2, call 1 (units 0.1 to 37.1)

"One thing could not be done as asked: for three words the candidate list has no parse with the form the sentence requires, so "form" gives the true form and
"parse" is 1 (the only candidate offered) — `pratyayamayaṃ` (14.1, 14.2, 15.1: neuter nominative singular of pratyaya-maya, listed only as a verb form of
pratiyamayati), `agantuś` (23.2, 30.2: ablative singular of agantṛ, listed only as nominative of agantu) and `adṛśyamāna` (29.2: locative singular before ā-,
listed only as nominative/vocative). All 78 units (0.1 to 37.1) are answered, every listed word under its own number."

## Stage 1, call 1 (the whole text)

"The verse numbers after `||` (1.1 … 27.30) are not written, because the prompt requires every verse to end with a full stop and treats `||` as layout; the
asterisks on the chapter titles are kept."

## Stage 2, call 2 (units 37.2 to 77.1, with the chapter titles 0.4 to 0.8)

"All 85 units (37.2 to 77.1, with the five chapter titles 0.4 to 0.8) are answered, every listed word under its own number. One thing could not be done exactly
as asked: for some words no candidate has the form the sentence requires, so `form` gives the true form and `parse` gives the nearest candidate, or 0 where the
word is not in the dictionary.

- **Not in the dictionary (parse 0):** `chrotṛśrotavyakādi` (48.2), `kāṃścin` (53.2), `kaścic` (59.1).
- **No fitting candidate (nearest one given):**
  - `dhi` (37.2) is the particle hi.
  - `arthaḥ` (50.2) is artha, masculine nominative singular.
  - `punā` (53.1, 67.1) is the indeclinable punar.
  - `lakṣaṇāsaṃpravṛttau` (61.1) is lakṣaṇa + asaṃpravṛtti, feminine locative singular.
  - `asaha` (75.1, 75.2) is an indeclinable.
  - `rāgavat` (75.2) is the indeclinable "like passion".
  - `trilakṣaṇī` (76.1) is feminine nominative singular.
  - `ālaṃ` (77.1) is the indeclinable alam.
  - `vyākhyāne` (57.1): the noun is neuter, but the only neuter candidate is tagged a present participle, so the masculine noun candidate (10) is given.
- **Wrong cuts by the lexicon, glossed by what the sentence needs:** `akāśaṃ` (58.1, the text has na + ākāśaṃ, glossed "space") and `aikatve` (69.1, the text
  has na + ekatve, glossed "in oneness").
- **Glossary rule applied to a compound:** `sahabhāva` is glossed "being existent together" because rule 5 gives bhāva = existent also as a compound member;
  the natural sense is "co-existence". `asaṃbhava` (61.2) is likewise "no coming to be", where the sense is "impossibility"."

## Stage 2, call 3 (units 77.2 to 118.1)

"Three words have no candidate with the form the sentence requires, so each got parse 1 with the true form written in "form": `aprāpyā` in 86.1 (an absolutive,
aprāpya + eva), `prāpnute` in 85.2 (singular, listed only as dual) and `aprasiddhau` in 108.2 (feminine locative singular of aprasiddhi, listed only as a
masculine dual of aprasiddha)."

## Stage 2, call 4 (units 118.2 to 157.2)

"Seven words have no candidate with the form the sentence requires, so "form" states the required form and "parse" is the nearest candidate (1 in each case):
`kartuś` 122.2 (genitive singular of kartṛ), `eke` 123.2 (masculine nominative plural), `darśanādīni` 126.1 (accusative plural with vinā), `san` 120.1 (sat,
neuter accusative, in sandhi before na), `adahan` 139.1 (negated present participle, masculine nominative singular), `arthā` 157.2 (masculine nominative plural
of artha), `vedanādīni` / `vedanādibhya` (the lexicon cuts veda + nādin; glossed as vedanā + ādi, "feeling and so on")."

## Stage 2, call 5 (units 158.1 to 194.1, with the chapter titles 0.13 to 0.16)

"Seven words could not be given a candidate number as the prompt asks, because no listed candidate has the form the sentence requires. In each, "form" holds
the true form.

- **No candidates at all** (`parse` 0): `cen` (171.1, "if") and `trīṇy` (176.1, neuter nominative plural, "three").
- **Candidates listed but none fits** (`parse` is the nearest in-range candidate):
  - `tan` in 168.1, 169.1 and 194.1 is `tad`, neuter nominative singular; `parse` 4.
  - `eka` in 159.2 is `eke`, masculine nominative plural; `parse` 1.
  - `yan` in 178.2 is `yad`, neuter nominative singular, glossed "since"; `parse` 1.
  - `dhi` in 194.1 is `hi` after `-d`, indeclinable; `parse` 1.
  - `kṣīram` in 173.1 is neuter nominative singular; `parse` 1. `kṣīrād` in 173.2 is likewise given as neuter, where the one candidate has the case but says
    masculine.

Four glosses depart from a literal reading of rule 5, by sense:

- `anyathābhāva` (eight occurrences, including in `anyathābhāvadarśanāt`) is "becoming otherwise", not built on "existent".
- `dadhibhāvo` (173.2) is "state of curd".
- `abhāve` (186.1) is "in the non-existence", since it means the absence of intrinsic nature.
- `parabhāvasya` (186.2) is "of another existent", not "of extrinsic nature".

The file was written once and not re-parsed or re-counted afterwards; it has 77 units, 158.1 to 194.1 with the four chapter titles 0.13 to 0.16."

## Stage 2, call 6 (units 194.2 to 234.1)

"Some words could not be given a parse number that has exactly the form the sentence requires, because no candidate in the list has that form. In each case
`form` states the form the sentence requires and `parse` points at the nearest candidate:

- `ucchedaḥ` (194.2, 224.1): masculine nominative singular of uccheda; the list has only the stem `ucched` (parse 3).
- `tan` (207.1, 210.1): neuter nominative singular of tad; parse 4.
- `aṅkuraprabhṛtir` (211.1): masculine, agreeing with `saṃtāno`; the list has only a feminine (parse 1).
- `dharma` (222.1): locative singular, `dṛṣṭe dharme` before a vowel; the list has no locative (parse 1).
- `sarva` (228.1): masculine nominative plural, `sarve` before `eva`; the list has no plural (parse 1).
- `puṇyapāpakṛtāṃ` (228.2): genitive plural of `-kṛt`; the list has only a feminine accusative singular of `-kṛta` (parse 1).
- `tasmāc` (213.1): written "indeclinable", parse 1, but it is the pronoun's ablative agreeing with `cetaso`; the list has only the indeclinable.
- `cen` (195.1, 210.2, 234.1) and `tathaa` (218.1): not in the dictionary, so they have no candidates; I gave them parse 1 as a placeholder, since the schema
  requires an integer.

`karmavadhādayaḥ` (220.2) has the right case in its candidate, but the lexicon cuts it as karmavat + hādi; I glossed it as karma + vadha + ādi ("destruction of
action and so forth")."

## Stage 2, call 7 (units 234.2 to 275.1)

"For three words no listed candidate has the form the sentence requires, so `form` gives the form the sentence requires and `parse` the nearest candidate:
248.1 `anucchedam` (neuter nominative; the only candidate is masculine accusative), 260.2 `yan` (the pronoun yad, neuter nominative; only the participle `yat`
is listed) and 260.2 `nirudhaṃ` (for niruddhaṃ, neuter nominative past participle; only masculine accusatives are listed)."

## Stage 2, call 8 (units 275.2 to 316.1)

"Four words have no candidate with the form the sentence requires, so their `parse` number is only the nearest one: `cen` in 299.1 (no candidates at all;
parse 1), `ucchedo` in 294.1 and `ucchedaḥ` in 296.2 (no nominative singular of `uccheda`; parse 3), and `yan` in 309.2 (no relative pronoun; parse 1)."

## Stage 2, call 9 (units 316.2 to 356.1)

"Nine words had no candidate with the form the sentence requires, so each carries the true form in "form" and the nearest candidate's number in "parse":
`kathaṃcic`, `dhi` (three times), `svakāyadṛṣṭivat` (twice), `vimṛśasva`, `gandhā` (twice), `caturṇām` (twice), `catvāry`, `duravagāhatām`, and `trīṇy`, which
is not in the dictionary and has parse 0."

## Stage 2, call 10 (units 356.2 to 395.2)

"Three things could not be done exactly as the prompt asks. (1) Seven words have no candidate with the form the sentence requires (`pratibādhataḥ` twice, a
genitive present participle; `aparijñānaṃ`, `parijñāvan`, `catvāry`, `caturṇām`, `ājavaṃjavībhāva`, and `nirvāṇa` in 394.1, a locative before a vowel): for
these "form" gives the true form and "parse" the nearest candidate. (2) `kaścin` (twice) and `kaścij` have no candidates and carry parse 0. (3) Two glossary
terms are glossed by their sense where it is not the technical one: `abhāva` as "non-existence" where it means absence (360.2, 369.1, 370.1, 394.2;
"non-existent" elsewhere), and `nimitta` in `dharmādharmanimittaṃ` as "occasioned by", not "sign"."

## Stage 2, call 11 (units 396.1 to 436.2)

"Eight words had no candidate with the form the sentence requires, so "form" gives the required form and "parse" the nearest candidate: antādyāḥ (401.1) and
antādyā (418.2) (feminine nominative plural of anta + ādya; only antādi singulars offered), dhi (411.2, the particle hi; only dhī offered), tan (416.1, tad
neuter nominative), anye (418.1, read as locative singular with adhvani), te (420.2, genitive; only dative offered), ucchedaḥ (427.1, uccheda; only the root
noun ucched offered), dṛṣtir (429.1, not in the dictionary: parse 1 given, glossed "view")."

## Stage 2, call 12 (units 437.1 to 446.2)

"Two words have no candidate with the form the sentence requires, so their `parse` is 0 with the true form written in `form`: 446.2 word 4 `namasyāmi`
(singular, present, 1st person; the list offers only nominal forms of namasya/namasyā) and 445.1 word 5 `chāśvatādayaḥ` (not in the dictionary; given as
feminine, nominative, plural, compound of śāśvata + ādi)."

## Stage 3, call 6 (edit pass 1, sentences 0.1 to 93.2)

"Three edits given (17.1 `ceṣṭā` meaning, 60.1 `lakṣaṇasya` grammar, 75.1 `rāgasya` grammar). The Problem line on 37.2 asks for `dhi` (indeed) to be written as
a word of address; I gave no edit there, because the analysis cuts the word wrongly (it is `hi` after sandhi, and the translation's "for" already renders it).
The other Problem lines (11.1, 18.1, 19.1, 20.1, 36.2, 41.2, 61.2, 68.1, 71.1, 72.1, 78.1) got no edit either: the translation already agrees with the analysis
there."

## Stage 3, call 8 (edit pass 1, sentences 183.1 to 275.2)

"Six edits in five sentences (185.1, 188.1, 264.2, 275.1 twice, 275.2); the other sentences of 183.1 to 275.2 get none. Five listed Problem lines were left
without an edit, on purpose:

- **186.1** (`svabhāvasya` as subject): no natural mend exists while the glossary forbids 'non-existence' and 'absence' for `abhāva`.
- **194.1** (`dhi` as a word of address): the analysis is wrong; `dhi` is `hi` after sandhi, and the translation's 'For' is right.
- **267.1 and 269.1** (negation missing): the negation is in the joined sentence, as 'never' in the second half.
- **274.1 and 274.2** (`phalasya` as subject): the genitive is already written, as 'of primary cause and fruit'."

## Stage 3, call 10 (edit pass 1, sentences 371.1 to 446.2)

"The answer is `{"edits": []}`: I found no sentence of 371.1 to 446.2 (24.31 to 27.30) that disagrees with its analysis, so the nine Problem lines are left
unanswered, each judged a false alarm:

- **389.1, 394.1, 411.2 (word of address):** `ājavaṃjavībhāva`, `nirvāṇa` and `dhi` are sandhi forms (a nominative with its visarga dropped, the locative
  `nirvāṇe` before a vowel, `hi` after `-d`), not vocatives. The translation's reading stays, although rule 3 lists all three for backticks.
- **373.2, 394.2, 409.1 (genitive as subject):** the genitive is not the subject in 373.2 and 409.1; in 394.2 "the two are non-existent in one place, like
  light and darkness" says what `tayor abhāvo` says and keeps the glossary's "non-existent".
- **439.2, 440.2 (nominative with no verb):** `skandhāḥ` is the subject of `utpadyeran` in the line before, and the translation has it so.
- **446.2 (source word left):** "Gautama" is the name.

Three places where I left the translation against the letter of the analysis or glossary:

- **405.2, 406.1:** `gati` is "destination", not the glossary's "going". The sense here is the place of rebirth, and "goes to a going" / "settles into a
  going" would not be natural English. No Problem line flags it.
- **426.2:** `amṛtaḥ` is "one who has not died", not the glossary's "deathless". The analysis's own division (na + mṛta, past participle) supports the
  translation.
- **435.1:** `kiṃcid` has no English of its own. The analysis's nominative "something" does not fit the sentence, and the goal is already carried by "to
  somewhere"."

## Stage 3, call 12 (edit pass 2, 14 sentences of 0.1 to 93.2)

"The reply holds one edit, for 17.1 (`ceṣṭā`, meaning: "movement" in place of "exertion", written once so the repeated-word check that put the earlier edit
back is not tripped). The other thirteen listed sentences (11.1, 18.1, 19.1, 20.1, 36.2, 37.2, 41.2, 61.2, 68.1, 71.1, 72.1, 75.1, 78.1) get no edit, because
their analysis does not show the fault the Problem line names:

- **11.1, 18.1, 19.1, 20.1, 68.1, 71.1, 72.1:** the genitive is already written as "of …" with its noun.
- **61.2, 75.1, 78.1:** the genitive is turned into a clause ("is not possible", "is not established", "have") with the same sense.
- **36.2:** the negation stands in the joined sentence 36.1.
- **37.2:** `dhi` is `hi` after sandhi, not a word of address, and the sentence has "for".
- **41.2:** `draṣṭavyādīni` is correctly "what is to be seen and so on"."

## Stage 3, call 13 (edit pass 2, 21 sentences of 94.1 to 182.2)

"Three edits given, for 148.1, 148.2 and 169.1 (the three sentences with a put-back note); the other 18 listed sentences got no edit because, by my reading,
each already agrees with its analysis and its Problem line does not show a real fault."

## Stage 3, call 14 (edit pass 2, 9 sentences of 183.1 to 275.2)

"Of the nine sentences listed, only 264.2, 275.1 and 275.2 got edits (four edits; 275.1 has two); the other six got none because the analysis shows no fault
in them: 186.1 ("When intrinsic nature is non-existent" is the only natural English for `svabhāvasya abhāve` under the glossary's "non-existent"), 194.1
(`dhi` is the particle `hi` after `yad`, not a vocative of `dhī`, and the sentence already has "For"), 267.1 and 269.1 (the negation is in the joined sentence
as "never" in 267.2 and 269.2, which are not on the list), 274.1 and 274.2 (`phalasya` is already rendered as a genitive in "of primary cause and fruit")."

## Stage 3, call 15 (edit pass 2, 18 sentences of 276.1 to 370.2)

"The answer is `{"edits": []}`: none of the 18 listed sentences has a fault the analysis really shows.

- **Genitive "written as the subject"** (277.1, 293.1, 294.1, 294.2, 295.1, 296.1, 341.2, 344.2, 348.1, 360.2, 364.1, 370.1): each sentence already renders
  the genitive as "for …", "of …" or a possessive, or says the same thing as its analysis in other words.
- **Lost negation** (285.2): the `na vidyate` is rendered in the joined 285.1 ("is found neither … nor").
- **Word of address** (320.1, 339.1, 340.1, 367.2): `dhi` is the sandhi form of `hi` and `parijñāvan` is `parijñā` + `-vat`; neither is a vocative, and the
  sentences already have "For" and "like full understanding".
- **303.1**: "It follows that" carries the sense of `upapadyate` here, so I gave no second mend.

One thing seen in the prompt, outside what this call asks: two `Translation:` lines carry the next line's clause as well as their own, so the page may show
those clauses twice. I could not check how the page is assembled.
- 370.1 ends with "and when there is no Dharma and no Saṃgha, how will there be a Buddha?", which 370.2 also has.
- 321.2 ends with "The attractive, the unattractive and distortions are not found intrinsically;", which 322.1 also has."
