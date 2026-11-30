# Judging two translations of the Mūlamadhyamakakārikā, verse by verse

You are one of seven judges, each with a group of chapters of Nāgārjuna's *Mūlamadhyamakakārikā* (Ye Shaoyong's edition, 2011). You read Sanskrit.
Your verses follow this brief in the same file; your output file is named at the end of the brief. Read nothing else and write nothing else; run no
command.

For each verse you are given the Sanskrit (its two half-verses, separated by `|`) and two English translations, **A** and **B**, each in two lines
(separated by `/`), one line to a half-verse. The labels are drawn at random for each verse: A in one verse and A in the next need not be the same
translator. Do not try to work out who wrote which; judge each verse on its own.

In the Sanskrit a circumflex marks a vowel in which two words have met: `nâpi` is na api, `itîme` iti ime, `naîva` na eva, `nôtpadyate` na utpadyate.

## How to judge (the rubric of the person whose texts these are)

Grade each translation of each verse on three things:

1. **accuracy**: faithful to the Sanskrit, in agreement with its grammar (who does what to whom, case, number, tense, mood, negation, which clause a
   word belongs to), nothing dropped (every word, the particles too, answers to something) and nothing invented (no explanation or emphasis that
   answers to no word). Where the Sanskrit allows two construals, either is accurate; prefer neither for that alone.
2. **comprehensibility**: understood on first reading as English, natural idiomatic English; no calque, no stacked glosses, no stray Sanskrit word
   left untranslated (the terms in the house form below are not stray).
3. **conventions**: the house rules below.

A translation **passes** a verse when it passes all three. Then compare the two on each of accuracy and comprehensibility (`A`, `B` or `same`), and
say which is the better translation of the verse overall (`A`, `B` or `same`): accuracy weighs most; comprehensibility decides between two equally
accurate lines. `same` means no difference that matters, not "both are good".

## The house rules (conventions)

- Terms kept in Sanskrit, written in backticks with the English in parentheses at their first occurrence in each chapter and in backticks alone after
  that: śūnyatā (emptiness), svabhāva (intrinsic nature), parabhāva (extrinsic nature), dharma (by context: phenomenon, teaching, merit), pratītyasamutpāda
  (contingent coarising), nirvāṇa (extinguishment), saṃsāra (cycle of rebirth), tathāgata (thus-gone one), skandha (collection), dhātu (component),
  āyatana (sense base), karman (action), kleśa (defilement), saṃskṛta (constructed), asaṃskṛta (unconstructed), saṃskāra (mental construction), prapañca
  (proliferation), saṃvṛti (convention), paramārtha (ultimate), āryasatya (realisation), upādāna (fuel), prajñapti (designation), vyavahāra (convention),
  tattva (reality), dṛṣṭi (view), vijñāna (consciousness), nāmarūpa (phenomenal objects), avidyā (ignorance), tṛṣṇā (craving), bhava (existence), jāti
  (birth), jarāmaraṇa (ageing and death), duḥkha (suffering), prajñā (wisdom). A verse is not marked down for which occurrence carries the gloss: you see
  one verse at a time.
- Every other word in plain English, always the same word: pratyaya cause, hetu primary cause, ālambana / ārambaṇa objective support, anantara immediate
  antecedent, adhipati dominant cause, bhāva existent, abhāva non-existent, utpāda arising, nirodha cessation, saṃbhava coming to be, vibhava passing
  away, gati going, gantṛ goer, gamana motion, gata gone, agata not gone, gamyamāna being gone, kartṛ / kāraka agent, phala fruit, indhana firewood, agni
  fire, nitya permanent, śāśvata eternal, uccheda annihilation, antavat finite, ananta infinite, bandhana bondage, mokṣa release, viparyāsa / viparyaya
  distortion, ātman self, ārya liberated, buddha Buddha, upādāya taking up. Verbs: yujyate "is fitting", upapadyate "is possible", vidyate "is found",
  prasajyate "follows", sidhyati "is established", saṃbhavati "comes to be", gamyate "is traversed". Titles: the Bhagavān, the Teacher, the Conqueror.
- Never "enlightenment", "noble" (for ārya), "aggregate", "condition" (for pratyaya), "clinging" (for upādāna), "perception" (for saṃjñā), "element"
  (for dhātu). Australian spelling.

## Your output

One JSON file and nothing else (no code fence in it), a list with one entry for every verse of your file, in order:

```
[{"verse": "1.1",
  "A": {"accuracy": "pass", "comprehensibility": "pass", "conventions": "pass", "fault": ""},
  "B": {"accuracy": "fail", "comprehensibility": "pass", "conventions": "pass", "fault": "what is wrong, in one sentence"},
  "accuracy": "A", "comprehensibility": "same", "overall": "A",
  "why": "one sentence: what makes the difference, or 'no difference that matters'"}]
```

