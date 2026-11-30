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

Your output file: `/Users/christie/Repositories/Pali/kavi/docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25/final/judge/judge-3.json`


---

# Your verses

## Chapter 11

### 11.1
Sanskrit: pūrvā prajñāyate koṭir nêty uvāca mahāmuniḥ | saṃsāro ’navarāgro hi nâsyâdir nâpi paścimam
A: "The prior limit is not discerned", said the great sage; / for `saṃsāra` (the cycle of rebirth) is without beginning or end: it has no beginning, nor any end.
B: 'A prior limit is not discerned', the great sage said; / for `saṃsāra` (cycle of rebirth) is without start and finish: it has no beginning, nor even a last point.

### 11.2
Sanskrit: naîvâgraṃ nâvaraṃ yasya tasya madhyaṃ kuto bhavet | tasmān nâtrôpapadyante pūrvāparasahakramāḥ
A: Whence could there be a middle of that which has indeed neither a start nor a finish? / Therefore the sequences of earlier, later and simultaneous are not possible here.
B: That which has neither beginning nor end — whence would it have a middle? / Therefore the sequences of before, after and together are not possible here.

### 11.3
Sanskrit: pūrvaṃ jātir yadi bhavej jarāmaraṇam uttaram | nirjarāmaraṇā jātir bhavej jāyeta câmṛtaḥ
A: If `jāti` (birth) were before and `jarāmaraṇa` (ageing and death) after, / there would be `jāti` without `jarāmaraṇa`, and one who has not died would be born.
B: If `jāti` (birth) were first and `jarāmaraṇa` (ageing and death) afterwards, / `jāti` would be without `jarāmaraṇa`, and one who has not died would be born.

### 11.4
Sanskrit: paścāj jātir yadi bhavej jarāmaraṇam āditaḥ | ahetukam ajātasya syāj jarāmaraṇaṃ katham
A: If `jāti` were afterwards and `jarāmaraṇa` at first, / how could there be `jarāmaraṇa`, without a primary cause, of one who is unborn?
B: If `jāti` were after and `jarāmaraṇa` from the start, / how would there be `jarāmaraṇa`, without primary cause, of one unborn?

### 11.5
Sanskrit: na jarāmaraṇaṃ caîva jātiś ca saha yujyate | mriyeta jāyamānaś ca syāc câhetukatôbhayoḥ
A: Nor indeed is `jāti` together with `jarāmaraṇa` fitting: / one who is being born would be dying, and both would be without a primary cause.
B: Nor is it fitting that `jarāmaraṇa` and `jāti` are together; / one being born would die, and both would be without primary cause.

### 11.6
Sanskrit: yatra na prabhavanty ete pūrvāparasahakramāḥ | prapañcayanti tāṃ jātiṃ taj jarāmaraṇaṃ ca kim
A: Where these sequences of earlier, later and simultaneous do not hold, / why do they proliferate about that `jāti` and that `jarāmaraṇa`?
B: Where these sequences of before, after and together do not arise, / why do they proliferate that `jāti` and that `jarāmaraṇa`?

### 11.7
Sanskrit: kāryaṃ ca kāraṇaṃ caîva lakṣyaṃ lakṣaṇam eva ca | vedanā vedakaś caîva santy arthā ye ca kecana
A: Effect and indeed cause, what is characterised and indeed characteristic, / feeling and indeed feeler, and whatever things there are:
B: Effect and cause, and the characterised and the characteristic, / feeling and the feeler, and whatever things there are —

### 11.8
Sanskrit: pūrvā na vidyate koṭiḥ saṃsārasya na kevalam | sarveṣām api bhāvānāṃ pūrvā koṭī na vidyate
A: It is not only of `saṃsāra` that a prior limit is not found; / of all existents too a prior limit is not found.
B: Not only is the prior limit of `saṃsāra` not found; / of all existents too the prior limit is not found.

## Chapter 12

