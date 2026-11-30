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

Your output file: `/Users/christie/Repositories/Pali/kavi/docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25/final/judge/judge-4.json`


---

# Your verses

## Chapter 17

### 17.1
Sanskrit: ātmasaṃyamakaṃ cetaḥ parānugrāhakaṃ ca yat | maitraṃ sa dharmas tad bījaṃ phalasya pretya cêha ca
A: The mind that restrains oneself and that favours others, / of goodwill: that is `dharma` (righteousness); that is the seed of fruit after death and here.
B: The thought that restrains oneself and that benefits others, / the friendly thought: that is `dharma` (righteousness); that is the seed of fruit both hereafter and here.

### 17.2
Sanskrit: cetanā cetayitvā ca karmôktaṃ paramarṣiṇā | tasyânekavidho bhedaḥ karmaṇaḥ parikīrtitaḥ
A: `Karman` (action) was said by the supreme seer to be intention and what is done after intending; / of that `karman` a division of many kinds has been proclaimed.
B: Intention, and having intended, were declared to be `karman` (action) by the supreme seer; / of that `karman` a division of many kinds has been proclaimed.

### 17.3
Sanskrit: tatra yac cetanêty uktaṃ karma tan mānasaṃ smṛtam | cetayitvā ca yat tûktaṃ tat tu kāyikavācikam
A: Of these, the `karman` that was called intention is held to be mental; / but that which was called what is done after intending is bodily and verbal.
B: There, the `karman` that is called "intention" is held to be mental; / but that which is called "having intended" is bodily and verbal.

### 17.4
Sanskrit: vāg viṣpando ’viratayo yāś câvijñaptisaṃjñitāḥ | avijñaptaya evânyāḥ smṛtā viratayas tathā
A: Speech and movement, and the non-abstentions designated "non-intimation", / and likewise the other non-intimations, held to be abstentions,
B: Speech, gesture, the non-abstentions that are called non-informing, / and likewise indeed the other non-informings, held to be abstentions;

### 17.5
Sanskrit: paribhogānvayaṃ puṇyam apuṇyaṃ ca tathāvidham | cetanā cêti saptaîte dharmāḥ karmāñjanāḥ smṛtāḥ
A: merit consequent on enjoyment, and demerit of the same kind, / and intention: these seven `dharmas` are held to be the manifestations of `karman`.
B: merit that follows on use, and demerit of the same kind, / and intention: so these seven `dharmas` are held to make `karman` manifest.

### 17.6
Sanskrit: tiṣṭhaty ā pākakālāc cet karma tan nityatām iyāt | niruddhaṃ cen niruddhaṃ sat kiṃ phalaṃ janayiṣyati
A: If the `karman` endures until the time of ripening, it would come to permanence; / if it has ceased, then, having ceased, what fruit will it produce?
B: If `karman` endures until the time of ripening, it would go to permanence; / if it has ceased, being ceased, what fruit will it generate?

### 17.7
Sanskrit: yo ’ṅkuraprabhṛtir bījāt saṃtāno ’bhipravartate | tataḥ phalam ṛte bījāt sa ca nâbhipravartate
A: The continuum beginning with the sprout, which proceeds from the seed, / from that is the fruit; and without the seed it does not proceed.
B: The continuum beginning with the sprout proceeds from the seed, / and from that the fruit; and without the seed it does not proceed.

### 17.8
Sanskrit: bījāc ca yasmāt saṃtānaḥ saṃtānāc ca phalodbhavaḥ | bījapūrvaṃ phalaṃ tasmān nôcchinnaṃ nâpi śāśvatam
A: And since the continuum is from the seed and the emergence of the fruit is from the continuum, / the fruit has the seed as its predecessor; therefore it is neither annihilated nor even eternal.
B: And since from the seed is the continuum, and from the continuum the coming forth of the fruit, / the fruit, preceded by the seed, is therefore neither annihilated nor eternal.