- `fault` is empty when all three pass; otherwise one sentence naming the word of the Sanskrit or the English that fails.
- Be strict and even-handed: the same fault counts the same in A and in B.
- Work through every verse of your file; do not stop early and do not ask questions.

Your output file: `/Users/christie/Repositories/Pali/kavi/docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25/final/judge/judge-1.json`


---

# Your verses

## The benediction

### 0.1
Sanskrit: anirodham anutpādam anucchedam aśāśvatam | anekārtham anānārtham anāgamam anirgamam
A: Without cessation, without arising, without annihilation, not eternal, / not one thing, not different things, without coming, without going —
B: Without cessation and without arising, without annihilation and not eternal, / not one thing and not diverse things, without coming and without going out:

### 0.2
Sanskrit: yaḥ pratītyasamutpādaṃ prapañcopaśamaṃ śivam | deśayāmāsa saṃbuddhas taṃ vande vadatāṃ varam
A: He who taught `pratītyasamutpāda` (contingent coarising), the auspicious calming of `prapañca` (proliferation), / the fully awakened one: him I honour, the best of speakers.
B: The fully awakened one who taught `pratītyasamutpāda` (contingent coarising), the auspicious calming of `prapañca` (proliferation), / him I honour, the best of speakers.

## Chapter 1

### 1.1
Sanskrit: na svato nâpi parato na dvābhyāṃ nâpy ahetutaḥ | utpannā jātu vidyante bhāvāḥ kvacana kecana
A: Neither from themselves nor even from another, neither from both nor even without a primary cause, / are any existents whatever ever found arisen anywhere.
B: Not from itself, not from another, not from both, nor from no primary cause: / existents, anywhere, of any kind, are never found to have arisen.

### 1.2
Sanskrit: na hi svabhāvo bhāvānāṃ pratyayādiṣu vidyate | avidyamāne svabhāve parabhāvo na vidyate
A: For the `svabhāva` (intrinsic nature) of existents is not found in the causes and so on; / when `svabhāva` is not found, `parabhāva` (extrinsic nature) is not found.
B: For the `svabhāva` (intrinsic nature) of existents is not found in the causes and so on; / when `svabhāva` is not found, `parabhāva` (extrinsic nature) is not found.

### 1.3
Sanskrit: catvāraḥ pratyayā hetur ārambaṇam anantaram | tathaîvâdhipateyaṃ ca pratyayo nâsti pañcamaḥ
A: Four are the causes: the primary cause, the objective support, the immediate antecedent, / and likewise the dominant cause; there is no fifth cause.
B: There are four causes: the primary cause, the objective support, the immediate antecedent, / and likewise indeed the dominant cause; there is no fifth cause.

### 1.4
Sanskrit: kriyā na pratyayavatī nâpratyayavatī kriyā | pratyayā nâkriyāvantaḥ kriyāvantaś ca santy uta
A: Activity does not possess causes, nor is activity without causes; / causes are not without activity, nor again are they possessed of activity.
B: Activity does not possess causes, nor is activity without causes; / causes are not without activity, nor indeed are they with activity.

### 1.5
Sanskrit: utpadyate pratītyêmān itîme pratyayāḥ kila | yāvan nôtpadyata ime tāvan nâpratyayāḥ katham
A: 'It arises in dependence on these' — so these are causes, it is said; / as long as it does not arise, how, for so long, are these not non-causes?
B: 'Contingent on these it arises', and so these, it is said, are the causes; / as long as it does not arise, how are these not non-causes for so long?

### 1.6
Sanskrit: naîvâsato naîva sataḥ pratyayo ’rthasya yujyate | asataḥ pratyayaḥ kasya sataś ca pratyayena kim
A: Neither of a non-existent nor of an existent thing is a cause fitting; / of a non-existent, a cause of what? and of an existent, what is the use of a cause?
B: A cause is not fitting at all for a thing that does not exist, nor indeed for one that exists: / of what that does not exist is it the cause, and for what exists, what is the use of a cause?

### 1.7
Sanskrit: na san nâsan na sadasan dharmo nirvartate yadā | kathaṃ nirvartako hetur evaṃ sati hi yujyate
A: When neither an existent, nor a non-existent, nor a both existent and non-existent `dharma` (phenomenon) is produced, / how, this being so, is a productive primary cause fitting?
B: When no `dharma` (phenomenon) is brought forth, whether existing, not existing, or both existing and not existing, / how indeed, this being so, is a primary cause that brings it forth fitting?