### 12.1
Sanskrit: svayaṃ kṛtaṃ parakṛtaṃ dvābhyāṃ kṛtam ahetukam | duḥkham ity eka icchanti tac ca kāryaṃ na yujyate
A: Some maintain that `duḥkha` (suffering) is made by itself, made by another, made by both, or without a primary cause; / and that it is something made is not fitting.
B: Made by itself, made by another, made by both, without primary cause: / so some hold `duḥkha` (suffering) to be; and that is not fit to be made.

### 12.2
Sanskrit: svayaṃ kṛtaṃ yadi bhavet pratītya na tato bhavet | skandhān imān amī skandhāḥ saṃbhavanti pratītya hi
A: If it were made by itself, it would not then come to be dependently; / for those `skandhas` (collections) come to be in dependence on these `skandhas`.
B: If it were made by itself, then it would not come to be contingently; / for those `skandhas` (collections) come to be contingent on these `skandhas`.

### 12.3
Sanskrit: yady amībhya ime ’nye syur ebhyo vâmī pare yadi | bhavet parakṛtaṃ duḥkhaṃ parair ebhir amī kṛtāḥ
A: If these were other than those, or if those were other than these, / `duḥkha` would be made by another: those would be made by these others.
B: If these were other than those, or if those were other than these, / `duḥkha` would be made by another, those made by these others.

### 12.4
Sanskrit: svapudgalakṛtaṃ duḥkhaṃ yadi duḥkhaṃ punar vinā | svapudgalaḥ sa katamo yena duḥkhaṃ svayaṃ kṛtam
A: If `duḥkha` is made by its own person, then, apart from `duḥkha`, / which is that own person by whom `duḥkha` is made by itself?
B: If `duḥkha` is made by one's own person, then, without `duḥkha`, / which is that own person by whom `duḥkha` is made by himself?

### 12.5
Sanskrit: parapudgalajaṃ duḥkhaṃ yadi yasmai pradīyate | pareṇa kṛtvā tad duḥkhaṃ sa duḥkhena vinā kutaḥ
A: If `duḥkha` is born of another person, then he to whom that `duḥkha`, / having been made by the other, is given: whence is he without `duḥkha`?
B: If `duḥkha` is born of another person, he to whom it is given — / that `duḥkha` having been made by another — whence is he, apart from `duḥkha`?

### 12.6
Sanskrit: svayaṃ kṛtasyâprasiddher duḥkhaṃ parakṛtaṃ kutaḥ | paro hi duḥkhaṃ yat kuryāt tat tasya syāt svayaṃ kṛtam
A: Since the self-made is not established, whence is `duḥkha` made by another? / For whatever `duḥkha` another would make, that would be self-made for him.
B: Since what is made by itself is not established, whence `duḥkha` made by another? / For the `duḥkha` that the other would make would be, for him, made by himself.

### 12.7
Sanskrit: na tāvat svakṛtaṃ duḥkhaṃ na hi tenaîva tat kṛtam | paro nâtmakṛtaś cet syād duḥkhaṃ parakṛtaṃ katham
A: First, `duḥkha` is not self-made, for it is not made by that very one; / if the other is not made by itself, how would `duḥkha` be made by another?
B: To begin with, `duḥkha` is not self-made, for it is not made by that very thing; / if the other is not made by itself, how could `duḥkha` be made by another?

### 12.8
Sanskrit: syād ubhābhyāṃ kṛtaṃ duḥkhaṃ syād ekaikakṛtaṃ yadi | parākārāsvayaṃkāraṃ duḥkham āhetukaṃ kutaḥ
A: `duḥkha` would be made by both, if it could be made by each one; / whence `duḥkha` without primary cause, not made by another and not made by itself?
B: `Duḥkha` would be made by both if it were made by each one; / whence `duḥkha` without a primary cause, not made by another and not made by itself?