### 17.9
Sanskrit: yas tasmāc cittasaṃtānaś cetaso ’bhipravartate | tataḥ phalam ṛte cittāt sa ca nâbhipravartate
A: The continuum of mind which proceeds from that mind, / from that is the fruit; and without the mind it does not proceed.
B: The continuum of mind proceeds from that thought, / and from that the fruit; and without the mind it does not proceed.

### 17.10
Sanskrit: cittāc ca yasmāt saṃtānaḥ saṃtānāc ca phalodbhavaḥ | karmapūrvaṃ phalaṃ tasmān nôcchinnaṃ nâpi śāśvatam
A: And since the continuum is from the mind and the emergence of the fruit is from the continuum, / the fruit has `karman` as its predecessor; therefore it is neither annihilated nor even eternal.
B: And since from the mind is the continuum, and from the continuum the coming forth of the fruit, / the fruit, preceded by `karman`, is therefore neither annihilated nor eternal.

### 17.11
Sanskrit: dharmasya sādhanopāyāḥ śuklāḥ karmapathā daśa | phalaṃ kāmaguṇāḥ pañca dharmasya pretya cêha ca
A: The ten bright paths of action are the means of accomplishing `dharma`; / the fruit of `dharma`, both hereafter and here, is the five strands of sense pleasure.
B: The means of accomplishing `dharma` are the ten white paths of `karman`; / the fruit of `dharma`, after death and here, is the five qualities of desire.

### 17.12
Sanskrit: bahavaś ca mahāntaś ca doṣāḥ syur yadi kalpanā | syād eṣā tena naîvaîṣā kalpanâtrôpapadyate
A: There would be many and great faults if there were this / conception; therefore this conception is not possible here at all.
B: Many and great would be the faults, if the conception / were this; therefore this conception is not at all possible here.

### 17.13
Sanskrit: imāṃ punaḥ pravakṣyāmi kalpanāṃ yâtra yojyate | buddhaiḥ pratyekabuddhaiś ca śrāvakaiś cânuvarṇitām
A: But I will set out this conception, which is applied here, / and which has been described by the Buddhas, by the solitary Buddhas and by the disciples.
B: But I shall declare this conception, which is applied here, / described by the Buddhas, by the solitary Buddhas and by the disciples.

### 17.14
Sanskrit: pattraṃ yathâvipraṇāśas tathaârṇam iva karma ca | caturvidho dhātutaḥ sa prakṛtyâvyākṛtaś ca saḥ
A: The non-perishing is like a document, and so `karman` is like a debt; / it is fourfold by `dhātu` (component), and by nature it is indeterminate.
B: The non-perishing is like a promissory note, and the `karman` is like a debt; / it is fourfold by `dhātu` (component), and it is by nature indeterminate.

### 17.15
Sanskrit: prahāṇato na praheyo bhāvanāheya eva vā | tasmād avipraṇāśena jāyate karmaṇāṃ phalam
A: It is not to be given up through giving up, or rather it is to be given up through cultivation alone; / therefore the fruit of `karmans` is born through the non-perishing.
B: It is not to be abandoned by abandonment, or else it is to be abandoned by cultivation alone; / therefore the fruit of `karmans` is born through the non-perishing.

### 17.16
Sanskrit: prahāṇataḥ praheyaḥ syāt karmaṇaḥ saṃkrameṇa vā | yadi doṣāḥ prasajyeraṃs tatra karmavadhādayaḥ
A: If it were to be given up through giving up, or through the transference of the `karman`, / faults would follow there, beginning with the destruction of `karman`.
B: If it were to be abandoned by abandonment, or by the transference of `karman`, / faults would follow there, the destruction of `karman` and so on.

### 17.17
Sanskrit: sarveṣāṃ visabhāgānāṃ sabhāgānāṃ ca karmaṇām | pratisaṃdhau sadhātūnām eka utpadyate tu saḥ
A: Of all `karmans` of the same `dhātu`, both dissimilar and similar, / it arises, however, as a single one at the moment of rebirth.
B: Of all the `karmans`, the dissimilar and the similar, / of the same `dhātu`, at rebirth, however, it arises as one.