### 1.8
Sanskrit: anārambaṇa evâyaṃ san dharma upadiśyate | athânārambaṇe dharme kuta ārambaṇaṃ punaḥ
A: This existent `dharma` is taught as simply without objective support; / now, when a `dharma` is without objective support, whence, again, an objective support?
B: This existing `dharma` is taught as indeed without an objective support; / now, when a `dharma` is without an objective support, whence again an objective support?

### 1.9
Sanskrit: anutpanneṣu dharmeṣu nirodho nôpapadyate | nânantaram ato yuktaṃ niruddhe pratyayaś ca kaḥ
A: When `dharmas` are unarisen, cessation is not possible; / hence the immediate antecedent is not fitting; and when something has ceased, what is the cause?
B: When `dharmas` have not arisen, cessation is not possible; / therefore the immediate antecedent is not fitting; and when it has ceased, what cause is there?

### 1.10
Sanskrit: bhāvānāṃ niḥsvabhāvānāṃ na sattā vidyate yataḥ | satîdam asmin bhavatîty etan naîvôpapadyate
A: Since the existence of existents without `svabhāva` is not found, / 'when this is, that comes to be' — this is not possible at all.
B: Since the existence of existents that are without `svabhāva` is not found, / 'when this exists, that comes to be' is not possible at all.

### 1.11
Sanskrit: na ca vyastasamasteṣu pratyayeṣv asti tat phalam | pratyayebhyaḥ kathaṃ tac ca bhaven na pratyayeṣu yat
A: And that fruit does not exist in the causes, separately or together; / and how could that which is not in the causes come to be from the causes?
B: And that fruit is not in the causes, whether separate or combined; / and how could what is not in the causes come from the causes?

### 1.12
Sanskrit: athâsad api tat tebhyaḥ pratyayebhyaḥ pravartate | phalam apratyayebhyo ’pi kasmān nâbhipravartate
A: Now if that, even though not existing, proceeds from those causes, / why does the fruit not proceed even from non-causes?
B: Now if that, though non-existent, comes forth from those causes, / why does the fruit not come forth from non-causes as well?

### 1.13
Sanskrit: phalaṃ ca pratyayamayaṃ pratyayāś câsvayaṃmayāḥ | phalam asvamayebhyo yat tat pratyayamayaṃ katham
A: And the fruit is made of the causes, and the causes are not made of themselves; / how is that fruit which is from things not made of themselves made of the causes?
B: And the fruit is made of causes, and the causes are not made of themselves; / how is that fruit, which comes from what is not made of itself, made of causes?

### 1.14
Sanskrit: tasmān na pratyayamayaṃ nâpratyayamayaṃ phalam | saṃvidyate phalābhāvāt pratyayāpratyayāḥ kutaḥ
A: Therefore neither a fruit made of the causes nor one made of non-causes / is found; because the fruit is non-existent, whence causes and non-causes?
B: Therefore no fruit is found, whether made of causes or made of non-causes; / since the fruit is non-existent, whence causes and non-causes?

## Chapter 2

### 2.1
Sanskrit: gataṃ na gamyate tāvad agataṃ naîva gamyate | gatāgatavinirmuktaṃ gamyamānaṃ na gamyate
A: To begin with, the gone is not traversed; the not gone is not traversed at all; / the being gone, apart from the gone and the not gone, is not traversed.
B: The gone is not traversed, first of all; the not gone is not traversed at all; / the being gone, free of the gone and the not gone, is not traversed.

### 2.2
Sanskrit: ceṣṭā yatra gatis tatra gamyamāne ca sā yataḥ | na gate nâgate ceṣṭā gamyamāne gatis tataḥ
A: Where there is movement, there is going; and since it is in the being gone, / and movement is not in the gone, not in the not gone, therefore going is in the being gone.
B: Where there is movement there is going; and since that movement is in the being gone, / not in the gone nor in the not gone, going is therefore in the being gone.

### 2.3
Sanskrit: gamyamānasya gamanaṃ kathaṃ nāmôpapatsyate | gamyamānaṃ vigamanaṃ yadā naîvôpapadyate
A: How indeed will the motion of the being gone be possible, / when a being gone without motion is not possible at all?
B: How indeed will motion of the being gone be possible, / when a being gone without motion is not possible at all?

### 2.4
Sanskrit: gamyamānasya gamanaṃ yasya tasya prasajyate | ṛte gater gamyamānaṃ gamyamānaṃ hi gamyate
A: For him for whom there is motion of the being gone, it follows / that the being gone is without going, for the being gone is traversed.
B: For whom there is the motion of the being gone, for him it follows / that the being gone is without going; for the being gone is traversed.

### 2.5
Sanskrit: gamyamānasya gamane prasaktaṃ gamanadvayam | yena tad gamyamānaṃ ca yac câtra gamanaṃ punaḥ
A: When the being gone has motion, a pair of motions follows: / that by which it is the being gone, and, moreover, that which is the motion here.
B: If there is motion of the being gone, a pair of motions follows: / that by which it is the being gone, and again the motion that is in it.