### 12.9
Sanskrit: na kevalaṃ hi duḥkhasya cāturvidhyaṃ na vidyate | bāhyānām api bhāvānāṃ cāturvidhyaṃ na vidyate
A: For not only is the fourfoldness of `duḥkha` not found; / the fourfoldness of external existents too is not found.
B: For it is not only of `duḥkha` that the fourfold manner is not found; / of external existents too the fourfold manner is not found.

## Chapter 13

### 13.1
Sanskrit: tan mṛṣā moṣadharmaṃ yad bhagavān ity abhāṣata | sarve ca moṣadharmāṇaḥ saṃskārās tena te mṛṣā
A: 'Whatever has a deceptive nature is false', so the Bhagavān said; / and all `saṃskāras` (mental constructions) have a deceptive nature; therefore they are false.
B: 'That is false which is of deceptive quality' — thus the Bhagavān spoke; / and all `saṃskāras` (mental constructions) are of deceptive quality; therefore they are false.

### 13.2
Sanskrit: tan mṛṣā moṣadharmaṃ yad yadi kiṃ tatra muṣyate | etat tûktaṃ bhagavatā śūnyatāparidīpakam
A: If that is false which is of deceptive quality, what is deceived there? / But this was spoken by the Bhagavān as illuminating `śūnyatā` (emptiness).
B: If whatever has a deceptive nature is false, what is there to be deceived? / But this was said by the Bhagavān to illuminate `śūnyatā` (emptiness).

### 13.3
Sanskrit: bhāvānāṃ niḥsvabhāvatvam anyathābhāvadarśanāt | nâsvabhāvaś ca bhāvo ’sti bhāvānāṃ śūnyatā yataḥ
A: The lack of `svabhāva` (intrinsic nature) in existents is from the seeing of alteration; / and there is no existent without `svabhāva`, since there is the `śūnyatā` of existents.
B: Existents are without `svabhāva` (intrinsic nature), because their alteration is seen; / and there is no existent without `svabhāva`, since existents have `śūnyatā`.

### 13.4
Sanskrit: kasya syād anyathābhāvaḥ svabhāvaś cen na vidyate | kasya syād anyathābhāvaḥ svabhāvo yadi vidyate
A: Of what would there be alteration if `svabhāva` is not found? / Of what would there be alteration if `svabhāva` is found?
B: Of what would there be alteration, if `svabhāva` is not found? / Of what would there be alteration, if `svabhāva` is found?

### 13.5
Sanskrit: tasyaîva nânyathābhāvo nâpy anyasyaîva yujyate | yuvā na jīryate yasmād yasmāj jīrṇo na jīryate
A: Alteration is not fitting of that very thing, nor indeed of another, / since a youth does not age, and since one who has aged does not age.
B: Alteration is not fitting of that very thing, nor indeed of another; / since a youth does not age, since the aged does not age.

### 13.6
Sanskrit: tasya ced anyathābhāvaḥ kṣīram eva bhaved dadhi | kṣīrād anyasya kasyâtha dadhibhāvo bhaviṣyati
A: If there were alteration of that, milk itself would be curd; / or else, of what other than milk will there be the state of curd?
B: If there were alteration of that very thing, milk itself would be curd; / or else, of what other than milk will there be the state of curd?

### 13.7
Sanskrit: yady aśūnyaṃ bhavet kiṃcit syāc chūnyam api kiṃcana | na kiṃcid asty aśūnyaṃ ca kutaḥ śūnyaṃ bhaviṣyati
A: If there were something not empty, there would also be something empty; / and there is nothing that is not empty; whence will there be the empty?
B: If there were anything not empty, there would be something empty too; / and there is nothing not empty; whence will the empty be?

### 13.8
Sanskrit: śūnyatā sarvadṛṣṭīnāṃ proktā niḥsaraṇaṃ jinaiḥ | yeṣāṃ tu śūnyatādṛṣṭis tān asādhyān babhāṣire
A: `Śūnyatā` was proclaimed by the Conquerors as the escape from all `dṛṣṭis` (views); / but those whose `dṛṣṭi` is `śūnyatā`, those they declared incurable.
B: `Śūnyatā` is proclaimed by the Conquerors as the way out of all `dṛṣṭis` (views); / but those who have the `dṛṣṭi` of `śūnyatā` they have called incurable.