### 17.18
Sanskrit: karmaṇaḥ karmaṇo dṛṣṭe dharma utpadyate tu saḥ | dviprakārasya sarvasya vipakve ’pi ca tiṣṭhati
A: But in the present life it arises for each and every `karman`, / for every one of the two kinds; and it endures even when the `karman` has ripened.
B: But it arises for each and every `karman` in the present life, / for every one of the two kinds; and it endures even when ripened.

### 17.19
Sanskrit: phalavyatikramād vā sa maraṇād vā nirudhyate | anāsravaṃ sāsravaṃ ca vibhāgaṃ tatra lakṣayet
A: It ceases either by passing beyond the fruit or by death; / there one should mark a division into the undefiled and the defiled.
B: It ceases either through the passing over of the fruit or through death; / there one should mark the division into the undefiled and the defiled.

### 17.20
Sanskrit: śūnyatā ca na côcchedaḥ saṃsāraś ca na śāśvatam | karmaṇo ’vipraṇāśaś ca dharmo buddhena deśitaḥ
A: `Śūnyatā` (emptiness) and yet no annihilation, `saṃsāra` (cycle of rebirth) and yet nothing eternal, / and the non-perishing of `karman`: this is the `dharma` taught by the Buddha.
B: `Śūnyatā` (emptiness), and not annihilation; `saṃsāra` (cycle of rebirth), and not the eternal; / and the non-perishing of `karman`: the `dharma` taught by the Buddha.

### 17.21
Sanskrit: karma nôtpadyate kasmān niḥsvabhāvaṃ yatas tataḥ | yasmāc ca tad anutpannaṃ na tasmād vipraṇaśyati
A: Why does `karman` not arise? Since it is without `svabhāva` (intrinsic nature), therefore; / and since it is unarisen, therefore it does not perish.
B: Why does `karman` not arise? Because it is without `svabhāva` (intrinsic nature); / and since it is unarisen, it therefore does not perish.

### 17.22
Sanskrit: karma svabhāvataś cet syāc chāśvataṃ syād asaṃśayam | akṛtaṃ ca bhavet karma kriyate na hi śāśvatam
A: If `karman` were by `svabhāva`, it would be eternal, without doubt; / and `karman` would be not done, for the eternal is not done.
B: If `karman` existed by intrinsic nature, it would without doubt be eternal; / and `karman` would be not done, for what is eternal is not done.

### 17.23
Sanskrit: akṛtābhyāgamabhayaṃ syāt karmâkṛtakaṃ yadi | abrahmacaryavāsaś ca doṣas tatra prasajyate
A: If `karman` were not done, there would be the fear of meeting with what one has not done, / and the fault of not living the optimal life follows there.
B: There would be the fear of the arrival of what was not done, if `karman` were not done; / and the fault of dwelling in what is not the optimal life follows there.

### 17.24
Sanskrit: vyavahārā virudhyante sarva eva na saṃśayaḥ | puṇyapāpakṛtāṃ naîva pravibhāgaś ca yujyate
A: All `vyavahāras` (conventions) indeed are contradicted, no doubt, / and the distinction between those who do merit and those who do evil is not fitting at all.
B: All the `vyavahāras` (conventions) indeed are contradicted, no doubt; / and the distinction between the doers of merit and the doers of evil is not at all fitting.

### 17.25
Sanskrit: tad vipakvavipākaṃ ca punar eva vipakṣyati | karma vyavasthitaṃ yasmāt tasmāt svābhāvikaṃ yadi
A: And that whose ripening has ripened would, for that reason, ripen yet again, / since `karman` is fixed, if it has `svabhāva`.
B: And that whose ripening has already ripened will ripen yet again, / since `karman` is fixed, if it has intrinsic nature.

### 17.26
Sanskrit: karma kleśātmakaṃ cêdaṃ te ca kleśā na tattvataḥ | na cet te tattvataḥ kleśāḥ karma syāt tattvataḥ katham
A: And this `karman` consists of `kleśa` (defilement), and those `kleśas` are not in `tattva` (reality); / if those `kleśas` are not in `tattva`, how would `karman` be in `tattva`?
B: And this `karman` has the nature of the `kleśas` (defilements), and those `kleśas` do not exist in reality; / if those `kleśas` do not exist in reality, how could `karman` exist in reality?