### 2.6
Sanskrit: dvau gantārau prasajyete prasakte gamanadvaye | gantāraṃ hi tiraskṛtya gamanaṃ nôpapadyate
A: When a pair of motions follows, two goers follow; / for, setting aside the goer, motion is not possible.
B: When a pair of motions follows, two goers follow, / for motion is not possible when the goer is set aside.

### 2.7
Sanskrit: gantāraṃ cet tiraskṛtya gamanaṃ nôpapadyate | gamane ’sati gantâtha kuta eva bhaviṣyati
A: If, setting aside the goer, motion is not possible, / then, when there is no motion, whence indeed will a goer be?
B: If motion is not possible when the goer is set aside, / then, when there is no motion, whence indeed will there be a goer?

### 2.8
Sanskrit: gantā na gacchate tāvad agantā naîva gacchati | anyo gantur agantuś ca kas tṛtīyo ’tha gacchati
A: The goer does not go, first of all; the non-goer does not go at all; / then what third, other than the goer and the non-goer, goes?
B: To begin with, a goer does not go; a non-goer does not go at all; / and what third one, other than a goer and a non-goer, then goes?

### 2.9
Sanskrit: gantā tāvad gacchatîti katham evôpapatsyate | gamanena vinā gantā yadā naîvôpapadyate
A: To begin with, how indeed will 'a goer goes' be possible, / when a goer without motion is not possible at all?
B: 'The goer, first of all, goes' — how indeed will that be possible, / when a goer without motion is not possible at all?

### 2.10
Sanskrit: pakṣo gantā gacchatîti yasya tasya prasajyate | gamanena vinā gantā gantur gamanam icchataḥ
A: For him whose thesis is 'a goer goes', it follows / that there is a goer without motion, since he wants motion for a goer.
B: For whom the position is 'the goer goes', for him it follows / that there is a goer without motion, for the one who wants the motion of the goer.

### 2.11
Sanskrit: gamane dve prasajyete gantā yady uta gacchati | gantêti câjyate yena gantā san yac ca gacchati
A: If a goer indeed goes, two motions follow: / that by which he is made manifest as 'goer', and that which he goes, being a goer.
B: If indeed the goer goes, two motions follow: / that by which he is made manifest as 'goer', and that which, being a goer, he goes.

### 2.12
Sanskrit: gate nârabhyate gantuṃ gantuṃ nârabhyate ’gate | nârabhyate gamyamāne gantum ārabhyate kuha
A: One does not begin to go in the gone; one does not begin to go in the not gone; / one does not begin in the being gone. Where does one begin to go?
B: In the gone, one does not begin to go; one does not begin to go in the not gone; / one does not begin in the being gone; where does one begin to go?

### 2.13
Sanskrit: prāg asti gamanārambhād gamyamānaṃ na no gatam | yatrârabhyeta gamanam agate gamanaṃ kutaḥ
A: Before the beginning of motion there is neither a being gone nor a gone / where motion might be begun; in the not gone, whence motion?
B: Before the beginning of motion there is neither a being gone nor a gone, / where motion might be begun; and in the not gone, whence motion?

### 2.14
Sanskrit: gataṃ kiṃ gamyamānaṃ kim agataṃ kiṃ vikalpyate | adṛśyamāna ārambhe gamanasyaîva sarvathā
A: What is imagined as gone, what as being gone, what as not gone, / when a beginning of motion is indeed not seen in any way?
B: What gone, what being gone, what not gone is conceived, / when the very beginning of motion is in no way seen?

### 2.15
Sanskrit: gantā na tiṣṭhate tāvad agantā naîva tiṣṭhati | anyo gantur agantuś ca kas tṛtīyo ’tha tiṣṭhati
A: To begin with, a goer does not stand still; a non-goer does not stand still at all; / and what third one, other than a goer and a non-goer, then stands still?
B: The goer does not stand still, first of all; the non-goer does not stand still at all; / then what third, other than the goer and the non-goer, stands still?

### 2.16
Sanskrit: gantā tāvat tiṣṭhatîti katham evôpapatsyate | gamanena vinā gantā yadā naîvôpapadyate
A: To begin with, how indeed will 'a goer stands still' be possible, / when a goer without motion is not possible at all?
B: 'The goer, first of all, stands still' — how indeed will that be possible, / when a goer without motion is not possible at all?

### 2.17
Sanskrit: na tiṣṭhate gamyamānān na gatān nâgatād api | gamanaṃ saṃpravṛttiś ca nivṛttiś ca gateḥ samā
A: One does not stand still from the being gone, nor from the gone, nor even from the not gone; / the commencing and the ceasing of motion are the same as going.
B: One does not come to a stand from the being gone, nor from the gone, nor even from the not gone; / the starting and the stopping of motion are the same as going.