## Chapter 14

### 14.1
Sanskrit: draṣṭavyaṃ darśanaṃ draṣṭā trīṇy etāni dviśo dviśaḥ | sarvaśaś ca na saṃsargam anyonyena vrajanty uta
A: What is to be seen, seeing and the seer: these three, two by two / and all together, do not indeed enter into conjunction with one another.
B: The visible, the seeing, the seer: these three, two by two / and altogether, do not indeed go into conjunction with one another.

### 14.2
Sanskrit: evaṃ rāgaś ca raktaś ca rañjanīyaṃ ca dṛśyatām | traidhena śeṣāḥ kleśāś ca śeṣāṇy āyatanāni ca
A: Thus let passion, the impassioned and what is to be impassioned be seen; / in the threefold way, the remaining `kleśas` (defilements) too, and the remaining `āyatanas` (sense bases).
B: So should passion, the impassioned and what is to be impassioned about be seen, / and the remaining `kleśas` (defilements) and the remaining `āyatanas` (sense bases), in the threefold way.

### 14.3
Sanskrit: anyenânyasya saṃsargas tac cânyatvaṃ na vidyate | draṣṭavyaprabhṛtīnāṃ yan na saṃsargaṃ vrajanty ataḥ
A: Conjunction is of one thing with another, and that otherness is not found / in what is to be seen and the rest; hence they do not enter into conjunction.
B: Conjunction is of another with another, and that otherness is not found / of the visible and the rest; hence they do not go into conjunction.

### 14.4
Sanskrit: na ca kevalam anyatvaṃ draṣṭavyāder na vidyate | kasyacit kenacit sārdhaṃ nânyatvam upapadyate
A: And it is not only in what is to be seen and so on that otherness is not found: / otherness of anything in relation to anything is not possible.
B: And not only is the otherness of the visible and the rest not found; / the otherness of anything together with anything is not possible.

### 14.5
Sanskrit: anyad anyat pratītyânyan nânyad anyad ṛte ’nyataḥ | yat pratītya ca yat tasmāt tad anyan nôpapadyate
A: The other is other contingent on an other; without an other, the other is not other; / and it is not possible that what is contingent on something is other than that.
B: Another is another in dependence on another; another is not another apart from another; / and for what depends on something to be other than it is not possible.

### 14.6
Sanskrit: yady anyad anyad anyasmād anyasmād apy ṛte bhavet | tad anyad anyad anyasmād ṛte nâsti ca nâsty ataḥ
A: If the other were other than an other, it would be other even without that other; / but that other is not other without an other, and hence it does not exist.
B: If another were other than another, it would be so even apart from the other; / that other is not other apart from the other; and hence it does not exist.

### 14.7
Sanskrit: nânyasmin vidyate ’nyatvam ananyasmin na vidyate | avidyamāne cânyatve nâsty anyad vā tad eva vā
A: Otherness is not found in what is other, nor is it found in what is not other; / and when otherness is not found, there is neither the other nor that very thing.
B: Otherness is not found in another; it is not found in a non-other; / and otherness being not found, there is neither another nor that very thing.

### 14.8
Sanskrit: na tena tasya saṃsargo nânyenânyasya yujyate | saṃsṛjyamānaṃ saṃsṛṣṭaṃ saṃsraṣṭā ca na vidyate
A: Conjunction of a thing with that same thing is not fitting, nor of one thing with another; / what is being conjoined, the conjoined and the conjoiner are not found.
B: The conjunction of that with that is not fitting, nor of another with another; / the being conjoined, the conjoined and the conjoiner are not found.

## Chapter 15