### 17.27
Sanskrit: karma kleśāś ca dehānāṃ pratyayāḥ samudāhṛtāḥ | karma kleśāś ca te śūnyā yadi deheṣu kā kathā
A: `Karman` and the `kleśas` are declared the causes of bodies; / if that `karman` and those `kleśas` are empty, what talk is there of bodies?
B: `Karman` and the `kleśas` are declared to be the causes of bodies; / if that `karman` and those `kleśas` are empty, what is there to say about bodies?

### 17.28
Sanskrit: avidyānivṛto jantus tṛṣṇāsaṃyojanaś ca yaḥ | sa bhoktā sa ca no kartur anyo na ca sa eva saḥ
A: The creature who is shrouded by `avidyā` (ignorance) and has `tṛṣṇā` (craving) as his fetter, / he is the experiencer, and he is not other than the agent, nor is he that very one.
B: The creature enveloped by `avidyā` (ignorance), and who has `tṛṣṇā` (craving) as his fetter, / he is the experiencer, and he is not other than the agent, nor is he the very same as it.

### 17.29
Sanskrit: na pratyayasamutpannaṃ nâpratyayasamutthitam | asti yasmād idaṃ karma tasmāt kartâpi nâsty ataḥ
A: Since this `karman` exists neither as arisen from causes nor as sprung from non-causes, / therefore, hence, the agent too does not exist.
B: Since neither arisen from causes nor risen from non-causes / is this `karman`, therefore the agent too does not exist, hence.

### 17.30
Sanskrit: karma cen nâsti kartā ca kutaḥ syāt karmajaṃ phalam | asaty atha phale bhoktā kuta eva bhaviṣyati
A: If there is no `karman` and no agent, whence would there be the fruit born of `karman`? / And when there is no fruit, whence indeed will there be an experiencer?
B: If there is no `karman` and no agent, whence would there be a fruit born of `karman`? / And when there is no fruit, whence indeed will there be an experiencer?

### 17.31
Sanskrit: yathā nirmitakaṃ śāstā nirmimītârddhisaṃpadā | nirmito nirmimītânyaṃ sa ca nirmitakaḥ punaḥ
A: Suppose the Teacher were to create a created figure by the perfection of supernormal power, / and that created one were in turn to create another created figure.
B: As the Teacher conjures a conjured one by the perfection of supernormal power, / and the conjured one conjures another, and that one in turn is a conjured one,

### 17.32
Sanskrit: tathā nirmitakākāraḥ kartā yat karma tatkṛtam | tadyathā nirmitenânyo nirmito nirmitas tathā
A: So the agent has the form of a created figure, and the `karman` done by him / is like another created figure created by the created one.
B: so the agent has the form of a conjured one, and the `karman` which he does, that is done / just as another conjured one is conjured by a conjured one; so it is.

### 17.33
Sanskrit: kleśāḥ karmāṇi dehāś ca kartāraś ca phalāni ca | gandharvanagarākārā marīcisvapnasaṃnibhāḥ
A: `Kleśas`, `karmans`, bodies, and agents and fruits / have the form of a city of gandharvas, resembling a mirage and a dream.
B: `Kleśas`, `karmans` and bodies, agents and fruits / have the form of a city of gandharvas and resemble a mirage and a dream.

## Chapter 19

### 19.1
Sanskrit: pratyutpanno ’nāgataś ca yady atītam apekṣya hi | pratyutpanno ’nāgataś ca kāle ’tīte bhaviṣyataḥ
A: If the present and the future do indeed depend on the past, / the present and the future will exist in past time.
B: If the present and the future are indeed relative to the past, / the present and the future will be in the past time.

### 19.2
Sanskrit: pratyutpanno ’nāgataś ca na stas tatra punar yadi | pratyutpanno ’nāgataś ca syātāṃ katham apekṣya tam
A: If, again, the present and the future are not there, / how would the present and the future be relative to it?
B: If, again, the present and the future do not exist there, / how could the present and the future exist depending on it?