### 2.18
Sanskrit: yad eva gamanaṃ gantā sa evêti na yujyate | anya eva punar gantā gater iti na yujyate
A: 'The goer is the very same as the motion' — that is not fitting; / 'the goer, again, is quite other than the going' — that is not fitting.
B: 'The goer is the very same as the motion': this is not fitting; / 'the goer is indeed other than the going': this again is not fitting.

### 2.19
Sanskrit: yad eva gamanaṃ gantā sa eva hi bhaved yadi | ekībhāvaḥ prasajyeta kartuḥ karmaṇa eva ca
A: If the goer were the very same as the motion, / oneness of the agent and of the `karman` (action) would follow.
B: For if the goer were the very same as the motion, / it would follow that agent and `karman` (action) are indeed one.

### 2.20
Sanskrit: anya eva punar gantā gater yadi vikalpyate | gamanaṃ syād ṛte gantur gantā syād gamanād ṛte
A: If, again, the goer is conceived as quite other than the going, / there would be motion without a goer, and a goer without motion.
B: If, again, the goer is imagined as indeed other than the going, / there would be motion without a goer and a goer without motion.

### 2.21
Sanskrit: ekībhāvena vā siddhir nānābhāvena vā yayoḥ | na vidyate tayoḥ siddhiḥ kathaṃ nu khalu vidyate
A: Of which two the establishment, whether by oneness or by difference, / is not found — how indeed is the establishment of those two found?
B: The two whose establishment is found neither as one nor as different: / how, indeed, is the establishment of those two found?

### 2.22
Sanskrit: gatyā yayâjyate gantā gatiṃ tāṃ sa na gacchati | yasmān na gatipūrvo ’sti kaścit kiṃcid dhi gacchati
A: The going by which a goer is made manifest: that going he does not go, / since he does not exist before the going; for someone goes somewhere.
B: The going by which the goer is made manifest, that going he does not go, / since there is no one before the going; for someone goes somewhere.

### 2.23
Sanskrit: gatyā yayâjyate gantā tato ’nyāṃ sa na gacchati | gatī dve nôpapadyete yasmād ekatra gantari
A: He does not go a going other than that by which the goer is made manifest, / since two goings are not possible in a single goer.
B: The going by which the goer is made manifest, other than that he does not go, / since two goings are not possible in one goer.

### 2.24
Sanskrit: sadbhūto gamanaṃ gantā triprakāraṃ na gacchati | nâsadbhūto ’pi gamanaṃ triprakāraṃ sa gacchati
A: A really existing goer does not go the motion of three kinds; / nor does he, when not really existing, go the motion of three kinds.
B: A real goer does not go a threefold motion; / nor does an unreal one go a threefold motion.

### 2.25
Sanskrit: gamanaṃ sadasadbhūtaḥ triprakāraṃ na gacchati | tasmād gatiś ca gantā ca gantavyaṃ ca na vidyate
A: One both real and unreal does not go a threefold motion; / therefore going, goer and what is to be traversed are not found.
B: One who both really exists and does not really exist does not go the motion of three kinds; / therefore going, goer and what is to be traversed are not found.

## Chapter 3

### 3.1
Sanskrit: darśanaṃ śravaṇaṃ ghrāṇaṃ rasanaṃ sparśanaṃ manaḥ | indriyāṇi ṣaḍ eteṣāṃ draṣṭavyādīni gocaraḥ
A: Seeing, hearing, smelling, tasting, touching and mind / are the six faculties; the range of these is what is to be seen and so on.
B: Seeing, hearing, smelling, tasting, touching and the mind / are the six faculties; their field is what is to be seen and so on.

### 3.2
Sanskrit: svam ātmānaṃ darśanaṃ hi tat tam eva na paśyati | na paśyati yad ātmānaṃ kathaṃ drakṣyati tat parān
A: For that seeing does not see that very self of its own; / how will what does not see itself see others?
B: For that seeing does not see its very own self; / since it does not see itself, how then will it see others?

### 3.3
Sanskrit: na paryāpto ’gnidṛṣṭānto darśanasya prasiddhaye | sadarśanaḥ sa pratyukto gamyamānagatāgataiḥ
A: The example of fire is not adequate for establishing seeing; / together with seeing, it has been answered by the being gone, the gone and the not gone.
B: The example of fire is not adequate for establishing seeing; / together with seeing, it has been refuted by the being gone, the gone and the not gone.

### 3.4
Sanskrit: nâpaśyamānaṃ bhavati yadā kiṃcana darśanam | darśanaṃ paśyatîty evaṃ katham etat tu yujyate
A: When there is no seeing whatever that is not seeing, / how then is this fitting: "seeing sees"?
B: When there is no seeing whatever that is not seeing, / how, though, is this fitting: 'seeing sees'?