### 15.1
Sanskrit: na saṃbhavaḥ svabhāvasya yuktaḥ pratyayahetubhiḥ | hetupratyayasaṃbhūtaḥ svabhāvaḥ kṛtako bhavet
A: The coming to be of `svabhāva` (intrinsic nature) through causes and primary causes is not fitting; / a `svabhāva` come to be from primary causes and causes would be artificial.
B: The coming to be of `svabhāva` (intrinsic nature) through causes and primary causes is not fitting; / a `svabhāva` that has come to be from primary causes and causes would be made.

### 15.2
Sanskrit: svabhāvaḥ kṛtako nāma bhaviṣyati punaḥ katham | akṛtrimaḥ svabhāvo hi nirapekṣaḥ paratra ca
A: How, again, will there be a `svabhāva` that is by name 'made'? / For `svabhāva` is not fabricated and does not depend on another.
B: How, again, will a `svabhāva` be called artificial? / For `svabhāva` is not artificial and is independent of another.

### 15.3
Sanskrit: kutaḥ svabhāvasyâbhāve parabhāvo bhaviṣyati | svabhāvaḥ parabhāvasya parabhāvo hi kathyate
A: In the non-existence of `svabhāva`, whence will `parabhāva` (extrinsic nature) be? / For the `svabhāva` of another existent is called `parabhāva`.
B: When `svabhāva` is non-existent, whence will there be `parabhāva` (extrinsic nature)? / For the `svabhāva` of another existent is called `parabhāva`.

### 15.4
Sanskrit: svabhāvaparabhāvābhyām ṛte bhāvaḥ kutaḥ punaḥ | svabhāve parabhāve ca sati bhāvo hi sidhyati
A: Apart from `svabhāva` and `parabhāva`, whence, again, an existent? / For when there is `svabhāva` and `parabhāva`, an existent is established.
B: Without `svabhāva` and `parabhāva`, whence, again, an existent? / For an existent is established when there is `svabhāva` and `parabhāva`.

### 15.5
Sanskrit: bhāvasya ced aprasiddhir abhāvo naîva sidhyati | bhāvasya hy anyathābhāvam abhāvaṃ bruvate janāḥ
A: If there is no establishment of an existent, the non-existent is not established at all; / for people call the alteration of an existent the non-existent.
B: If the existent is unestablished, the non-existent is not established at all; / for people call the alteration of an existent the non-existent.

### 15.6
Sanskrit: svabhāvaṃ parabhāvaṃ ca bhāvaṃ câbhāvam eva ca | ye paśyanti na paśyanti te tattvaṃ buddhaśāsane
A: Those who see `svabhāva` and `parabhāva`, the existent and indeed the non-existent, / do not see the `tattva` (reality) in the Buddha's teaching.
B: `Svabhāva` and `parabhāva`, and the existent and the non-existent too: / those who see these do not see `tattva` (reality) in the Buddha's teaching.

### 15.7
Sanskrit: Kātyāyanāvavāde câstîti nâstîti côbhayam | pratiṣiddhaṃ bhagavatā bhāvābhāvavibhāvinā
A: And in the Instruction to Kātyāyana, both 'it exists' and 'it does not exist' / were rejected by the Bhagavān, who discerns the existent and the non-existent.
B: And in the Instruction to Kātyāyana both 'it is' and 'it is not' / were denied by the Bhagavān, who discerns the existent and the non-existent.

### 15.8
Sanskrit: yady astitvaṃ prakṛtyā syān na bhaved asya nāstitā | prakṛter anyathābhāvo na hi jātûpapadyate
A: If existence were by nature, there would be no non-existence of it; / for the alteration of a nature is never possible.
B: If existence were by nature, there would be no non-existence of it; / for the alteration of a nature is never possible.

### 15.9
Sanskrit: prakṛtau kasya vâsatyām anyathātvaṃ bhaviṣyati | prakṛtau kasya vā satyām anyathātvaṃ bhaviṣyati
A: Or, when the nature does not exist, of what will there be change? / Or, when the nature exists, of what will there be change?
B: When there is no nature, of what will there be alteration? / Or when there is a nature, of what will there be alteration?