### 19.3
Sanskrit: anapekṣya punaḥ siddhir nâtītaṃ vidyate tayoḥ | pratyutpanno ’nāgataś ca tasmāt kālo na vidyate
A: Again, without being relative to the past, the establishment of those two is not found; / therefore the present and the future time is not found.
B: Again, the establishment of the two is not found without depending on the past; / therefore present and future time are not found.

### 19.4
Sanskrit: etenaîvâvaśiṣṭau dvau krameṇa parivartakau | uttamādhamamadhyādīn ekatvādīṃś ca lakṣayet
A: By just this, one should mark the remaining two, rotated in turn, / and the highest, the lowest, the middle and so on, and oneness and so on.
B: By this very method, taking their turns in sequence, one should mark the remaining two, / and the highest, the lowest, the middle and so on, and oneness and so on.

### 19.5
Sanskrit: nâsthito gṛhyate kālaḥ sthitaḥ kālo na vidyate | yo gṛhyetâgṛhītaś ca kālaḥ prajñapyate katham
A: A non-enduring time is not grasped; an enduring time is not found / which might be grasped; and how is an ungrasped time designated?
B: A time that does not endure is not grasped; an enduring time that could be grasped is not found; / and how is a time that is not grasped designated?

### 19.6
Sanskrit: bhāvaṃ pratītya kālaś cet kālo bhāvād ṛte kutaḥ | na ca kaścana bhāvo ’sti kutaḥ kālo bhaviṣyati
A: If time is dependent on an existent, whence is time without an existent? / And no existent at all exists; whence will time be?
B: If time is contingent on an existent, whence time without an existent? / And there is no existent whatever; whence will there be time?

## Chapter 20

### 20.1
Sanskrit: hetoś ca pratyayānāṃ ca sāmagryā jāyate yadi | phalam asti ca sāmagryāṃ sāmagryā jāyate katham
A: If it is born from the assemblage of the primary cause and of the causes, / and the fruit exists in the assemblage, how is it born from the assemblage?
B: If the fruit is born from the assemblage of the primary cause and the causes, / and it exists in the assemblage, how is it born from the assemblage?

### 20.2
Sanskrit: hetoś ca pratyayānāṃ ca sāmagryā jāyate yadi | phalaṃ nâsti ca sāmagryāṃ sāmagryā jāyate katham
A: If the fruit is born from the assemblage of the primary cause and the causes, / and it does not exist in the assemblage, how is it born from the assemblage?
B: If it is born from the assemblage of the primary cause and of the causes, / and the fruit does not exist in the assemblage, how is it born from the assemblage?

### 20.3
Sanskrit: hetoś ca pratyayānāṃ ca sāmagryām asti cet phalam | gṛhyeta nanu sāmagryāṃ sāmagryāṃ ca na gṛhyate
A: If the fruit exists in the assemblage of the primary cause and of the causes, / surely it would be grasped in the assemblage; and in the assemblage it is not grasped.
B: If the fruit exists in the assemblage of the primary cause and the causes, / surely it would be grasped in the assemblage; and it is not grasped in the assemblage.

### 20.4
Sanskrit: hetoś ca pratyayānāṃ ca sāmagryāṃ nâsti cet phalam | hetavaḥ pratyayāś ca syur ahetupratyayaiḥ samāḥ
A: If the fruit does not exist in the assemblage of the primary cause and the causes, / the primary causes and the causes would be the same as what are not primary causes and causes.
B: If the fruit does not exist in the assemblage of the primary cause and of the causes, / the primary causes and the causes would be equal to what are not primary causes and not causes.

### 20.5
Sanskrit: hetuṃ phalasya dattvā ca yadi hetur nirudhyate | yad dattaṃ yan nirudhaṃ ca hetor ātmadvayaṃ bhavet
A: And if the primary cause ceases after giving the primary cause to the fruit, / the primary cause would have a double self: the one given and the one that has ceased.
B: And if the primary cause, having given the primary cause to the fruit, ceases, / what is given and what has ceased would be two selves of the primary cause.