### 3.5
Sanskrit: paśyate darśanaṃ naîva naîva paśyaty adarśanam | vyākhyāto darśanenaîva draṣṭā câpy avagamyatām
A: Seeing does not see at all; non-seeing does not see at all; / and it should be understood that the seer too is explained by seeing itself.
B: Seeing does not see at all, nor does non-seeing see at all; / and let the seer too be understood as explained by seeing itself.

### 3.6
Sanskrit: draṣṭā nâsty atiraskṛtya tiraskṛtya ca darśanam | draṣṭavyaṃ darśanaṃ caîva draṣṭary asati te kutaḥ
A: There is no seer, whether not setting aside seeing or setting it aside; / and when the seer does not exist, whence those two, what is to be seen and seeing?
B: There is no seer, whether seeing is not set aside or is set aside; / when there is no seer, whence indeed those two, what is to be seen and seeing?

### 3.7
Sanskrit: draṣṭavyadarśanābhāvād vijñānādicatuṣṭayam | nâstîty upādānādīni bhaviṣyanti punaḥ katham
A: Since what is to be seen and seeing are non-existent, the four beginning with `vijñāna` (consciousness) / do not exist; so how, again, will `upādāna` (fuel) and the rest come to be?
B: From the non-existence of what is to be seen and seeing, the four beginning with `vijñāna` (consciousness) / do not exist; so how, again, will `upādāna` (fuel) and the rest come to be?

### 3.8
Sanskrit: vyākhyātaṃ śravaṇaṃ ghrāṇaṃ rasanaṃ sparśanaṃ manaḥ | darśanenaîva jānīyāc chrotṛśrotavyakādi ca
A: Explained are hearing, smelling, tasting, touching and mind / by seeing itself; and one should know the hearer, what is to be heard and the rest.
B: Hearing, smelling, tasting, touching and the mind are explained / by seeing itself; and so one should know the hearer, what is to be heard and the rest.

## Chapter 4

### 4.1
Sanskrit: rūpakāraṇanirmuktaṃ na rūpam upalabhyate | rūpeṇâpi na nirmuktaṃ dṛśyate rūpakāraṇam
A: Form freed from the cause of form is not found; / the cause of form, too, is not seen freed from form.
B: Form is not perceived apart from the cause of form; / the cause of form, too, is not seen apart from form.

### 4.2
Sanskrit: rūpakāraṇanirmukte rūpe rūpaṃ prasajyate | āhetukaṃ na câsty arthaḥ kaścid āhetukaḥ kvacit
A: If form were apart from the cause of form, it follows that form / is without a primary cause; and there is no thing whatever anywhere that is without a primary cause.
B: When form is freed from the cause of form, it follows that form / is without a primary cause; and there is no thing anywhere without a primary cause.

### 4.3
Sanskrit: rūpeṇa tu vinirmuktaṃ yadi syād rūpakāraṇam | akāryakaṃ kāraṇaṃ syād nâsty akāryaṃ ca kāraṇam
A: But if there were a cause of form apart from form, / there would be a cause without an effect; and there is no cause without an effect.
B: But if the cause of form were freed from form, / the cause would be without an effect; and there is no cause without an effect.

### 4.4
Sanskrit: rūpe saty eva rūpasya kāraṇaṃ nôpapadyate | rūpe ’saty eva rūpasya kāraṇaṃ nôpapadyate
A: When form does exist, a cause of form is not possible; / when form does not exist, a cause of form is not possible.
B: When form indeed exists, a cause of form is not possible; / when form indeed does not exist, a cause of form is not possible.

### 4.5
Sanskrit: niṣkāraṇaṃ punā rūpaṃ naîva naîvôpapadyate | tasmād rūpagatān kāṃścin na vikalpān vikalpayet
A: And form without a cause is not possible at all, not at all; / therefore one should not conceive any conceptions about form.
B: Form without a cause, again, is not possible at all, not at all; / therefore one should not imagine any imaginings about form.

### 4.6
Sanskrit: na kāraṇasya sadṛśaṃ kāryam ity upapadyate | na kāraṇasyâsadṛśaṃ kāryam ity upapadyate
A: 'The effect is similar to the cause' is not possible; / 'the effect is dissimilar to the cause' is not possible.
B: That the effect is like the cause is not possible; / that the effect is unlike the cause is not possible.

### 4.7
Sanskrit: vedanācittasaṃjñānāṃ saṃskārāṇāṃ ca sarvaśaḥ | sarveṣām eva bhāvānāṃ rūpeṇaîva samaḥ kramaḥ
A: For feeling, mind and apperception, and for `saṃskāras` (mental constructions), in every respect, / indeed for all existents, the procedure is the same as for form itself.
B: For feeling, mind and apperception, and for the `saṃskāras` (mental constructions), in every way, / for all existents whatever, the procedure is the same as with form.