### 15.10
Sanskrit: astîti śāśvatagrāho nâstîty ucchedadarśanam | tasmād astitvanāstitve nâśrayeta vicakṣaṇaḥ
A: 'It exists' is grasping at the eternal; 'it does not exist' is the view of annihilation; / therefore the discerning one should not rely on existence and non-existence.
B: 'It is' is grasping at the eternal; 'it is not' is the view of annihilation; / therefore the clear-sighted one should not rely on existence and non-existence.

### 15.11
Sanskrit: asti yad dhi svabhāvena na tan nâstîti śāśvatam | nâstîdānīm abhūt pūrvam ity ucchedaḥ prasajyate
A: For what exists by `svabhāva`, that is not non-existent — thus the eternal; / 'it is not now, it was before' — thus annihilation follows.
B: For 'what exists by `svabhāva` does not fail to exist' is the eternal; / 'it does not exist now, but it existed before': so annihilation follows.

## Chapter 16

### 16.1
Sanskrit: saṃskārāḥ saṃsaranti cen na nityāḥ saṃsaranti te | saṃsaranti ca nânityāḥ sattve ’py eṣa samaḥ kramaḥ
A: If `saṃskāras` (mental constructions) wander on, they do not wander on as permanent, / nor do they wander on as impermanent; for a being too this procedure is the same.
B: If `saṃskāras` (mental constructions) transmigrate, they do not transmigrate as permanent ones; / nor do they transmigrate as impermanent ones; for a being too, this is the same procedure.

### 16.2
Sanskrit: pudgalaḥ saṃsarati cet skandhāyatanadhātuṣu | pañcadhā mṛgyamāṇo ’sau nâsti kaḥ saṃsariṣyati
A: If the person wanders on, then, sought in five ways among the `skandhas` (collections), `āyatanas` (sense bases) and `dhātus` (components), / he does not exist; who will wander on?
B: If a person transmigrates — in the `skandhas` (collections), the `āyatanas` (sense bases) and the `dhātus` (components) / sought in five ways, that one does not exist; who will transmigrate?

### 16.3
Sanskrit: upādānād upādānaṃ saṃsaran vibhavo bhavet | vibhavaś cânupādānaḥ kaḥ sa kiṃ saṃsariṣyati
A: Wandering on from `upādāna` (fuel) to `upādāna`, he would be without existence; / and, being without existence and without `upādāna`, who is he, and what will wander on?
B: Transmigrating from `upādāna` (fuel) to `upādāna`, that one would be free from existence; / and free from existence and without `upādāna`, who is that one, what will transmigrate?

### 16.4
Sanskrit: saṃskārāṇāṃ na nirvāṇaṃ kathaṃcid upapadyate | sattvasyâpi na nirvāṇaṃ kathaṃcid upapadyate
A: The `nirvāṇa` (extinguishment) of `saṃskāras` is not possible in any way; / the `nirvāṇa` of a being too is not possible in any way.
B: The `nirvāṇa` (extinguishment) of `saṃskāras` is not possible in any way; / the `nirvāṇa` of a being, too, is not possible in any way.

### 16.5
Sanskrit: na badhyante na mucyanta udayavyayadharmiṇaḥ | saṃskārāḥ pūrvavat sattvo badhyate na na mucyate
A: `Saṃskāras`, whose nature is rising and falling, are not bound and are not released; / as before, a being is not bound and is not released.
B: Those whose nature is to rise and pass away are not bound, are not released — / the `saṃskāras`; as before, a being is not bound, is not released.

### 16.6
Sanskrit: bandhanaṃ ced upādānaṃ sopādāno na badhyate | badhyate nânupādānaḥ kimavastho ’tha badhyate
A: If `upādāna` is bondage, one who has `upādāna` is not bound; / one without `upādāna` is not bound; then one in what state is bound?
B: If bondage is `upādāna`, one with `upādāna` is not bound; / one without `upādāna` is not bound; then in what state is one bound?