### 20.6
Sanskrit: hetuṃ phalasyâdattvā ca yadi hetur nirudhyate | hetau niruddhe jātaṃ tat phalam āhetukaṃ bhavet
A: And if the primary cause ceases without giving the primary cause to the fruit, / that fruit, born when the primary cause has ceased, would be without a primary cause.
B: And if the primary cause ceases without having given the primary cause to the fruit, / that fruit, born when the primary cause has ceased, would be without a primary cause.

### 20.7
Sanskrit: phalaṃ sahaîva sāmagryā yadi prādurbhavet punaḥ | ekakālau prasajyete janako yaś ca janyate
A: If, again, the fruit should appear just together with the assemblage, / it follows that the generator and what is generated are simultaneous.
B: If, again, the fruit appeared indeed together with the assemblage, / it follows that the producer and what is produced are of one time.

### 20.8
Sanskrit: pūrvam eva ca sāmagryāḥ phalaṃ prādurbhaved yadi | hetupratyayanirmuktaṃ phalam āhetukaṃ bhavet
A: And if the fruit appeared indeed before the assemblage, / the fruit, apart from primary cause and causes, would be without a primary cause.
B: And if the fruit should appear even before the assemblage, / the fruit, freed of primary cause and causes, would be without a primary cause.

### 20.9
Sanskrit: niruddhe cet phalaṃ hetau hetoḥ saṃkramaṇaṃ bhavet | pūrvajātasya hetoś ca punarjanma prasajyate
A: If, when the primary cause has ceased, the fruit were a transference of the primary cause, / then a second birth of the primary cause born before follows.
B: If, when the primary cause has ceased, the fruit were the transference of the primary cause, / it follows that a primary cause born before is born again.

### 20.10
Sanskrit: janayet phalam utpannaṃ niruddho ’staṃgataḥ katham | hetus tiṣṭhann api kathaṃ phalena janayed vṛtaḥ
A: How could one that has ceased and gone to rest produce an arisen fruit? / And how could a primary cause, even while it endures, produce it when enveloped by the fruit?
B: How could a ceased, vanished [primary cause] generate the arisen fruit? / How could the primary cause, even while standing, enveloped by the fruit, generate [it]?

### 20.11
Sanskrit: athâvṛtaḥ phalenâsau katamaj janayet phalam | na hy adṛṣṭvā ca dṛṣṭvā ca hetur janayate phalam
A: But if that one is not enveloped by the fruit, which fruit would it generate? / For the primary cause generates the fruit neither without having seen nor having seen [it].
B: But if it is not enveloped by the fruit, which fruit would it produce? / For a primary cause does not produce a fruit either without having seen it or having seen it.

### 20.12
Sanskrit: nâtītasya hy atītena phalasya saha hetunā | nâjātena na jātena saṃgatir jātu vidyate
A: For of a past fruit, with a past primary cause, / with an unborn one, with a born one, no coming together is ever found.
B: For a meeting of a past fruit with a past primary cause, / or with an unborn one, or with a born one, is never found.

### 20.13
Sanskrit: nâjātasya hy ajātena phalasya saha hetunā | nâtītena na jātena saṃgatir jātu vidyate
A: For a meeting of an unborn fruit with an unborn primary cause, / or with a past one, or with a born one, is never found.
B: For of an unborn fruit, with an unborn primary cause, / with a past one, with a born one, no coming together is ever found.

### 20.14
Sanskrit: na jātasya hi jātena phalasya saha hetunā | nâjātena na naṣṭena saṃgatir jātu vidyate
A: For of a born fruit, with a born primary cause, / with an unborn one, with a perished one, no coming together is ever found.
B: For a meeting of a born fruit with a born primary cause, / or with an unborn one, or with a perished one, is never found.

### 20.15
Sanskrit: asatyāṃ saṃgatau hetuḥ kathaṃ janayate phalam | satyāṃ vā saṃgatau hetuḥ kathaṃ janayate phalam
A: When there is no coming together, how does the primary cause generate the fruit? / Or when there is a coming together, how does the primary cause generate the fruit?
B: When there is no meeting, how does a primary cause produce a fruit? / Or when there is a meeting, how does a primary cause produce a fruit?