### 4.8
Sanskrit: vigrahe yaḥ parīhāraṃ kṛte śūnyatayā vadet | sarvaṃ tasyâparihṛtaṃ samaṃ sādhyena jāyate
A: When a dispute is conducted by means of `śūnyatā` (emptiness), whoever would voice a rebuttal, / for him everything is unrebutted and turns out the same as what is to be proved.
B: If, when an objection has been made by means of `śūnyatā` (emptiness), someone should state a rebuttal, / everything of theirs, being unrebutted, becomes equal to what is to be proved.

### 4.9
Sanskrit: vyākhyāne ya upālambhaṃ kṛte śūnyatayā vadet | sarvaṃ tasyânupālabdhaṃ samaṃ sādhyena jāyate
A: If, when an explanation has been made by means of `śūnyatā`, someone should state a criticism, / everything of theirs, being uncriticised, becomes equal to what is to be proved.
B: When an explanation is given by means of `śūnyatā`, whoever would voice a criticism, / for him everything is uncriticised and turns out the same as what is to be proved.

## Chapter 5

### 5.1
Sanskrit: nâkāśaṃ vidyate kiṃcit pūrvam ākāśalakṣaṇāt | alakṣaṇaṃ prasajyeta syāt pūrvaṃ yadi lakṣaṇāt
A: No space whatever is found prior to the characteristic of space; / if it were prior to the characteristic, it would follow that it is without a characteristic.
B: No space whatever is found before the characteristic of space; / if it were before the characteristic, it would follow that it is without a characteristic.

### 5.2
Sanskrit: alakṣaṇo na kaścic ca bhāvaḥ saṃvidyate kvacit | asaty alakṣaṇe bhāve kramatāṃ kuha lakṣaṇam
A: And no existent whatever that is without a characteristic is found anywhere; / when there is no existent without a characteristic, where is a characteristic to apply?
B: And no existent without a characteristic is found anywhere; / when an existent without a characteristic does not exist, where is the characteristic to proceed?

### 5.3
Sanskrit: nâlakṣaṇe lakṣaṇasya pravṛttir na salakṣaṇe | salakṣaṇālakṣaṇābhyāṃ nâpy anyatra pravartate
A: There is no application of the characteristic to what is without a characteristic, nor to what has a characteristic; / nor does it apply elsewhere than to what has a characteristic and what is without one.
B: There is no occurrence of a characteristic in what is without a characteristic, nor in what has a characteristic; / nor even does it occur elsewhere than in what has and what is without a characteristic.

### 5.4
Sanskrit: lakṣaṇāsaṃpravṛttau ca na lakṣyam upapadyate | lakṣyasyânupapattau ca lakṣaṇasyâpy asaṃbhavaḥ
A: And when a characteristic does not occur, what is characterised is not possible; / and when what is characterised is not possible, there is no coming to be of a characteristic either.
B: And when the characteristic does not apply, the characterised is not possible; / and when the characterised is not possible, there is no coming to be of the characteristic either.

### 5.5
Sanskrit: tasmān na vidyate lakṣyaṃ lakṣaṇaṃ naîva vidyate | lakṣyalakṣaṇanirmukto naîva bhāvo ’pi vidyate
A: Therefore the characterised is not found, and the characteristic is not found at all; / and an existent, too, freed from the characterised and the characteristic, is not found at all.
B: Therefore what is characterised is not found, and a characteristic is not found at all; / nor indeed is even an existent found apart from what is characterised and a characteristic.

### 5.6
Sanskrit: avidyamāne bhāve ca kasyâbhāvo bhaviṣyati | bhāvābhāvavidharmā ca bhāvābhāvāv avaiti kaḥ
A: And when an existent is not found, of what will there be a non-existent? / And who, with a nature different from the existent and the non-existent, knows the existent and the non-existent?
B: And when an existent does not exist, of what will the non-existent be? / And who, differing in nature from the existent and the non-existent, understands the existent and the non-existent?

### 5.7
Sanskrit: tasmān na bhāvo nâbhāvo na lakṣyaṃ nâpi lakṣaṇam | ākāśam ākāśasamā dhātavaḥ pañca ye ’pare
A: Therefore, not an existent, not a non-existent, not the characterised, nor even the characteristic / is space; the five other `dhātus` (components) are the same as space.
B: Therefore neither an existent nor a non-existent, neither what is characterised nor even a characteristic, / is space; the other five `dhātus` (components) are the same as space.