### 16.7
Sanskrit: badhnīyād bandhanaṃ kāmaṃ bandhyāt pūrvaṃ bhaved yadi | na câsti tac cheṣam uktaṃ gamyamānagatāgataiḥ
A: Bondage would bind, granted, if it existed before the one to be bound; / and it does not exist; the rest has been said through the being gone, the gone and the not gone.
B: Bondage could admittedly bind if it existed before the one to be bound, / and it does not; the rest has been stated through the being gone, the gone and the not gone.

### 16.8
Sanskrit: baddho na mucyate tāvad abaddho naîva mucyate | syātāṃ baddhe mucyamāne yugapad bandhamokṣaṇe
A: To begin with, one who is bound is not released; one who is not bound is not released at all; / if one who is bound were being released, binding and releasing would be simultaneous.
B: The bound, to begin with, is not released; the unbound is not released at all; / if the bound were being released, binding and releasing would be simultaneous.

### 16.9
Sanskrit: nirvāsyāmy anupādāno nirvāṇaṃ me bhaviṣyati | iti yeṣāṃ grahas teṣām upādānamahāgrahaḥ
A: 'Without `upādāna` I will be extinguished; `nirvāṇa` will be mine': / for those whose grasping is thus, there is the great grasping of `upādāna`.
B: 'Without `upādāna` I shall be extinguished, `nirvāṇa` will be mine' — / those whose grasping is thus, theirs is the great grasping of `upādāna`.

### 16.10
Sanskrit: na nirvāṇasamāropo na saṃsārāpakarṣaṇam | yatra kas tatra saṃsāro nirvāṇaṃ kiṃ vikalpyate
A: Where there is no superimposing of `nirvāṇa`, no removing of `saṃsāra` (cycle of rebirth), / there what `saṃsāra`, what `nirvāṇa`, is imagined?
B: Where there is no superimposing of `nirvāṇa` and no removing of `saṃsāra` (cycle of rebirth), / what `saṃsāra` is there, and what `nirvāṇa` is imagined?

## Chapter 18

### 18.1
Sanskrit: ātmā skandhā yadi bhaved udayavyayabhāg bhavet | skandhebhyo ’nyo yadi bhaved bhaved askandhalakṣaṇaḥ
A: If the self were the `skandhas` (collections), it would partake of arising and passing away; / if it were other than the `skandhas`, it would be without the characteristic of the `skandhas`.
B: If the self were the `skandhas` (collections), it would partake of rising and falling; / if it were other than the `skandhas`, it would not have the characteristic of the `skandhas`.

### 18.2
Sanskrit: ātmany asati câtmīyaṃ kuta eva bhaviṣyati | nirmamo nirahaṃkāraḥ śamād ātmātmanīyayoḥ
A: And when the self does not exist, whence indeed will there be what belongs to the self? / One is without "mine" and without the making of "I", through the quieting of the self and of what pertains to the self.
B: And when there is no self, whence indeed will there be what belongs to the self? / One is without 'mine' and without 'I' through the calming of self and of what belongs to the self.

### 18.3
Sanskrit: nirmamo nirahaṃkāro yaś ca so ’pi na vidyate | nirmamaṃ nirahaṃkāraṃ yaḥ paśyati na paśyati
A: And one who is without 'mine' and without 'I': he too is not found; / he who sees one without 'mine' and without 'I' does not see.
B: And he who is without "mine" and without the making of "I", he too is not found; / he who sees one without "mine" and without the making of "I" does not see.

### 18.4
Sanskrit: mamêty aham iti kṣīṇe bahiś câdhyātmam eva ca | nirudhyata upādānaṃ tatkṣayāj janmanaḥ kṣayaḥ
A: When 'mine' and 'I' are exhausted, both outwardly and indeed inwardly, / `upādāna` (fuel) ceases; from its exhaustion comes the exhaustion of birth.
B: When "mine" and "I" are exhausted, outwardly and inwardly too, / `upādāna` (fuel) ceases; from its exhaustion, the exhaustion of birth.