### 20.16
Sanskrit: hetuḥ phalena śūnyaś cet kathaṃ janayate phalam | hetuḥ phalenâśūnyaś cet kathaṃ janayate phalam
A: If the primary cause is empty of the fruit, how does it generate the fruit? / If the primary cause is not empty of the fruit, how does it generate the fruit?
B: If the primary cause is empty of the fruit, how does it produce the fruit? / If the primary cause is not empty of the fruit, how does it produce the fruit?

### 20.17
Sanskrit: phalaṃ nôtpatsyate ’śūnyam aśūnyaṃ na nirotsyate | aniruddham anutpannam aśūnyaṃ tad bhaviṣyati
A: A non-empty fruit will not arise; a non-empty one will not cease; / that non-empty one will be unceased, unarisen.
B: A fruit that is not empty will not arise; one that is not empty will not cease; / being not empty, it will be unceased and unarisen.

### 20.18
Sanskrit: katham utpatsyate śūnyaṃ kathaṃ śūnyaṃ nirotsyate | śūnyam apy aniruddhaṃ tad anutpannaṃ prasajyate
A: How will the empty arise? How will the empty cease? / It follows that the empty too is unceased and unarisen.
B: How will an empty one arise? How will an empty one cease? / It follows that that empty one too is unceased, unarisen.

### 20.19
Sanskrit: hetoḥ phalasya caîkatvaṃ na hi jātûpapadyate | hetoḥ phalasya cânyatvaṃ na hi jātûpapadyate
A: For the oneness of primary cause and fruit is never possible; / for the otherness of primary cause and fruit is never possible.
B: For oneness of the primary cause and the fruit is never possible; / for otherness of the primary cause and the fruit is never possible.

### 20.20
Sanskrit: ekatve phalahetvoḥ syād aikyaṃ janakajanyayoḥ | pṛthaktve phalahetvoḥ syāt tulyo hetur ahetunā
A: Given oneness of fruit and primary cause, there would be identity of generator and generated; / given separateness of fruit and primary cause, the primary cause would be equal to what is not a primary cause.
B: If fruit and primary cause were one, the producer and the produced would be identical; / if fruit and primary cause were separate, a primary cause would be equal to what is not a primary cause.

### 20.21
Sanskrit: phalaṃ svabhāvasadbhūtaṃ kiṃ hetur janayiṣyati | phalaṃ svabhāvāsadbhūtaṃ kiṃ hetur janayiṣyati
A: What fruit that truly exists by `svabhāva` (intrinsic nature) will a primary cause generate? / What fruit that does not truly exist by `svabhāva` will a primary cause generate?
B: How will a primary cause produce a fruit that really exists by `svabhāva` (intrinsic nature)? / How will a primary cause produce a fruit that does not really exist by `svabhāva`?

### 20.22
Sanskrit: na câjanayamānasya hetutvam upapadyate | hetutvānupapattau ca phalaṃ kasya bhaviṣyati
A: And what is not producing cannot possibly be a primary cause; / and when being a primary cause is not possible, of what will there be a fruit?
B: And being a primary cause is not possible for one that is not generating; / and when being a primary cause is not possible, whose will the fruit be?

### 20.23
Sanskrit: na ca pratyayahetūnām iyam ātmānam ātmanā | yā sāmagrī janayate kathaṃ janayate phalam
A: And this assemblage of the causes and primary causes does not [generate] itself by itself; / the assemblage that does not generate [itself]: how does it generate the fruit?
B: And this assemblage of causes and primary causes, which does not produce itself by itself: / how does it produce a fruit?

### 20.24
Sanskrit: na sāmagrīkṛtaṃ tasmān nâsāmagrīkṛtaṃ phalam | asti pratyayasāmagrī kuta eva phalaṃ vinā
A: There is no fruit made by an assemblage, and therefore none made by a non-assemblage; / and without a fruit, whence indeed an assemblage of causes?
B: Not made by an assemblage, therefore not made by a non-assemblage, is the fruit; / how at all is there an assemblage of causes without a fruit?