### 5.8
Sanskrit: astitvaṃ ye tu paśyanti nāstitvaṃ câlpabuddhayaḥ | bhāvānāṃ te na paśyanti draṣṭavyopaśamaṃ śivam
A: But those of little intelligence who see the existence and non-existence / of existents do not see the auspicious calming of what is to be seen.
B: But those of little understanding who see the existence and the non-existence / of existents do not see the auspicious calming of what is to be seen.

## Chapter 6

### 6.1
Sanskrit: rāgād yadi bhavet pūrvaṃ rakto rāgatiraskṛtaḥ | taṃ pratītya bhaved rāgo rakte rāgo bhavet sati
A: If the impassioned, with passion set aside, were before passion, / depending on it passion would be; when the impassioned exists, passion would be.
B: If the impassioned existed before passion, with passion set aside, / passion would be contingent on him; passion would exist when the impassioned exists.

### 6.2
Sanskrit: rakte sati punā rāgaḥ kuta eva bhaviṣyati | sati vâsati vā rāge rakte ’py eṣa samaḥ kramaḥ
A: When the impassioned exists, again, whence indeed will passion come to be? / Whether passion exists or does not exist, for the impassioned too this procedure is the same.
B: But when the impassioned exists, whence at all will passion be? / Whether passion exists or does not exist, for the impassioned too this procedure is the same.

### 6.3
Sanskrit: sahaîva punar udbhūtir na yuktā rāgaraktayoḥ | bhavetāṃ rāgaraktau hi nirapekṣau parasparam
A: Again, an arising of passion and the impassioned together is not fitting; / for passion and the impassioned would be independent of each other.
B: Again, the emergence of passion and the impassioned indeed together is not fitting, / for passion and the impassioned would be independent of each other.

### 6.4
Sanskrit: naîkatve sahabhāvo ’sti na tenaîva hi tat saha | pṛthaktve sahabhāvo ’tha kuta eva bhaviṣyati
A: In identity there is no coexistence, for it is not together with its very self; / and then in separateness, whence at all will coexistence be?
B: In oneness there is no existing together, for a thing is not together with that very thing; / and in separateness, whence indeed will there be existing together?

### 6.5
Sanskrit: ekatve sahabhāvaś cet syāt sahāyaṃ vinâpi saḥ | pṛthaktve sahabhāvaś cet syāt sahāyaṃ vinâpi saḥ
A: If there were existing together in oneness, it would occur even without a companion; / if there were existing together in separateness, it would occur even without a companion.
B: If there were coexistence in identity, it would be even without a companion; / if there were coexistence in separateness, it would be even without a companion.

### 6.6
Sanskrit: pṛthaktve sahabhāvaś ca yadi kiṃ rāgaraktayoḥ | siddhaḥ pṛthakpṛthagbhāvaḥ sahabhāvas tatas tayoḥ
A: And if there is existing together in separateness, is the separate existing of passion and the impassioned / established, so that from it there is the existing together of the two?
B: And if coexistence is in separateness, is it that, of passion and the impassioned, / a separate existence of each is established, and hence the coexistence of the two?

### 6.7
Sanskrit: siddhaḥ pṛthakpṛthagbhāvo yadi vā rāgaraktayoḥ | sahabhāvaṃ kimarthaṃ tu parikalpayase tayoḥ
A: Or if a separate existence of each of passion and the impassioned is established, / for what purpose, however, do you conceive the coexistence of the two?
B: Or if the separate existing of passion and the impassioned is established, / for what purpose, though, do you imagine the existing together of the two?

### 6.8
Sanskrit: pṛthag na sidhyatîty evaṃ sahabhāvaṃ vikāṅkṣasi | sahabhāvaprasiddhyarthaṃ pṛthaktvaṃ bhūya icchasi
A: 'It is not established as separate': thinking so, you long for existing together; / for the sake of establishing existing together, you again want separateness.
B: "It is not established separately" — thus you aim at coexistence; / for the sake of establishing coexistence, you again wish for separateness.

### 6.9
Sanskrit: pṛthagbhāvāprasiddheś ca sahabhāvo na sidhyati | katamasmin pṛthagbhāve sahabhāvaṃ satîcchasi
A: And since separate existing is not established, existing together is not established; / given which separate existing do you want there to be existing together?
B: And since separate existence is not established, coexistence is not established; / there being which separate existence, do you wish for coexistence?

### 6.10
Sanskrit: evaṃ raktena rāgasya siddhir na saha nâsaha | rāgavat sarvadharmāṇāṃ siddhir na saha nâsaha
A: Thus passion is not established either together with the impassioned or not together; / like passion, all `dharmas` (phenomena) are established neither together nor not together.
B: Thus the establishment of passion is neither together with the impassioned nor not together; / as with passion, the establishment of all `dharmas` (phenomena) is neither together nor not together.