### 18.5
Sanskrit: karmakleśakṣayān mokṣaḥ karmakleśā vikalpataḥ | te prapañcāt prapañcas tu śūnyatāyāṃ nirudhyate
A: Release is from the exhaustion of `karman` (action) and the `kleśas` (defilements); `karman` and the `kleśas` are from discrimination; / those are from `prapañca` (proliferation), but `prapañca` ceases in `śūnyatā` (emptiness).
B: Release comes from the exhaustion of `karman` (action) and `kleśas` (defilements); `karman` and `kleśas` come from imagining; / those come from `prapañca` (proliferation); but `prapañca` ceases in `śūnyatā` (emptiness).

### 18.6
Sanskrit: ātmêty api prajñapitam anātmêty api deśitam | buddhair nâtmā na cânātmā kaścid ity api deśitam
A: 'Self' has been designated too, and 'not-self' has been taught too; / and it has also been taught by the Buddhas that there is neither any self nor any not-self.
B: "Self" has also been designated; "not-self" has also been taught; / by the Buddhas it has also been taught that there is neither self nor any not-self.

### 18.7
Sanskrit: nivṛttam abhidhātavyaṃ nivṛttaś cittagocaraḥ | anutpannâniruddhā hi nirvāṇam iva dharmatā
A: What is to be named has ceased; the field of the mind has ceased; / for the nature of `dharmas` (phenomena), like `nirvāṇa` (extinguishment), is unarisen and unceased.
B: What is to be expressed has turned back; the range of mind has turned back; / for the nature of `dharmas` (phenomena), unarisen and unceased, is like `nirvāṇa` (extinguishment).

### 18.8
Sanskrit: sarvaṃ tathyaṃ na vā tathyaṃ tathyaṃ câtathyam eva ca | naîvâtathyaṃ naîva tathyam etad buddhānuśāsanam
A: Everything is real, or not real, and both real and not real, / neither not real nor real: this is the instruction of the Buddhas.
B: All is true, or not true, both true and indeed not true, / neither not true at all nor true at all: this is the Buddha's instruction.

### 18.9
Sanskrit: aparapratyayaṃ śāntaṃ prapañcair aprapañcitam | nirvikalpam anānārtham etat tattvasya lakṣaṇam
A: Not dependent on another, at peace, not proliferated by `prapañcas`, / without discrimination, not different things: this is the characteristic of `tattva` (reality).
B: Not reliant on another, calm, not proliferated by `prapañcas`, / without imagining, not diverse things: this is the characteristic of `tattva` (reality).

### 18.10
Sanskrit: pratītya yad yad bhavati na hi tāvat tad eva tat | na cânyad api tat tasmān nôcchinnaṃ nâpi śāśvatam
A: Whatever comes to be depending on whatever, that, to begin with, is indeed not that very thing, / nor is it other than it either; therefore it is neither annihilated nor eternal.
B: For whatever comes to be contingent on something is, to begin with, not that very thing, / nor is it even other than that; therefore it is neither annihilated nor even eternal.

### 18.11
Sanskrit: anekārtham anānārtham anucchedam aśāśvatam | etat tal lokanāthānāṃ buddhānāṃ śāsanāmṛtam
A: Not one thing, not different things, not annihilation, not eternal: / this is that deathless teaching of the Buddhas, the lords of the world.
B: Not one thing, not diverse things, without annihilation, not eternal: / this is that deathless teaching of the lords of the world, of the Buddhas.

### 18.12
Sanskrit: saṃbuddhānām anutpāde śrāvakāṇāṃ punaḥ kṣaye | jñānaṃ pratyekabuddhānām asaṃsargāt pravartate
A: When the fully awakened have not arisen, and again when the disciples have perished, / the knowledge of the solitary Buddhas proceeds from non-association.
B: When the fully awakened ones do not arise and when, again, the disciples have perished, / the knowledge of the solitary Buddhas proceeds without association.
