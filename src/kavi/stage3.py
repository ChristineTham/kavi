"""Stage 3: line 4 of the interlinear, made from Stage 1's free translation by surgical edits grounded on Stage 2, as an agentic loop.

Design D6 (2026-11-21), in the author's words: "Please improve Stage 3 so edits are always surgical - it never rewrites the translation", and "What I meant by
surgical edit is that Stage 3 reads Stage 2 output, so a change must be grounded on a grammatical or word meaning issue specifically identified by Stage 2"; "the
translation can be large - up to the whole text. so surgical edits can be complete sentences". (D1 to D3 were rejected under the author's rule that Stage 3 must be
objectively better than Stage 1; D4 passed it, but its first step was a draft that wrote every sentence anew, so that nothing but the prompt tied a change to Stage 2;
D5 had the model give the words to find and to replace, which it got wrong in two edits of six, and showed the judge each edit's reasons, which the judge then followed.)

* **The text is Stage 1's own.** One short call without thinking copies, for each numbered sentence, the words of the free translation that render it; the code takes those
  words from Stage 1's text itself, character for character (``own_words``), and refuses a copy that does not stand there. A sentence the analysis does not contradict is
  Stage 1's sentence, unchanged: there is no draft. Of the lines a reply gives for a sentence, the first that stands in the translation is taken (``copy_candidates``: a
  model may argue on after its list), and no word of the translation is left out: words that no copy took go to a sentence by their place (``cover``).
* **A sentence of the translation divided between two numbered sentences is decided as one** (iteration 6; ``joined_runs``): the model is told so under each part, an edit
  that breaks the sentence at the join is put back (``seam_ok``), and the judge is given the parts together and they are kept or put back together.
* **Every change is grounded on Stage 2.** The model is given the whole source text, Stage 1's whole translation and, for every sentence, its source line carrying Stage 1's
  hints, Stage 2's analysis (each word with its dictionary form, its grammar and its meaning in that form), the ``Check:`` lines the code draws from that analysis, the
  sentence of the translation (``Translation:``) and the problems the code's checks found in it. It answers with a list of edits, each naming its sentence, the WORD of the
  original it rests on, whether the issue is one of grammar or of meaning, the fault (what the analysis shows for that word and what the sentence says instead), and the
  sentence with the mend made. The code refuses an edit that names no word of that sentence's analysis (``grounds``) or neither its grammar nor its meaning (``issue_of``):
  a change with no ground in Stage 2 is not made. English that is sound but could be put differently is no ground.
* **The code works out what an edit changed** (``changed_span``): the words of the sentence before that are gone and the words that stand for them, kept with the edit. The
  size of an edit follows its fault, a word, a phrase or a complete sentence (the translation is the whole text, and one sentence of it is a small part); the report says
  how many sentences were edited, in how many more than half the words changed, and what share of the translation's words Stage 3 replaced.
* **A sentence the free translation left out** is written from its analysis; it is counted and reported.
* **The checks, the judge and the loop.** The code's checks run on every edited sentence; besides the checks of D3 and D4 they find a meaning the sentence had as often as
  the analysis has words for it and now has less often (``lost_renderings``: an edit that drops an item). An edited sentence with more problems than the sentence before is
  put back unjudged. For the others a judge is asked which is better, the sentence before or the edited one, seeing the analysis and the problems of each but not the edit's
  reasons: the edited sentence is kept if the judge prefers it, or finds them the same and it has fewer problems. A sentence whose edit was put back is told to the model
  once, with the reason, and asked again. Then only the sentences that still have a problem (or such a note) go to the edit call again. The loop stops when no sentence has
  one or nothing was kept; ``Settings.stage3_passes`` is the backstop on those further passes, reported if hit, and 0 runs the first edit pass alone, unjudged. Every edit,
  its ground, what it changed, every refusal and every verdict is kept (``stage3.edits.json``, ``stage3.passes.json``).

Python reads the lines by their numbers and builds the interlinear from them. Nothing here reads a reference translation: Stage 3 needs only the text, Stage 1, Stage 2,
the lexicon and the rules. Its checks are warnings in the report; the problems of the loop above ask the model for an edit, for the sentence that has one.
"""

from __future__ import annotations

import difflib
import re
import time
import unicodedata
from collections import Counter
from dataclasses import dataclass, field

from .chunks import CannotHalve, output_budget, pass_cost, plan, run_pass
from .interlinear import _json_objects, modern
from .language import LANGUAGE
from .lint import dictionary_leak
from .models import strip_wrapper
from .segment import placeholders_ok
from .stage1 import SECTIONS, block_groups, hints_for, marked_line, plain_line, plain_text, sections_text

LEAD_RE = re.compile(r"^[\s>*\-•#]*\**\[?")                    # bullets, bold and a bracket before a line's number
VERDICT_RE = re.compile(r"^\W*\[?([^\s\]:]+?)\]?\W*[:\-]?\s*\**(A|B|SAME)\**\b", re.I)


# --------------------------------------------------------------------------------------
# The prompts
# --------------------------------------------------------------------------------------


def mark_titles(units: list) -> None:
    """A heading is a title, and so is a line that only repeats it (the title written again at the head of the text): ``Unit.title``. Such a line takes the free
    translation's English for the title as it stands; the meanings of its words, which Stage 2 gives for them, are not wording for a title (D2's 0.1 and 1.2 copied
    "the condensed matrix" for a bracketed subtitle where the free translation had "Shortened Version")."""
    def letters(u) -> str:
        return re.sub(r"[\W_]+", "", plain_line(u).lower())
    heads = [letters(u) for u in units if u.block.kind == "heading"]
    for u in units:
        n = letters(u)
        u.title = u.block.kind == "heading" or (len(n) >= 4 and any(n in h for h in heads))


FORMULA_ENGLISH = "and so forth up to"       # the English the hints give the word that closes an abbreviated list (``Translator._glosses``)
FORMULA_RE = re.compile(r"\bso forth\b|\bso on\b|\bup to\b|\bthrough to\b|\band the like\b", re.I)


@dataclass(frozen=True)
class Check:
    """One thing line 2 and the lexicon say a sentence's English must show."""
    kind: str                # "formula", "list", "describes", "genitive", "nominative" or "same"
    word: str
    line: str                # as the prompt shows it under the sentence
    need: int = 0            # a list's number of items
    english: str = ""        # a genitive's English, as the analysis gives it
    other: str = ""          # the word the check sets it against: the pronoun that is the object, the nominative that is the subject
    verb: str = ""           # the English of the sentence's verb
    owned: str = ""          # the noun a genitive stands before
    phrase: str = ""         # the English of the genitive with that noun ("the king's son")


def unit_checks(u, hints, tr=None) -> list[Check]:
    """The checks a unit's analysis makes of its English, from line 2 and the lexicon alone (never from line 3's glosses, which can be wrong for a word): the formula that
    closes an abbreviated list, the items of a list compound, and two different words that the analysis gives the same English (it has lost what tells them apart)."""
    if hints is None or u.title:
        return []
    out: list[Check] = []
    for word, english in hints.glossed.get(id(u), []):
        if english == FORMULA_ENGLISH:
            place = formula_place(u, word)
            where = f". It stands {place}: write 'and so forth up to' at that place" if place else ": write 'and so forth up to' where it stands"
            out.append(Check("formula", word, f"`{word}` closes an abbreviated list{where} and nowhere else, keep every item that stands before it and after it, and repeat "
                                              f"the negation after it ('… no A, and so forth up to no Z')."))
    for word, parts in hints.fused.get(id(u), []):
        for shown in parts:
            if "+" in shown:
                n = shown.count("+") + 1
                out.append(Check("list", word, f"`{word}` is a list of {n} items: write {n} separate items, in the text's order, none left out, the last as one more item and not "
                                               f"the thing the others describe.", n))
    lang = LANGUAGE["name"]
    words = [t for t in u.tokens if not t.punct and t.first is not None]
    genders_of = getattr(getattr(tr, "dpd", None), "member_genders", None)
    listed = {w for w, parts in hints.fused.get(id(u), []) for shown in parts if "+" in shown}
    for t in words:                                    # a nominative compound whose last member is a noun of another gender describes a person or a thing (a bahuvrīhi)
        f, word = t.first, modern(t.surface)
        head = f.headword
        if (genders_of is not None and f.kind == "noun" and f.case == "nom" and len(f.members) >= 2 and "na" not in f.members and f.gender in ("masc", "fem", "nt")
                and word not in listed and not (head is not None and head.kind in ("name", "honorific"))):
            nouns = genders_of(f.members[-1]) - {"adj"}                   # the last member as a noun: of another gender than the compound's ending, it describes (a participle or an adjective alone does not)
            if nouns and f.gender not in nouns:
                out.append(Check("describes", word, f"`{word}` is a compound that describes a person or a thing ('one whose …', 'having … as …'): write 'he has …', 'whose … is …' or "
                                                    f"'having … as …', never 'is' followed by the bare noun and never the members in the {lang} order.", english=t.gloss or ""))
    for i, t in enumerate(words):                      # a genitive beside a nominative is not the subject
        f, word = t.first, modern(t.surface)
        subjects = [o for o in words if o is not t and o.first.kind == "noun" and o.first.case == "nom"]
        if f.kind == "noun" and f.case == "gen" and subjects:
            verb = next((o.gloss for o in words if o.first.kind == "verb" and o.gloss), "")
            after = words[i + 1].first if i + 1 < len(words) else None
            owned = modern(words[i + 1].surface) if after is not None and after.kind == "noun" and after.case and after.case != "gen" else ""      # the possessor stands before what it owns
            whose, thing = re.match(r"^of\s+(.+)$", (t.gloss or "").strip(), re.I), re.sub(r"^(?:the|a|an)\s+", "", (words[i + 1].gloss or "").strip(), flags=re.I) if owned else ""
            phrase = f"{whose.group(1)}'s {thing}" if owned and whose and thing else ""                 # the English to write, from the two words' meanings
            out.append(Check("genitive", word, f"`{word}` is in the genitive ('of …' or '…'s'): it is not the subject of the verb."
                                               + (f" It belongs to the noun next to it, `{owned}`" + (f": '{phrase}'." if phrase else ".") if owned else ""),
                             english=t.gloss or "", other=modern(subjects[0].surface), verb=verb, owned=owned, phrase=phrase))
    verbs = [t.first for t in words if t.first.kind == "verb"]
    for j, t in enumerate(words):                      # a nominative noun before an accusative pronoun, with no finite verb of its number, is no subject and no object
        g = t.first
        if g.kind != "pron" or g.case != "acc" or not verbs:
            continue
        for back in range(j - 1, max(j - 4, -1), -1):
            f = words[back].first
            if f.kind == "noun" and f.case == "nom" and f.number == g.number and (not f.gender or not g.gender or f.gender == g.gender):
                if all(v.number and v.number != f.number for v in verbs):
                    name = modern(words[back].surface)
                    out.append(Check("nominative", name, f"`{name}` is nominative and cannot be the object of the verb: it is a sentence by itself ('there are …'), and `{modern(t.surface)}` "
                                                         f"after it is the object.", other=modern(t.surface)))
                break
    same: dict[str, list[tuple[str, str]]] = {}
    for t in u.tokens:
        gloss = "" if t.punct else t.gloss.strip().lower()
        if len(gloss.split()) >= 2:
            lemma = modern((t.parse.lemma if t.parse else "") or t.surface).lower()
            same.setdefault(gloss, []).append((lemma, modern(t.surface)))
    for gloss, pairs in same.items():
        seen_lem: set[str] = set()
        seen_surf: set[str] = set()
        distinct: list[str] = []
        for lem, surf in pairs:
            if lem not in seen_lem and surf.lower() not in seen_surf:
                seen_lem.add(lem)
                seen_surf.add(surf.lower())
                distinct.append(surf)
        if len(distinct) >= 2:
            out.append(Check("same", distinct[0], "the analysis gives " + " and ".join(f"`{w}`" for w in distinct) + f" the same English ('{gloss}'), but they are different words: "
                                                  "look at them in the original and show how they differ."))
    return out


THERE_RE = re.compile(r"\bthere\s+(?:is|are|was|were)\b", re.I)
PREPOSITIONS = {"of", "to", "for", "by", "from", "with", "in", "on", "at", "among", "upon", "towards", "toward", "through", "under", "over", "about", "against", "into", "onto", "than",
                "beyond", "within", "without", "above", "below", "before", "after", "between", "concerning", "regarding", "throughout", "across", "beside", "near"}


def genitive_as_subject(text: str, english: str) -> bool:
    """Whether the English of a genitive word stands in a sentence as if it were the subject: it is there, and nowhere with a preposition within the six words before
    it (in the same clause), a possessive ending on it, or a 'has/have/possesses' construction after it. The English is the last word of the analysis's meaning for the word
    ('of the bodhisattva': bodhisattva). False when the sentence does not have that word: nothing can be told then. (D6 iteration 1: the genitive Check line was read and
    passed over; a problem line is acted on.)"""
    named = [w for w in words_of(re.sub(r"['’]s\b", "", english)) if w not in GLOSS_STOP]
    if not named:
        return False
    head, found = stem(named[-1]), False
    for m in re.finditer(r"[^\W_]+(?:['’-][^\W_]+)*", text):
        token = m.group(0).lower()
        bare = re.sub(r"['’]s$|s['’]$", "", token)
        if stem(bare) != head:
            continue
        found = True
        before_clause = re.split(r"[,;:.!?—–]", text[:m.start()])[-1]
        after_clause = re.split(r"[,;:.!?—–]", text[m.end():])[0]
        if (bare != token
                or any(w in PREPOSITIONS for w in words_of(before_clause)[-6:])
                or any(w in ("has", "have", "had", "possesses", "possess") for w in words_of(after_clause)[:3])):
            return False
    return found


def describes_as_noun(text: str, english: str) -> bool:
    """Whether a sentence writes a describing compound as 'is' with the bare noun ('he is the final extinguishment' for one whose end is extinguishment): the compound's
    English, as the analysis gives it, right after a form of 'to be' and its article. 'There is …' says that a thing exists and is not meant. (D6 iteration 3 kept such a
    sentence: the Check line forbids the form, and a Check line alone is passed over.)"""
    words = words_of(re.sub(r"^(?:of\s+)?(?:the\s+|a\s+|an\s+)?", "", english.strip().lower()))
    if not words:
        return False
    plain = re.sub(r"\s+", " ", text.lower().replace("`", ""))
    return re.search(r"(?<!there )\b(?:is|are|was|were)\s+(?:the\s+|a\s+|an\s+)?" + r"\s+".join(map(re.escape, words)) + r"(?![\w-])", plain) is not None


def check_met(c: Check, text: str, rank: int = 0) -> bool:
    """Whether the code can see that a sentence already shows what a Check line asks. Such a line is not shown: shown, a model takes it for an order and rewords a sound
    sentence (D6 iteration 4's 6.1: "I'll leave it unless strictly required. But let's be safe."). ``rank`` is a list Check's place among the sentence's lists, the longest
    first. A check the code cannot test (two words given the same English) is never met."""
    if not text.strip():
        return False
    if c.kind == "formula":
        return bool(FORMULA_RE.search(text))
    if c.kind == "list":
        sizes = list_sizes(text)
        return rank < len(sizes) and sizes[rank] >= c.need
    if c.kind == "nominative":
        return bool(THERE_RE.search(text))
    if c.kind == "genitive":                           # its English stands in the sentence, and not as the subject
        named = [w for w in meaning_parts(c.english)]
        return bool(named) and family(named[-1]) in meaning_words(text) and not genitive_as_subject(text, c.english)
    if c.kind == "describes":                          # the English of every part of the compound, not as 'is' with the bare noun and not in a 'there is …' clause
        need = set(meaning_words(re.sub(r"^(?:of\s+)?(?:the\s+|a\s+|an\s+)?", "", c.english.strip().lower())))
        if not need or not need <= set(meaning_words(text)) or describes_as_noun(text, c.english):
            return False
        return not any(THERE_RE.search(clause) and need <= set(meaning_words(clause)) for clause in re.split(r"[,;:.!?—–]", text))
    return False


def formula_place(u, word: str) -> str:
    """Where the word that closes an abbreviated list stands in its sentence, in words for a Check line: ``between `a` and `b```, the word before it and the word after it
    (with the negation that follows it). Empty when the word is not one of the sentence's own words. D5's 7.1 wrote the formula in place of four items that stand before it."""
    words = [modern(t.surface) for t in u.tokens if not t.punct]
    at = next((i for i, w in enumerate(words) if w.lower() == word.lower()), None)
    if at is None:
        return ""
    before = words[at - 1] if at else ""
    after = " ".join(words[at + 1:at + 3]) if at + 1 < len(words) and words[at + 1].lower() in ("na", "no", "mā") else " ".join(words[at + 1:at + 2])
    if before and after:
        return f"between `{before}` and `{after}`"
    return f"after `{before}`" if before else (f"before `{after}`" if after else "")


def list_sizes(text: str) -> list[int]:
    """The number of items in each clause of a sentence, the largest first: the parts of a clause between commas, 'and' and 'or' (a lenient count: an item that holds an
    'and' counts twice)."""
    return sorted((len([p for p in re.split(r",|\band\b|\bor\b", clause) if re.search(r"\w", p)]) for clause in re.split(r"[;:.!?]", text)), reverse=True)


def longest_list(text: str) -> int:
    return (list_sizes(text) or [0])[0]


COPIED = "the sentence writes the analysis's meaning"            # how the problem of a copied meaning begins
ADDS = ("the sentence does not say 'and so forth up to'", "the sentence has no English for `")       # how the problems begin whose mend only adds words: a formula, a word left out
ADDS_MAY_TAKE = 3                                                # the words such a mend may take out of the sentence (the join of the added words)

GLOSS_STOP = {"the", "a", "an", "of", "to", "in", "on", "by", "for", "from", "with", "and", "or", "is", "are", "as", "at", "that", "this", "it", "its", "be", "not", "no"}


def copied_glosses(tr, u, text: str, baseline: str | None) -> list[str]:
    """The analysis's meaning of a word (two words or more, not a glossary rendering) written word for word in a sentence where the free translation's own sentence has
    other words: D3's 4.3 ("that rūpa is thus shaped": Stage 2's gloss of tadrūpam) and 6.1 ("of emptiness characteristic")."""
    if not baseline or u.title:
        return []
    renderings = {v.lower() for v in tr.s.glossary_map.values() if v}
    low, base = text.lower(), baseline.lower()
    out = []
    for t in u.tokens:
        if t.punct or not t.gloss:
            continue
        g = re.sub(r"\s*\(.*?\)\s*", " ", re.sub(r"^(?:the|a|an)\s+", "", t.gloss.strip().lower())).strip(" ,;.")
        words = g.split()
        if len(words) < 2 or g in renderings or not any(len(w) >= 4 and w not in GLOSS_STOP for w in words):
            continue
        own = {modern(x).lower() for x in (t.surface, t.parse.lemma or "")} | {stem(modern(x).lower()) for x in (t.surface, t.parse.lemma or "")}
        if all(w in GLOSS_STOP or w in PREPOSITIONS or w in own or stem(w) in own for w in words):     # the word itself, untranslated, with its case word ("of the bodhisattva")
            continue
        pat = r"(?<![\w`])" + r"\s+".join(map(re.escape, words)) + r"(?![\w`])"
        if re.search(pat, low) and not re.search(pat, base):
            out.append(f"{COPIED} '{g}' (for `{modern(t.surface)}`) word for word where the free translation's sentence has other words: keep the free "
                       f"translation's words there unless they say something the original does not.")
    return list(dict.fromkeys(out))


def stem(word: str) -> str:
    """An English word without its plural ending, for counting a meaning's words."""
    if len(word) > 5 and word.endswith(("ches", "shes", "sses", "xes")):
        return word[:-2]
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "y"
    return word[:-1] if len(word) > 3 and word.endswith("s") and not word.endswith("ss") else word


def family(word: str) -> str:
    """One word in its forms, for counting a meaning's words: its first five letters when it is longer (practising, practice; characterised, characteristic), else its stem.
    (The final run on qwen put a right mend back because 'engaged in the practice of' was not seen to hold 'practising'.)"""
    return word[:5] if len(word) > 5 else stem(word)


def meaning_parts(text: str) -> list[str]:
    """The words of an English text that carry meaning, as they stand (lower case): a possessive is the word itself ("the bodhisattva's") and a hyphened word its parts."""
    bare = (re.sub(r"['’]s?$", "", part) for w in words_of(text) for part in w.split("-"))
    return [w for w in bare if len(w) >= 4 and w not in GLOSS_STOP]


def meaning_words(text: str) -> Counter:
    """The words of an English text that carry meaning, each by its family, with how often it stands there."""
    return Counter(family(w) for w in meaning_parts(text))


def lost_renderings(u, text: str, baseline: str | None) -> list[str]:
    """An English word that the free translation's sentence has as often as the analysis has words with that meaning, and that an edited sentence has less often: the
    English of a word of the original is gone (D5's 7.1: 'no knowledge, and so forth up to no end of ignorance' for four items, two of them dropped). Only a loss against
    the free translation's own sentence counts, and only up to the number of words the analysis has for the meaning, so a wrong meaning in the analysis flags nothing."""
    if not baseline or u.title or text == baseline:
        return []
    before, after = meaning_words(baseline), meaning_words(text)
    word_of = {family(w): w for w in reversed(meaning_parts(baseline))}       # each family by the first word of the sentence that has it
    has: dict[str, list[str]] = {}
    for t in u.tokens:
        if not t.punct and t.gloss:
            for w in meaning_words(t.gloss):
                has.setdefault(w, []).append(modern(t.surface))
    out = []
    for w, n in before.items():
        words = list(dict.fromkeys(has.get(w, [])))
        need = min(n, len(has.get(w, [])))
        if after.get(w, 0) < need:
            out.append(f"the sentence has '{word_of.get(w, w)}' {after.get(w, 0)} time(s), where the free translation's sentence has it {n} time(s) and the analysis has {len(has[w])} word(s) "
                       f"with that meaning ({', '.join(f'`{x}`' for x in words)}): the English of a word of the original is gone. Keep every word and every item the sentence had.")
    return out


def added_renderings(u, text: str, baseline: str | None) -> list[str]:
    """An English word that an edited sentence has more often than the analysis has words with that meaning, and more often than the free translation's sentence has it: an
    item is said twice (D6 iteration 2's 7.1: '… and so forth up to no ageing and death; there is no ageing and death and no end of ageing and death', three times for two
    words). Only words the analysis has a meaning for are counted, so the words of a formula or of the English's own grammar flag nothing."""
    if not baseline or u.title or text == baseline:
        return []
    before, after = meaning_words(baseline), meaning_words(text)
    word_of = {family(w): w for w in reversed(meaning_parts(text))}
    has: dict[str, list[str]] = {}
    for t in u.tokens:
        if not t.punct and t.gloss:
            for w in meaning_words(t.gloss):
                has.setdefault(w, []).append(modern(t.surface))
    out = []
    for w, n in after.items():
        k = len(has.get(w, []))
        if k and n > max(before.get(w, 0), k):
            out.append(f"the sentence has '{word_of.get(w, w)}' {n} time(s), where the analysis has {k} word(s) with that meaning and the free translation's sentence has it "
                       f"{before.get(w, 0)} time(s): something is said twice. Say each word and each item once.")
    return out


def problems_of(tr, u, text: str, hints, baseline: str | None = None) -> list[str]:
    """What a check finds wrong in a unit's English, each in words the refine can act on. Only what line 2 and the lexicon settle: the formula that closes an abbreviated
    list is not said, a list has fewer items than its members, and the checks of ``warnings_for`` (a lost negation, a source word left, a describing word of address not in
    its form …); not the particles' English, which a sentence may render by its tense (sma) and which the warnings report."""
    if u.title:
        return []
    out = []
    checks = unit_checks(u, hints, tr)
    sizes = list_sizes(text)
    lists = sorted((c for c in checks if c.kind == "list"), key=lambda c: -c.need)
    for c in checks:
        if c.kind == "formula" and not FORMULA_RE.search(text):
            place = formula_place(u, c.word)
            out.append(f"the sentence does not say 'and so forth up to' for `{c.word}`" + (f", which stands {place}: add it at that place" if place else ": add it where the word stands")
                       + ", keep every item before it and after it, and repeat the negation after it.")
    for i, c in enumerate(lists):                      # each list compound needs a list of its own in the sentence, the longest for the longest
        have = sizes[i] if i < len(sizes) else 0
        if have < c.need:
            out.append(f"`{c.word}` is a list of {c.need} items and the sentence has no list of that many for it (its longest remaining list has {have}): write all {c.need}, none left out.")
    for c in checks:
        if c.kind == "nominative" and not THERE_RE.search(text):
            out.append(f"`{c.word}` is nominative with no verb of its own, and the sentence does not write it as a sentence by itself: write 'there are …' for it, and keep "
                       f"`{c.other}` as the object of the verb.")
        if c.kind == "describes" and describes_as_noun(text, c.english):
            out.append(f"`{c.word}` describes a person or a thing, and the sentence writes it as 'is' with the bare noun: write 'he has …', 'whose … is …' or 'having … as …'.")
        if c.kind == "genitive" and genitive_as_subject(text, c.english):
            who = f"the nominative `{c.other}`" if c.other else "'he' or 'one'"
            whose = (f"the noun it belongs to, `{c.owned}`" + (f" ('{c.phrase}')" if c.phrase else "")) if c.owned else "the noun it belongs to"
            out.append(f"`{c.word}` is genitive and the sentence writes it as the subject: write it as '…'s' or 'of …' with {whose}; the one who "
                       f"{c.verb or 'acts'} is {who}.")
    out += copied_glosses(tr, u, text, baseline)
    out += lost_renderings(u, text, baseline)
    out += added_renderings(u, text, baseline)
    out += [w for w in warnings_for(tr, u, text) if not w.startswith(("particle not rendered", GLOSS_LEAK))]       # a word gloss is not the sentence's to mend
    return out


def count_problems(problems: list[str]) -> int:
    """How many things are wrong: a problem that names several source words left in the English counts each."""
    return sum(len(p.split(": ", 1)[1].split(", ")) if p.startswith("source word left") else 1 for p in problems)


def unit_block(tr, u, hints=None, current: dict[str, str] | None = None, problems: dict[str, list[str]] | None = None, sentence: str | None = None,
               joins: dict[str, str] | None = None) -> str:
    """One sentence as Stage 3 is shown it: its number (marked when it is a heading, a title or a verse line) and its source line (with the hints that stand on the words, as
    Stage 1 had them), then each word with its dictionary form, its grammar and its meaning in that form, as Stage 2 chose them, then the Check lines; and, when ``current`` is
    given, the sentence of the translation that renders it (``Translation:``) with the problems a check found in it. A Check line that the sentence (``current``'s, or the
    ``sentence`` given: the judge's A) already satisfies is not shown. A title is not analysed and is never edited."""
    mark = " (heading)" if u.block.kind == "heading" else (" (title)" if u.title else (" (verse line)" if u.verse else ""))
    shown = marked_line(u, hints, {"names", "address"}) if hints is not None and not u.kept and not u.title else tr._shown(u)
    lines = [f"[{u.number}]{mark} {shown}"]
    if u.title:                                        # a title with its words is shown alone; one the free translation left out is to be written, like any other
        if current is not None and not current.get(u.number):
            lines.append("  Translation: (none)")
            lines += ["  Problem: " + x for x in (problems or {}).get(u.number, [])]
        return "\n".join(lines)
    for t in u.tokens:
        if t.punct:
            continue
        p = t.parse
        form = "not in the dictionary" if p.kind == "unknown" else f"{p.lemma} ({p.describe()})"
        lines.append(f"  {modern(t.surface)} — {form} — {t.gloss}")
    checks = unit_checks(u, hints, tr)
    tested = sentence if sentence is not None else (current.get(u.number) if current is not None else None)
    if tested:
        lists = sorted((c for c in checks if c.kind == "list"), key=lambda c: -c.need)
        checks = [c for c in checks if not check_met(c, tested, lists.index(c) if c.kind == "list" else 0)]
    lines += ["  Check: " + c.line for c in checks]
    if current is not None:
        lines.append("  Translation: " + (current.get(u.number) or "(none)"))
        if joins and u.number in joins:                    # one sentence of the translation, divided between this numbered sentence and its neighbour
            lines.append("  " + joins[u.number])
        lines += ["  Problem: " + x for x in (problems or {}).get(u.number, [])]
    return "\n".join(lines)


def rules_text(tr, units: list, hints=None) -> str:
    """The rules of Stage 3's English, once for the whole prompt, and the legend of the hints that stand on the source lines."""
    lang = LANGUAGE["name"]
    rules = [
        "Names, titles, honorifics and customary forms of address stay untranslated and bare, as the analysis shows them (never 'the Blessed One', 'venerable', 'O monks'); "
        "a plural takes an English -s. A name or a title stays bare in every case, also where the person is addressed by it: no backticks and no parentheses.",
        "'evaṃ me sutaṃ' / 'evaṃ mayā śrutam' is rendered 'Thus heard by me'. Never use Victorian renderings such as 'enlightenment', 'noble truth', 'clinging' (for upādāna), 'element' (for dhātu or mahābhūta), 'fetters', 'effluents', 'cankers', 'taints', 'aggregates', or 'dependent origination'. Use Australian spelling.",
    ]
    describing = list(dict.fromkeys(f"`{modern(t.surface)}` ({t.gloss})" for u in units for t in u.tokens if t.describing and t.gloss))
    if describing:
        rules.append("Only the words in this list are written in backticks with their English in parentheses, set off by commas, and no other word of the text is ever written so: "
                     + "; ".join(describing) + ". The English listed is a guide: use the word's meaning in the sentence.")
    else:
        rules.append(f"Put no {lang} word in backticks.")
    terms = tr._term_rules(units, skip=set(tr._kept_words([u for u in units if u.source.strip()])))     # a name or title kept bare is no glossary term: one word, one instruction
    if terms:
        rules.append("Doctrinal terms take these renderings (the English rendering alone, never the untranslated word): " + terms + ".")
    if LANGUAGE.get("code") == "sa":
        rules.append("Formulas: 'yāvat' closing an abbreviated list means 'and so forth up to', and a negation after it is repeated ('no A, and so forth up to no Z'). A relative word "
                     "with its answering demonstrative ('yad ... tad') is 'whatever ... that' where the relative stands for a thing, and 'who ... he' for a person. A word in the "
                     "nominative is never the object of an active verb; a nominative phrase with no verb of its own is a sentence by itself ('there are ...').")
    rules.append("Where the original has no subject of its own, or its only nominative is a compound that describes a person ('one whose ...', 'one who has ...'), write the person "
                 "as the subject ('he', 'one whose ...') and the description as what is said of him. A describing phrase never opens a sentence that has no one for it to describe, "
                 "and a description is never written as a bare noun after the verb.")
    if any(u.kept for u in units):
        rules.append("A sentence may contain placeholder markers of the form %%number%% (links, footnote marks, tags): reproduce every one exactly, once, in the same "
                     "position relative to the surrounding words, and never translate, renumber or drop one.")
    text = "Rules:\n" + "\n".join(f"{i}. {r}" for i, r in enumerate(rules, 1))
    if hints is not None:
        legend = [v for v in sections_text(hints, set(SECTIONS) - {"particles", "fused"}).values() if v]
        if legend:
            text += "\n\nThe hints on the source lines:\n" + "\n".join(v.replace("In the text below, ", "In the source lines below, ") for v in legend)
    return text


DISAGREE = ("Where the analysis and the translation disagree about a word, neither wins by default. Look at the original word: if the analysis divides it into the parts it "
            "really has, and its negation, case and number are those of the word, the analysis is right and the translation has a fault there; if the analysis cuts the word at "
            "the wrong place or gives it a neighbour's meaning, the translation's reading stays and there is no fault.")

COPY = ("Below are the numbered sentences of a {lang} text, and a free English translation of the whole text. For each numbered sentence, copy from the translation, exactly as "
        "they are written and unchanged, the words that render it. Never reword, join, shorten or add. Copy whole sentences wherever you can: a numbered sentence takes the "
        "sentence, or the sentences, of the translation that render it, from its first word to its stop. Only where a single sentence of the translation renders two numbered "
        "sentences is it divided between them, at the place where the second begins, each part copied exactly. A line marked heading or title is a title: copy the translation's title for it "
        "(for a line that is one part of the title, that part), each time the text writes it. Where the translation has nothing for a numbered sentence, write `none`. Give each "
        "numbered sentence its own line, starting with its number exactly as shown, and write only the numbered lines.")

EDIT = ("You are given the original {lang} text, a free translation of the whole text, and for every numbered sentence: its source line (with hints on the words), a grammatical "
        "analysis (each word with its dictionary form, its grammar and the dictionary's meaning for it in that form), Check lines drawn from that analysis, and after "
        "`Translation:` the words of the free translation that render it, with any problem a check found in them. You do not rewrite the translation: it stays exactly as it is "
        "wherever it agrees with the analysis. Your task is to compare each sentence of the translation with the analysis of its words, and to mend each place where the sentence "
        "disagrees with it.\n\n"
        "Every change must be grounded on the analysis: on the grammar it gives for a word of the original (its case, number, person, tense or voice, the word it agrees with, the "
        "members of a compound and how they stand to each other, a negation) or on the meaning it gives for a word. What the analysis can show against a sentence: a word made "
        "subject or object against its case; a wrong case relation, agreement, tense or number; a negation lost or added; a word, a particle, a member of a compound or an item of "
        "a list that the analysis has and the sentence leaves out, or a word in the sentence that no word of the analysis gives; a meaning the sentence gets wrong; a glossary "
        "rendering not used, or a rule below broken; something a Check line says the English must show that it does not show; a problem listed under the sentence; English that "
        "is not natural because of such a disagreement (the members of a compound strung together as a row of nouns, words left in the order of the {lang}, a fragment where the "
        "analysis shows a sentence); a sentence that as a whole says something else than its words say in the analysis. A change that no word of the analysis calls for is not "
        "made: English that is sound but that you would have put differently is left alone, and a different English word with the same sense as the analysis's meaning is no "
        "disagreement.\n\n"
        + DISAGREE + "\n\n"
        "Give each mend as an edit with five parts: `n`, the number of the sentence; `word`, the word of the original that the edit is grounded on, written as the analysis shows "
        "it (the first word of its line there); `issue`, `grammar` or `meaning`; `fault`, what the analysis shows for that word and what the sentence says instead; `sentence`, "
        "the sentence with the mend made. Write `sentence` by copying the words after `Translation:` exactly and changing only the words the fault requires, so that the whole "
        "still reads as natural English (where the mend changes what a verb or 'there is / there are' agrees with, change that word too, and keep the pattern of the list the "
        "sentence already has): every other word stays as it is, and every word and every item of a list that the sentence has stays in it. Only where the analysis "
        "shows that the sentence as a whole says something else is it written anew, in natural, idiomatic English, keeping every part of the old one that is right; and a "
        "sentence that has `Translation: (none)` (the free translation left it out) is written from its analysis. Give one edit for each fault; where a sentence has more than "
        "one, each later edit's `sentence` carries the mends of the edits before it. A sentence marked heading or title is never edited (one with `Translation: (none)` is "
        "written). Where the sentence has words for a word but they say another thing than the analysis's meaning (another sense, the opposite, a negation in another "
        "place), give an edit with `issue` `meaning`. A sentence that agrees with its analysis gets no edit, and most sentences get none.\n\n"
        'Answer in JSON, for example {{"edits": [{{"n": "2.1", "word": "udyāne", "issue": "meaning", "fault": "\'in the grove\': the sentence has no words for it", '
        '"sentence": "Then he saw the king in the grove."}}, {{"n": "3.2", "word": "rājānaṃ", "issue": "grammar", "fault": "accusative singular: the king is seen, he does not '
        'see", "sentence": "The minister saw the king."}}]}}, and {{"edits": []}} when no sentence disagrees with its analysis.')

ALIGN = ("Below are the numbered sentences of a {lang} text. For each there is a grammatical analysis (each word with its dictionary form, its grammar and the dictionary's meaning for "
         "it in that form) and, after `Translation:`, the English sentence that renders it. For every word of each sentence's analysis, give the words of the English sentence that "
         "render that word, copied exactly as they stand in the sentence, or `none` when the sentence has no words for it. A particle that the sentence renders by its tense or its "
         "order has `none`. Do not judge whether the rendering is good: only find it. Answer in JSON, one entry for every word, in the order of the analysis: "
         '{{"units": [{{"n": "2.1", "words": [{{"word": "rājānaṃ", "english": "the king"}}, {{"word": "udyāne", "english": "none"}}]}}]}}.')

ALIGN_SCHEMA = {"type": "object", "required": ["units"], "properties": {"units": {"type": "array", "items": {"type": "object", "required": ["n", "words"], "properties": {
    "n": {"type": "string"}, "words": {"type": "array", "items": {"type": "object", "required": ["word", "english"],
                                                                   "properties": {"word": {"type": "string"}, "english": {"type": "string"}}}}}}}}}

NO_ENGLISH = "the sentence has no English for `"               # how the problem of a word with no rendering begins

ISSUES = ("grammar", "meaning")                # what an edit may rest on: the grammar Stage 2 gives a word (line 2 of the interlinear) or its meaning (line 3)

EDIT_SCHEMA = {"type": "object", "required": ["edits"],
               "properties": {"edits": {"type": "array", "items": {"type": "object", "required": ["n", "word", "issue", "fault", "sentence"],
                                                                     "properties": {"n": {"type": "string"}, "word": {"type": "string"}, "issue": {"type": "string", "enum": list(ISSUES)},
                                                                                    "fault": {"type": "string"}, "sentence": {"type": "string"}}}}}}

JUDGE = ("For each numbered sentence below there are two English versions, A and B, of the same {lang} sentence, with the grammatical analysis of its words and the problems that "
         "a check found in each version (none where it found none). B is A with a mend made. You are also given the free translation of the whole text and the translation so "
         "far, for context. Answer two questions about each sentence, each by itself. First, `sound`: is B sound English, a sentence that a reader who does not know {lang} "
         "understands at once? Answer `yes` or `no`. It is `no` when B repeats a word or an item by mistake, when a verb does not agree with its subject, when it is a row of "
         "words or a fragment where A is a sentence, or when a reader has to read it twice. B may be longer, plainer or more exact than A and still be sound: do not answer "
         "`no` because A reads more smoothly. Second, `says`: does B say something of the ORIGINAL sentence that A does not say? Answer `more` when B has a word, an item or a "
         "relation of the original (a subject or an object, a case, a tense, a number, a negation) that A lacks or has wrong; `same` when B says what A says in other words; "
         "`less` when B has lost something of the original that A has, or says something the original does not. The analysis is a help, not the authority: where it "
         "contradicts a version that makes sense, that version wins, and a sense that follows a dictionary meaning into nonsense loses. Answer one line per sentence and "
         "nothing else, in this form, with the full number as shown: `number: sound=yes, says=more`.")

BASELINE_NOTE = " In this call A is the free translation's own sentence for each numbered sentence."

MISSING = "the free translation has no sentence for this one: write it from its analysis"


def _system() -> dict:
    return {"role": "system", "content": f"You are an expert translator of classical {LANGUAGE['name']} Buddhist texts into natural, idiomatic English."}


def _plain(text: str) -> str:
    """A sentence for comparing: no backticks, one space, no capital, no end stop."""
    return re.sub(r"\s+", " ", text.replace("`", "")).strip().strip(".;:,").lower()


def copy_messages(units: list, stage1_text: str, only: list[str] | None = None) -> list[dict]:
    """The prompt of the copy call: the numbered sentences (a title marked) and the free translation; ``only`` restricts it to the sentences still without their words."""
    lang = LANGUAGE["name"]
    mark = lambda u: " (heading)" if u.block.kind == "heading" else (" (title)" if u.title else "")
    numbered = "\n".join(f"{u.number}{mark(u)} {plain_line(u)}" for u in units)
    parts = [COPY.format(lang=lang), f"{lang} text:\n{numbered}", f"Free translation:\n{stage1_text}"]
    if only:
        parts.append("Copy only these numbered sentences: " + ", ".join(only) + ".")
    return [{"role": "system", "content": f"You are a careful copyist of English translations of classical {lang} Buddhist texts."},
            {"role": "user", "content": "\n\n".join(parts)}]


def own_words(copy: str, stage1_text: str, start: int = 0) -> str | None:
    """The words of the free translation that a copied line is, taken from the translation itself, character for character (the copy may differ from it in spacing, in case, in
    backticks or in its last stop). None when those words do not stand in the translation: a reworded copy is no baseline, and ``none`` is none. A text may say the same
    words twice (a verse repeated, a refrain): they are looked for from ``start`` on, the place where the sentence before begins (two sentences may share words, a title
    and the line that repeats it), and anywhere only when they do not stand after it; else the first occurrence in the whole translation would be taken for a later
    sentence, and the words at its own place be left over."""
    text = unicodedata.normalize("NFC", re.sub(r"^\((?:heading|title)\)\s*", "", copy.strip()))
    tokens = text.split()
    if not tokens or text.lower() == "none":
        return None

    def find(pattern: str) -> str | None:                # with the stop that ends the sentence there, when the copy left it off
        rx = re.compile(r"(?<!\w)" + pattern + r"[.!?—–]*(?!\w)", re.I)
        m = (rx.search(stage1_text, start) if start else None) or rx.search(stage1_text)
        return stage1_text[m.start():m.end()] if m else None

    got = find(r"\s+".join(map(re.escape, tokens)))
    if got is None:                                     # the same words without their backticks, and whatever stop ends them
        bare = [t for t in (tok.replace("`", "") for tok in tokens) if t]
        last = re.sub(r"[.;:,!?—–]+$", "", bare[-1]) if bare else ""
        if last:
            parts = [r"`?" + re.escape(t) + r"`?" for t in bare[:-1]] + [r"`?" + re.escape(last) + r"`?[.;:,!?—–]*"]
            got = find(r"\s+".join(parts))
    return got


def copy_candidates(text: str, numbers: list[str]) -> dict[str, list[str]]:
    """Every line that a copy reply gives for each sentence number, in the reply's order. A model may go on after its list and argue with itself about a sentence, naming
    numbers ("Wait, I need to check 9.2. … 9.1 ends with …", to its limit): such a line is no copy, and the last line for a number is not the one to trust, so the caller
    takes the first that stands in the free translation. A numbered line with unnumbered lines right under it (no empty line between) is given with them, then alone."""
    known = set(numbers)
    lines: list[tuple[str, list[str]]] = []                        # (number, the line and the unnumbered lines under it)
    if not known:
        return {}
    inline = re.compile(r"(?<=\s)(?=(?:" + "|".join(sorted(map(re.escape, known), key=len, reverse=True)) + r")\s+\S)")
    open_line = False
    for raw in strip_wrapper(text).split("\n"):
        if not raw.strip():
            open_line = False                                      # an empty line ends a sentence that ran over its line: what follows it is not its continuation
            continue
        for part in inline.split(raw):                             # a unit's number inside a line (3.1 … at 3.2 the five …) is where its own line starts
            line = part.strip()
            if not line:
                continue
            head = LEAD_RE.sub("", line, count=1)
            m = re.match(r"([^\s\]]+?)\]?\**[.:)]?\s+(\S.*)$", head)
            token = m.group(1).rstrip(".:)") if m else ""
            if m and token in known:
                lines.append((token, [m.group(2).strip().strip("*").strip()]))
                open_line = True
            elif open_line and lines and not re.match(r"^\[?[0-9LT][\w.]*\]?\s", head):
                lines[-1][1].append(line.strip("*").strip())
    out: dict[str, list[str]] = {}
    for n, parts in lines:
        out.setdefault(n, []).extend(" ".join(parts[:k]).strip() for k in range(len(parts), 0, -1))
    return {n: [c for c in cands if c] for n, cands in out.items()}


def _sentences(text: str) -> list[str]:
    """The sentences of a stretch of English, each with its stop."""
    return [s.strip() for s in re.findall(r".+?(?:[.!?][\"'”’)\]`]*(?=\s|$)|$)", text.strip(), re.S) if s.strip()]


def cover(base: dict[str, str], order: list[str], titles: set[str], stage1_text: str, declined: set[str] = frozenset(),
          skip_leading_heading: bool = False) -> dict[str, str]:
    """No word of the free translation is left out. The copies say where each sentence's words stand; words that they gave to no sentence are given to one by their place:
    to the sentences whose copy is missing there (one sentence of the translation each, the last taking what is left), else to the sentence whose words they follow (its copy
    ended early), else to the one they stand before. Where fewer sentences were left than copies are missing, they go first to the sentences the copy call tried to copy,
    not to those it said the translation has nothing for (``declined``). Two copies that overlap are divided where the second begins. Titles are left as they were copied,
    and the title's own words are nobody's orphan. With no copy that stands in the translation there is no place to go by, and nothing is given. The words stay the
    translation's own, in its order. Returns, by number, the words given by their place."""
    spans: dict[str, tuple[int, int]] = {}
    cursor = 0
    for n in order:                                                  # where each sentence's words stand, in the text's order (a sentence said twice: the later place)
        words = base.get(n)
        if not words or n in titles:
            continue
        at = stage1_text.find(words, cursor)
        if at < 0:
            at = stage1_text.find(words)
            if at < 0:
                continue
        else:
            cursor = at + 1
        spans[n] = (at, at + len(words))
    body = [n for n in order if n in spans]
    if not body:
        return {}
    for p, q in zip(body, body[1:]):                                 # two copies that overlap: the first ends where the second begins
        (ps, pe), (qs, _) = spans[p], spans[q]
        if ps < qs < pe:
            cut = stage1_text[ps:qs].rstrip()
            if cut:
                base[p], spans[p] = cut, (ps, ps + len(cut))
    covered = bytearray(len(stage1_text))
    for s, e in spans.values():
        covered[s:e] = b"\x01" * (e - s)
    for n in titles:                                                 # the title's words, wherever the translation writes them
        words = base.get(n)
        at = stage1_text.find(words) if words else -1
        while at >= 0:
            covered[at:at + len(words)] = b"\x01" * len(words)
            at = stage1_text.find(words, at + 1)
    given: dict[str, str] = {}
    i = 0
    while i < len(stage1_text):
        if covered[i]:
            i += 1
            continue
        j = i
        while j < len(stage1_text) and not covered[j]:
            j += 1
        stretch = stage1_text[i:j]
        a, b = i + (len(stretch) - len(stretch.lstrip())), j - (len(stretch) - len(stretch.rstrip()))
        i = j
        if not re.search(r"\w", stretch):
            continue
        prev = max((n for n in spans if spans[n][0] < a), key=lambda n: spans[n][0], default=None)
        nxt = min((n for n in spans if spans[n][0] >= b), key=lambda n: spans[n][0], default=None)
        if skip_leading_heading and prev is None and nxt is not None and "\n\n" in stage1_text[b:spans[nxt][0]]:
            continue                                                 # a kept-source heading translated as paragraph 1 does not belong to 1.1
        lo = order.index(prev) + 1 if prev is not None else 0
        hi = order.index(nxt) if nxt is not None else len(order)
        lacking = [n for n in order[lo:hi] if n not in titles and not base.get(n)]
        if lacking:                                                  # sentences whose copy is missing, at the place where words were left: theirs
            sentences = _sentences(stage1_text[a:b])
            if len(sentences) < len(lacking):                        # not enough for all: first the ones the copy call did not say are absent
                lacking = [n for n in lacking if n not in declined] or lacking
            for k, n in enumerate(lacking):
                part = sentences[k:k + 1] if k < len(lacking) - 1 else sentences[k:]
                if part:
                    base[n] = given[n] = " ".join(part)
        elif prev is not None and not stage1_text[spans[prev][1]:a].strip():       # its copy ended early: the words that follow are its own
            base[prev], given[prev] = stage1_text[spans[prev][0]:b], stage1_text[a:b]
            spans[prev] = (spans[prev][0], b)
        elif nxt is not None and not stage1_text[b:spans[nxt][0]].strip():         # its copy began late
            base[nxt], given[nxt] = stage1_text[a:spans[nxt][1]], stage1_text[a:b]
            spans[nxt] = (a, spans[nxt][1])
    return given


CLOSED_RE = re.compile(r"[.!?][\"'”’)\]`*]*$")                      # a sentence that ends with its stop


def _starts_lower(text: str) -> bool:
    m = re.search(r"[^\W\d_]", text.replace("`", ""))
    return bool(m) and m.group(0).islower()


def joined_runs(sentences: dict[str, str], groups: list[list]) -> list[list[str]]:
    """The runs of numbered sentences that are ONE sentence of the translation, divided between them: within a paragraph, a sentence whose words do not end with a stop
    runs on into the next ('… looked and saw that' | 'the five collections are empty.'). An edit of one part can break the sentence, so such a run is decided together."""
    runs: list[list[str]] = []
    for g in groups:
        us = [u for u in g if not u.title]
        run: list[str] = []
        for a, b in zip(us, us[1:]):
            sa, sb = sentences.get(a.number, ""), sentences.get(b.number, "")
            if sa and sb and not CLOSED_RE.search(sa.strip()):
                run = run or [a.number]
                run.append(b.number)
            else:
                if len(run) > 1:
                    runs.append(run)
                run = []
        if len(run) > 1:
            runs.append(run)
    return runs


def seam_ok(before_new: str, after_old: str, after_new: str) -> bool:
    """Whether two parts of one sentence still fit at their join after an edit: where the first part now ends with a stop, the second must begin a sentence of its own;
    where it still runs on, the second must go on as it did (a part that began in the middle of a sentence still does)."""
    if CLOSED_RE.search(before_new.strip()):
        return not _starts_lower(after_new)
    return _starts_lower(after_new) == _starts_lower(after_old)


def join_notes(runs: list[list[str]]) -> dict[str, str]:
    """For each sentence of a joined run, the line that says so under its words in the edit prompt."""
    notes: dict[str, str] = {}
    for run in runs:
        for i, n in enumerate(run):
            how = ([f"continues [{run[i - 1]}]"] if i else []) + ([f"runs on into [{run[i + 1]}]"] if i < len(run) - 1 else [])
            notes[n] = ("Joined: in the translation this sentence " + " and ".join(how) + " (one sentence there, divided between them). An edit must leave them reading as one "
                        "sentence, or make each a sentence of its own.")
    return notes


def settle_divisions(base: dict[str, str], order: list[str], stage1_text: str) -> list[str]:
    """A copy that ends with the first words of the next sentence (``… was observing. He saw`` before ``the five collections …``) is divided at the sentence's start instead:
    where a sentence's words end with a whole sentence and then a few words with no stop, and the next numbered sentence's words follow them in the free translation, those
    few words go to the next. The words stay the free translation's own, in its order; only the place of the division moves. Returns the numbers it moved words from."""
    moved = []
    for a, b in zip(order, order[1:]):
        if not base.get(a) or not base.get(b):
            continue
        m = re.match(r"^(.*[.!?][\"'”’)\]]*)\s+([^.!?]+)$", base[a], re.S)
        if not m or len(m.group(2).split()) > 4:
            continue
        joined = re.search(re.escape(m.group(2)) + r"\s+" + re.escape(base[b]), stage1_text)
        if joined:
            base[a], base[b] = m.group(1), stage1_text[joined.start():joined.end()]
            moved.append(a)
    return moved


def edit_messages(tr, groups: list[list], stage1_text: str, whole_source: str, current: dict[str, str], hints=None,
                  problems: dict[str, list[str]] | None = None, only: list[str] | None = None, joins: dict[str, str] | None = None) -> list[dict]:
    """The prompt of an edit pass: the instruction, the rules and the legend of the hints, the whole text, the whole free translation, and every sentence with its analysis,
    its Check lines, its own words of the translation and the problems found in them. ``only`` restricts the pass to the sentences that still have a problem; ``joins``
    are the lines for the sentences that are one sentence of the translation with a neighbour (``join_notes``)."""
    lang = LANGUAGE["name"]
    units = [u for g in groups for u in g]
    parts = [EDIT.format(lang=lang), rules_text(tr, units, hints)]
    parts.append(f"Original text:\n{whole_source}")
    parts.append(f"Free translation:\n{stage1_text}")
    parts.append("Analysis:\n" + "\n\n".join(unit_block(tr, u, hints, current, problems, joins=joins) for u in units))
    if only:
        parts.append("Mend only these numbered sentences, each for the problem listed under it: " + ", ".join(only) + ".")
    return [_system(), {"role": "user", "content": "\n\n".join(parts)}]


def judge_messages(tr, items: list[tuple], stage1_text: str = "", current: dict[str, str] | None = None, hints=None, baseline: bool = False) -> list[dict]:
    """The judge's prompt: the free translation and the translation so far for context, then for each changed sentence its analysis, the two versions (A before, B with the
    edits) and the problems a check found in each. The edits' own reasons are not shown: a judge that is told why B was made follows the reason and not the sentence (D5
    kept 'he saw and saw them' so). ``items`` are (unit, A, B) or (unit, A, B, A's problems, B's problems); where the unit is a list of units, they are one sentence of
    the translation divided between them: their analyses are shown together, A and B are given for them together, and the judge answers once, under the first number."""
    lang = LANGUAGE["name"]
    body = []
    for item in items:
        u, old, new = item[:3]
        pa, pb = (item[3], item[4]) if len(item) > 3 else ([], [])
        if isinstance(u, list):
            block = "\n".join(unit_block(tr, x, hints, sentence=old) for x in u)
            block += (f"\n(Sentences {', '.join(x.number for x in u)} are one sentence of the translation, divided between them: A and B give them together. "
                      f"Answer once, for {u[0].number}.)")
        else:
            block = unit_block(tr, u, hints, sentence=old)
        body.append(f"{block}\nA: {old}" + (f"  [check: {' / '.join(pa)}]" if pa else "") + f"\nB: {new}" + (f"  [check: {' / '.join(pb)}]" if pb else ""))
    context = ""
    if stage1_text:
        context += f"Free translation:\n{stage1_text}\n\n"
    if current:
        context += "The translation so far:\n" + "\n".join(f"{k} {v}" for k, v in current.items()) + "\n\n"
    return [_system(), {"role": "user", "content": JUDGE.format(lang=lang) + (BASELINE_NOTE if baseline else "") + "\n\n" + context + "\n\n".join(body)}]


# --------------------------------------------------------------------------------------
# The edits: read, tested for their ground in Stage 2, and what each changed worked out by the code
# --------------------------------------------------------------------------------------


def parse_edits(text: str, numbers: list[str]) -> list[dict] | None:
    """The edits of a reply, in its order, for the sentences that were asked. None when the reply holds no JSON at all (it could not be read); an empty list when it says there
    is nothing to mend. An edit for a number that was not asked is left out."""
    objects = _json_objects(strip_wrapper(text))
    if not objects:
        return None
    known = set(numbers)
    out = []
    for obj in objects:
        if "sentence" in obj and "n" in obj:
            n = str(obj["n"]).strip().strip("[]")
            if n in known:
                out.append({"n": n, "word": str(obj.get("word", "")).strip(), "issue": str(obj.get("issue", "")).strip().lower(), "fault": str(obj.get("fault", "")).strip(),
                            "sentence": unicodedata.normalize("NFC", re.sub(r"\s+", " ", str(obj["sentence"])).strip())})
    return out


def align_messages(tr, units: list, current: dict[str, str]) -> list[dict]:
    """The prompt of the alignment call: every sentence with its analysis and its own words of the translation, and the task of finding each word's English in them."""
    lang = LANGUAGE["name"]
    blocks = "\n\n".join("\n".join(line for line in unit_block(tr, u, None, {u.number: current[u.number]}, None, sentence="").split("\n") if not line.startswith("  Check: "))
                         for u in units)
    return [{"role": "system", "content": f"You are a careful reader of English translations of classical {lang} Buddhist texts."},
            {"role": "user", "content": ALIGN.format(lang=lang) + "\n\n" + blocks}]


def parse_alignment(text: str, numbers: list[str]) -> dict[str, list[tuple[str, str]]]:
    """The reply of the alignment call: for each sentence that was asked, its words in the reply's order, each with the English the model found for it."""
    known = set(numbers)
    out: dict[str, list[tuple[str, str]]] = {}
    for obj in _json_objects(strip_wrapper(text)):
        n = str(obj.get("n", "")).strip().strip("[]")
        if n in known and isinstance(obj.get("words"), list):
            out[n] = [(str(w.get("word", "")).strip(), unicodedata.normalize("NFC", str(w.get("english", "")).strip())) for w in obj["words"] if isinstance(w, dict)]
    return out


def unrendered(tr, u, pairs: list[tuple[str, str]], sentence: str) -> list[str]:
    """The words of a sentence's analysis for which the sentence has no English, from the alignment the model gave: a word it gave `none`; a word for which it gave words
    that do not stand in the sentence (it wrote the analysis's meaning instead of finding the sentence's); and a word given a part of another word's glossary rendering
    (`anuttarāṃ` given "perfect" of "perfect awakening", which is the rendering of the word beside it). Particles and other indeclinables are left out: a sentence renders
    them by its tense or its order, and the formula that closes a list has a check of its own. An empty answer says nothing."""
    words = [t for t in u.tokens if not t.punct]
    if len(pairs) == len(words):
        found = list(zip(words, (english for _, english in pairs)))
    else:                                              # an entry missing or added: each word by its own name, the first entry that has it
        by_name: dict[str, str] = {}
        for name, english in pairs:
            by_name.setdefault(modern(name).lower(), english)
        found = [(t, by_name.get(modern(t.surface).lower(), "")) for t in words]
    flat = re.sub(r"\s+", " ", sentence.lower().replace("`", ""))
    there = set(meaning_words(sentence))
    renderings = [r for r in {v.lower() for v in tr.s.glossary_map.values() if v} if len(r.split()) >= 2 and r in flat]
    out = []
    for t, english in found:
        e = re.sub(r"\s+", " ", english.lower().replace("`", "")).strip(" .,;:")
        if not e or t.parse.kind == "ind":
            continue
        given, own = set(meaning_words(e)), set(meaning_words(t.gloss or ""))
        stands = e in flat or (bool(given) and given <= there)           # the words as given, or each of them in another spelling or form (a model wrote 'charactarised')
        part_of_another = any(e in r and e != r and not (given & own) for r in renderings)
        if e == "none" or not stands or part_of_another:
            out.append(modern(t.surface))
    return list(dict.fromkeys(out))


def named_words(u, word: str) -> set[str]:
    """The words of a sentence's analysis that an edit names (as the text writes them), by the word's form in the text, its dictionary form or a member of its compound."""
    letters = lambda s: {w.lower() for w in re.findall(r"[^\W\d_]+", modern(s or ""))}
    named = letters(word)
    return {modern(t.surface) for t in u.tokens if not t.punct
            and named & (letters(t.surface) | letters(t.parse.lemma) | {w for m in (t.parse.members or []) for w in letters(m)})}


def issue_of(text: str) -> str:
    """Which line of Stage 2 an edit says it rests on, ``grammar`` or ``meaning``; empty when it names neither."""
    low = text.lower()
    return next((i for i in ISSUES if re.search(r"\b" + i[:4], low)), "")


def grounds(u, word: str) -> list[str]:
    """The words of a sentence's analysis that an edit names as its ground, each as Stage 2 has it (the word, its dictionary form and grammar, its meaning). An edit may name
    the word as the text writes it or by its dictionary form, and may name several. Empty when it names no word of this sentence: such an edit has no ground in Stage 2."""
    letters = lambda s: {w.lower() for w in re.findall(r"[^\W\d_]+", modern(s or ""))}
    named = letters(word)
    out = []
    for t in u.tokens:
        if t.punct:
            continue
        p = t.parse
        forms = letters(t.surface) | letters(t.src) | letters(p.lemma) | {w for m in (p.members or []) for w in letters(m)}   # t.src: nāpi, nâpi, as the text writes na api
        if named & forms:
            entry = "not in the dictionary" if p.kind == "unknown" else f"{p.lemma} ({p.describe()})"
            out.append(f"`{modern(t.surface)}` ({entry} — {t.gloss})")
    return list(dict.fromkeys(out))


def changed_span(old: str, new: str) -> tuple[str, str]:
    """What an edit changed, worked out from the sentence before and the sentence after: the shortest run of words of the old sentence that is gone, and the words that stand
    in its place (the words before and after the run are the same in both). Words only added take one word of the old sentence with them, so that the run is never empty."""
    a, b = old.split(), new.split()
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    j = 0
    while j < min(len(a), len(b)) - i and a[len(a) - 1 - j] == b[len(b) - 1 - j]:
        j += 1
    if i + j == len(a) and a and a != b:                # nothing of the old sentence is gone: the new words with the word they follow (or, at the start, precede)
        if i:
            i -= 1
        else:
            j -= 1
    return " ".join(a[i:len(a) - j]), " ".join(b[i:len(b) - j])


def distance(a: str, b: str) -> int:
    """How many words two sentences differ by (words of either that the other does not share, in order)."""
    x, y = a.split(), b.split()
    same = sum(m.size for m in difflib.SequenceMatcher(None, x, y, autojunk=False).get_matching_blocks())
    return len(x) + len(y) - 2 * same


def merged(shown: str, current: str, sentence: str) -> tuple[str | None, str]:
    """The sentence after one edit. The model writes an edit's sentence as a mend of the sentence it was shown. Where an earlier edit of the same pass has already changed
    that sentence, the new one either carries the earlier mend (it is nearer to the current sentence than to the one shown: it is taken as it stands) or was written from
    the sentence as shown (its change is then made in the current sentence, if the words it changes still stand there once). (new sentence, how) or (None, why not)."""
    if not sentence:
        return None, "it gives no sentence"
    if not shown.strip():
        return sentence, "written"
    if sentence == current:
        return None, "it changes nothing"
    if current == shown or distance(current, sentence) <= distance(shown, sentence):
        return sentence, "applied"
    find, replace = changed_span(shown, sentence)
    new, _ = apply_edit(current, find, replace)
    return (new, "applied") if new else (None, "it changes words that another edit of this pass had already changed")


def apply_edit(sentence: str, find: str, replace: str) -> tuple[str | None, str]:
    """A change made in a sentence: the words to find are replaced, and nothing else changes. (new sentence, how), or (None, why not): the words do not stand in the
    sentence, or stand in it more than once, or the change changes nothing."""
    find, replace = find.strip(), replace.strip()
    if not find or not sentence.strip():
        return None, "there are no words to find"
    edge = lambda pattern: (r"(?<!\w)" if re.match(r"\w", find) else "") + pattern + (r"(?!\w)" if re.search(r"\w$", find) else "")
    spans = [m.span() for m in re.finditer(edge(re.escape(find)), sentence)]
    if not spans:
        spans = [m.span() for m in re.finditer(edge(r"\s+".join(map(re.escape, find.split()))), sentence)]
    if not spans:
        return None, "the words to find do not stand in the sentence"
    if len(spans) > 1:
        return None, "the words to find stand in the sentence more than once"
    start, end = spans[0]
    new = re.sub(r"\s+([,;.!?])", r"\1", re.sub(r"\s{2,}", " ", sentence[:start] + replace + sentence[end:])).strip()
    return (new, "applied") if new != sentence else (None, "it changes nothing")


def words_of(text: str) -> list[str]:
    return re.findall(r"[^\W_]+(?:['’-][^\W_]+)*", text.lower())


def words_replaced(baseline: str, result: str) -> int:
    """How many words of the free translation's sentence are gone from the edited sentence (replaced or taken out), by the longest run of words the two share in order.
    Words added count nothing: an addition replaces no word. For the report: what share of the translation Stage 3 changed."""
    a, b = words_of(baseline), words_of(result)
    return len(a) - sum(m.size for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())


# --------------------------------------------------------------------------------------
# Reading the reply
# --------------------------------------------------------------------------------------


def parse_lines(text: str, numbers: list[str]) -> dict[str, str]:
    """The numbered lines of a reply, by unit number. A line may carry a bullet, bold or brackets round its number; a sentence that
    continues on the next line with no number belongs to the line before; a number the text has no unit for is ignored."""
    known = set(numbers)
    out: dict[str, str] = {}
    current: str | None = None
    inline = re.compile(r"(?<=\s)(?=(?:" + "|".join(sorted(map(re.escape, known), key=len, reverse=True)) + r")\s+\S)") if known else None
    raws: list[str] = []
    for raw in strip_wrapper(text).split("\n"):
        raws.extend(inline.split(raw) if inline else [raw])         # a unit's number inside a line (3.1 … at 3.2 the five …) is where its own line starts
    for raw in raws:
        line = raw.strip()
        if not line:
            continue
        head = LEAD_RE.sub("", line, count=1)
        m = re.match(r"([^\s\]]+?)\]?\**[.:)]?\s+(\S.*)$", head)
        token = m.group(1).rstrip(".:)") if m else ""
        if m and token in known:
            current = token
            out[current] = m.group(2).strip().strip("*").strip()
        elif current is not None and not re.match(r"^\[?[0-9LT][\w.]*\]?\s", head):
            out[current] = (out[current] + " " + line.strip("*").strip()).strip()
    return {k: v for k, v in out.items() if v}


def parse_verdicts(text: str, numbers: list[str]) -> dict[str, str]:
    """The judge's reply: for each unit number `A`, `B` or `SAME`; a unit it does not mention is SAME. A number the judge shortens to its block ("3" for 3.1) is read as the
    one asked unit it begins, when there is only one (D2's judge wrote `3: A` for 3.1 and the verdict was lost)."""
    known = set(numbers)
    by_block: dict[str, list[str]] = {}
    for n in numbers:
        by_block.setdefault(n.split(".")[0], []).append(n)
    out: dict[str, str] = {}
    for line in strip_wrapper(text).split("\n"):
        m = VERDICT_RE.match(line.strip())
        if not m:
            continue
        token = m.group(1).rstrip(".:)")
        if token not in known and len(by_block.get(token, [])) == 1:
            token = by_block[token][0]
        if token in known:
            out[token] = m.group(2).upper()
    return out


def parse_judgements(text: str, numbers: list[str]) -> dict[str, tuple[str, str]]:
    """The judge's reply: for each sentence its two answers, (sound, says): whether the edited sentence is sound English (`yes` or `no`) and whether it says `more`, the
    `same` or `less` of the original than the sentence before. A line that gives one letter only is read as a verdict on a sound sentence (`B`: more; `A`: less; `SAME`: the
    same). An answer the line leaves out is `yes` or `same`; a sentence the judge does not mention has no entry. A number shortened to its block ("3" for 3.1) is read as
    the one asked sentence it begins, when there is only one."""
    known = set(numbers)
    by_block: dict[str, list[str]] = {}
    for n in numbers:
        by_block.setdefault(n.split(".")[0], []).append(n)
    out: dict[str, tuple[str, str]] = {}
    for line in strip_wrapper(text).split("\n"):
        m = re.match(r"^\W*\[?([^\s\]:,=]+)\]?\W*(.*)$", line.strip())
        if not m:
            continue
        token, rest = m.group(1).rstrip(".:)*"), m.group(2)
        if token not in known and len(by_block.get(token, [])) == 1:
            token = by_block[token][0]
        if token not in known:
            continue
        sound = re.search(r"\bsound\w*\W*(yes|no)\b", rest, re.I)
        says = re.search(r"\bsays\W*(more|same|less)\b", rest, re.I)
        if sound or says:
            out[token] = ((sound.group(1) if sound else "yes").lower(), (says.group(1) if says else "same").lower())
        else:
            one = re.match(r"^\**(A|B|SAME)\**\b", rest, re.I)
            if one:
                out[token] = ("yes", {"B": "more", "A": "less", "SAME": "same"}[one.group(1).upper()])
    return out


# --------------------------------------------------------------------------------------
# The checks: warnings for the report, never a retry
# --------------------------------------------------------------------------------------


GLOSS_LEAK = "dictionary-entry text in a word gloss"


def warnings_for(tr, u, text: str) -> list[str]:
    """What is wrong or doubtful in a unit's final English, in words, for ``report.md``: a source word left in it, a lost negation, a
    particle not rendered, a copy of the source, grammatical tags, a lost placeholder, a describing word of address not written as
    one, an empty line."""
    from .pipeline import GRAMMAR_TAG_RE, NEGATION_RE, NEGATIVE_WORD_RE, _untranslated_words, echo_of, unrendered
    out = []
    if u.leaks:
        out.append(f"{GLOSS_LEAK}: " + "; ".join(x if len(x) <= 160 else x[:159] + "…" for x in u.leaks))
    if not text.strip():
        return out + ["no English line"]
    mark = dictionary_leak(text, u.source)
    if mark:
        out.append(f"dictionary-entry text in the English ({mark}): write the sentence without it")
    left = _untranslated_words(text, u.analyses, tr.s.glossary_map)
    if left:
        out.append("source word left in the English: " + ", ".join(sorted(left)))
    if any(NEGATION_RE.search(t.gloss) for t in u.tokens if not t.punct) and not (NEGATION_RE.search(text) or NEGATIVE_WORD_RE.search(text)):
        out.append("a negation of the analysis is not in the sentence")
    missing = unrendered(text, u.tokens)
    if missing:
        out.append("particle not rendered: " + ", ".join(f"{w} ({e})" for w, e in missing))
    if echo_of(text, u.source):
        out.append("the line copies the source")
    if GRAMMAR_TAG_RE.search(text):
        out.append("grammatical tags in the English")
    if u.kept and not placeholders_ok(text, u.masked):
        out.append("placeholders lost or changed")
    for t in u.tokens:
        if t.describing and not re.search(rf"`{re.escape(modern(t.surface))}`", text, re.I):
            out.append(f"describing word of address not written as `{modern(t.surface)}` (English)")
    return out


# --------------------------------------------------------------------------------------
# The stage
# --------------------------------------------------------------------------------------


@dataclass
class Stage3Result:
    lines: dict = field(default_factory=dict)        # unit number -> the final English line, conventions applied
    model_lines: dict = field(default_factory=dict)  # as the model's last accepted version wrote them
    passes: list = field(default_factory=list)       # per pass: the lines it gave, the verdicts, what it changed
    edits: list = field(default_factory=list)        # every edit of every pass: its fault, whether it was applied (or why not), what the judge decided
    warnings: dict = field(default_factory=dict)     # unit number -> [warning]
    stats: dict = field(default_factory=dict)


def prompts(tr, units: list, stage1_text: str, whole_source: str, ctx: int, baselines_text: str | None = None) -> tuple[list[list[dict]], int]:
    """The prompts of Stage 3 as ``run`` sends them, for ``kavi prompt``: the copy call, the alignment call, then the first edit pass (for the first pass the planner cuts:
    the whole text when it fits; without the problems that a run makes of the alignment call's answer), and how many passes the planner cuts the text into. The edit pass shows each sentence's own words of the free translation, which the copy call supplies: with a
    recorded ``stage3.baselines.txt`` they are shown as that run had them; without it the line says where they come from."""
    active = [u for u in units if u.source.strip() and not u.kept_source]
    mark_titles(active)
    groups = block_groups(active)
    hints = hints_for(tr, active)
    think, headroom = tr.s.think_for(3), tr.s.thinking_headroom
    if baselines_text is not None:
        given = parse_lines(baselines_text, [u.number for u in active])
        current = {u.number: given.get(u.number, "") for u in active}
        problems = {u.number: (problems_of(tr, u, current[u.number], hints, current[u.number]) if current[u.number] else [MISSING]) for u in active if not u.title}
        problems = {n: v for n, v in problems.items() if v}
        joins = join_notes(joined_runs(current, groups))
    else:
        current = {u.number: "(the words of the free translation that the copy call gives this sentence)" for u in active}
        problems, joins = {}, {}
    unit_tokens = {id(u): tr._estimate(unit_block(tr, u, hints, current, problems)) for u in active}
    fixed = tr._estimate(whole_source) + tr._estimate(stage1_text) + tr._estimate(rules_text(tr, active, hints)) + 1200
    cost = lambda gs: pass_cost(fixed + sum(unit_tokens[id(u)] for g in gs for u in g),
                                sum(6 * u.words + 24 for g in gs for u in g) + 128, think, headroom)
    chunks = plan(groups, cost, ctx)
    if not chunks:
        return [], 0
    first = [u for g in chunks[0] for u in g]
    aligned = [u for u in first if not u.title and current.get(u.number)] if tr.s.stage3_align else []      # as ``run`` asks it: the sentences that have their words, when it is asked at all
    return ([copy_messages(first, stage1_text)] + ([align_messages(tr, aligned, current)] if aligned else [])
            + [edit_messages(tr, chunks[0], stage1_text, whole_source, current, hints, problems, joins=joins)]), len(chunks)


def run(tr, units: list, stage1_text: str, whole_source: str = "", refine: bool = True) -> Stage3Result:
    """Run Stage 3. ``units`` already carry Stage 2's tokens (chosen parse and gloss). The final English of each unit is set on the unit (``translation``) and returned in
    ``lines``. With ``refine`` false (or no further passes allowed) the first edit pass is applied alone, unjudged."""
    t0 = time.time()
    active = [u for u in units if u.source.strip() and not u.kept_source]
    mark_titles(active)
    groups = block_groups(active)
    whole = whole_source or plain_text(units)
    hints = hints_for(tr, active)
    model = tr.models.get("stage3")
    ctx = tr._context_of(model)
    think, headroom = tr.s.think_for(3), tr.s.thinking_headroom
    by_number = {u.number: u for u in active}
    unit_tokens = {id(u): tr._estimate(unit_block(tr, u, hints)) + 6 * u.words + 40 for u in active}
    fixed = tr._estimate(whole) + tr._estimate(stage1_text) + tr._estimate(rules_text(tr, active, hints)) + 1200

    def reply_tokens(us: list) -> int:
        return sum(6 * u.words + 24 for u in us) + 128

    def cost(gs: list) -> int:
        return pass_cost(fixed + sum(unit_tokens[id(u)] for g in gs for u in g), reply_tokens([u for g in gs for u in g]), think, headroom)

    chunks = plan(groups, cost, ctx)
    stats = {"units": len(active), "passes_planned": len(chunks), "plan": [[g[0].number for g in c] for c in chunks], "copy_calls": 0, "baselines": 0, "missing": 0,
             "written": 0, "edit_passes": 0, "edit_calls": 0, "edits_proposed": 0, "edits_applied": 0, "edits_refused": 0, "ungrounded": 0, "grammar_edits": 0, "meaning_edits": 0, "align_calls": 0, "no_english": 0,
             "sentences_edited": 0,
             "sentences_replaced": 0, "judge_calls": 0, "kept": 0, "reverted": 0, "reasks": 0, "halvings": 0, "unreadable": 0, "converged": False, "oscillation": 0,
             "backstop": False, "fallback": 0, "problems_at_start": 0, "problems_at_end": 0, "translation_words": 0, "words_replaced": 0,
             "placed": 0, "joined": 0, "seams": 0, "teams": 0}
    result = Stage3Result()

    def ask(messages: list[dict], reply_est: int, stage: str = "stage3", thinking=None, schema: dict | None = None):
        prompt = messages[-1]["content"]
        use = think if thinking is None else thinking
        budget = output_budget(reply_est, ctx, tr._estimate(prompt), use, headroom, tr.s.max_output_tokens)
        # an answer held to a JSON shape that comes back empty is asked again here with thinking, as another draw (after its thinking, gemma can write blank space to its
        # limit): not again without thinking, which is what a thinking overrun gets elsewhere and which gave twelve poor edits in D6 iteration 5's second attempt
        return tr._chat(stage, model, messages, budget, use, schema, overrun_retry=schema is None)

    def ask_again(messages: list[dict], reply_est: int, **kw):
        """The same call once more, as another draw of the model (the next seed)."""
        stats["reasks"] += 1
        tr.s.seed += 1
        try:
            return ask(messages, reply_est, **kw)
        finally:
            tr.s.seed -= 1

    def halved(n: int, a: int, b: int) -> None:
        stats["halvings"] += 1

    # 1. the free translation's own words for every sentence: copied by the model, taken from Stage 1's text by the code
    def copied(only: list[str] | None = None) -> dict[str, str]:
        out: dict[str, str] = {}
        place = 0                                                  # where the sentence before begins in the translation: a repeated sentence is found at its own place
        for chunk in chunks:
            us = [u for g in chunk for u in g]
            wanted = [u for u in us if only is None or u.number in only]
            if not wanted:
                continue
            stats["copy_calls"] += 1
            tr.progress(f"stage 3: the free translation's own words for {len(wanted)} sentence(s) [{us[0].number}…{us[-1].number}]")
            reply = ask(copy_messages(us, stage1_text, [u.number for u in wanted] if only is not None else None), reply_tokens(wanted), stage="stage3.copy", thinking=False)
            for n, lines in copy_candidates(reply.text, [u.number for u in wanted]).items():
                own = next((w for w in (own_words(line, stage1_text, place) for line in lines) if w), None)     # the first of its lines that stands in the translation
                if own:
                    place = max(place, stage1_text.find(own, place))
                    out[n] = own.rstrip().rstrip(".").rstrip() if by_number[n].title else own
                    declined.discard(n)
                elif all(line.strip().strip(".`").lower() == "none" for line in lines):                   # the copy call says the translation has nothing for it
                    declined.add(n)
        return out

    declined: set[str] = set()
    base = copied()
    missing = [u.number for u in active if u.number not in base]
    if missing:                                                   # asked once more for the sentences whose copy does not stand in the translation
        stats["reasks"] += 1
        base.update(copied(missing))
    has_kept_heading = any(u.block.kind == "heading" and u.kept_source for u in units)
    placed = cover(base, [u.number for u in active], {u.number for u in active if u.title}, stage1_text, declined,
                   skip_leading_heading=has_kept_heading)            # no word of the free translation is left out
    missing = [u.number for u in active if u.number not in base]
    settled = []
    for g in groups:                                              # within a paragraph, a division that fell a few words into the next sentence is moved to the sentence's start
        settled += settle_divisions(base, [u.number for u in g if not u.title], stage1_text)
    base = {n: re.sub(r"\s*\n\s*", " ", text).strip() for n, text in base.items()}       # a sentence whose words cross a line of the translation is still one line here
    stats["baselines"], stats["missing"], stats["divisions_settled"], stats["placed"] = len(base), len(missing), len(settled), len(placed)
    best = {u.number: base.get(u.number, "") for u in active}
    result.passes.append({"pass": 0, "kind": "baseline", "lines": dict(best), "missing": list(missing), "divisions_settled": settled, "placed": placed,
                          "joined": joined_runs(best, groups)})
    stats["joined"] = len(result.passes[0]["joined"])
    tr.runlog.keep("stage3.baselines.txt", "\n".join(f"{u.number} {base[u.number]}" for u in active if u.number in base) + "\n")
    tr.runlog.keep("stage3.pass0.txt", "\n".join(f"{u.number} {best[u.number]}" for u in active) + "\n")

    editable = [u for u in active if not (u.title and base.get(u.number))]      # a title with its words is never edited; one the free translation left out is written

    # 1b. the words of each sentence's analysis for which the sentence has no English: one call without thinking, asked word by word (asked in the edit call to go
    #     through the words, a model gives each sentence one look: three runs, an empty list each time; asked for nothing else, it finds them)
    no_english: dict[str, list[str]] = {}
    for chunk in chunks if tr.s.stage3_align else []:              # off unless asked for (``Settings.stage3_align``): it finds the words; what it prompts is not yet safe
        us = [u for g in chunk for u in g if not u.title and base.get(u.number)]
        if not us:
            continue
        stats["align_calls"] += 1
        tr.progress(f"stage 3: the words with no English in {len(us)} sentence(s) [{us[0].number}…{us[-1].number}]")
        size = sum(40 * u.words + 24 for u in us) + 128            # an entry of the answer is about thirty tokens (measured: 4,118 for 137 words)
        reply = ask(align_messages(tr, us, best), size, stage="stage3.align", thinking=False, schema=ALIGN_SCHEMA)
        if reply.finish_reason == "length":                        # cut at its limit: once more with twice the room
            reply = ask_again(align_messages(tr, us, best), 2 * size, stage="stage3.align", thinking=False, schema=ALIGN_SCHEMA)
        for n, pairs in parse_alignment(reply.text, [u.number for u in us]).items():
            words = unrendered(tr, by_number[n], pairs, best[n])
            if words:
                no_english[n] = words
    stats["no_english"] = sum(len(v) for v in no_english.values())
    result.passes[0]["no_english"] = {n: list(v) for n, v in no_english.items()}
    mended_words: dict[str, set[str]] = {}                        # the words with no English that a kept edit has named

    def problems(u, text: str, named: set[str] = frozenset()) -> list[str]:
        """What the checks find in a sentence; ``named`` are the words that the edits which made this text name (a word with no English that an edit names is taken as mended
        by it: the judge then says whether the sentence is the better for it)."""
        if not text:
            return [MISSING]
        mended = mended_words.get(u.number, set()) | set(named)
        return problems_of(tr, u, text, hints, base.get(u.number)) + [f"{NO_ENGLISH}{w}`: add it at its place" for w in no_english.get(u.number, []) if w not in mended]

    # 2. the edit passes
    def edit_pass(todo: list, shown: dict[str, list[str]], k: int) -> list[dict]:
        """The edits the model gives for the sentences in ``todo``, in its order."""
        wanted = {u.number for u in todo}
        got: list[dict] = []
        joins = join_notes(joined_runs(best, groups))              # the sentences that are one sentence of the translation with a neighbour, as it stands now
        for chunk in chunks:
            if not any(u.number in wanted for g in chunk for u in g):
                continue

            def attempt(gs: list):
                numbers = [u.number for g in gs for u in g if u.number in wanted]
                if not numbers:                                    # nothing is asked of this part: no edit is the right answer
                    return []
                messages = edit_messages(tr, gs, stage1_text, whole, best, hints, shown, only=numbers if k > 1 else None, joins=joins)
                tr.progress(f"stage 3: edit pass {k}, {len(numbers)} sentence(s) [{gs[0][0].number}…{gs[-1][-1].number}]")
                stats["edit_calls"] += 1
                size, every = reply_tokens([u for g in gs for u in g if u.number in wanted]), [u.number for g in gs for u in g]
                reply = ask(messages, size, schema=EDIT_SCHEMA)
                found = parse_edits(reply.text, every)
                if found is None:                                  # no JSON at all (gemma, not thinking, wrote the prompt back as a web page): once more, another draw
                    reply = ask_again(messages, size, schema=EDIT_SCHEMA)
                    found = parse_edits(reply.text, every)
                if found is not None and reply.finish_reason == "length":       # cut at its limit: the sentences after the last edit it finished were not reached
                    last = max((numbers.index(e["n"]) for e in found if e["n"] in numbers), default=-1)
                    rest = numbers[last + 1:]
                    if rest:
                        stats["reasks"] += 1
                        tr.progress(f"stage 3: edit pass {k}, the answer was cut: {len(rest)} sentence(s) not reached, asked again")
                        more = ask(edit_messages(tr, gs, stage1_text, whole, best, hints, shown, only=rest, joins=joins), reply_tokens([by_number[n] for n in rest]),
                                   schema=EDIT_SCHEMA)
                        found = found + (parse_edits(more.text, every) or [])
                return found                                       # None (no JSON in either reply): the pass is halved
            try:
                for found in run_pass(chunk, attempt, on_halve=halved):
                    got.extend(found)
            except CannotHalve:
                stats["unreadable"] += 1
        return got

    def judge(items: list[tuple], first: bool) -> dict[str, tuple[str, str]]:
        """The judge's two answers for each (unit, A, B, A's problems, B's problems): whether B is sound English (yes or no), and whether it says more, the same or less."""
        verdicts: dict[str, tuple[str, str]] = {}
        blocks = lambda u: sum(tr._estimate(unit_block(tr, x, hints)) for x in (u if isinstance(u, list) else [u]))      # a joined run is one item: its sentences' analyses together
        for judged in plan(items, lambda xs: pass_cost(sum(blocks(u) + tr._estimate(a) + tr._estimate(b) + 40 * (len(pa) + len(pb))
                                                             for u, a, b, pa, pb in xs) + 500 + tr._estimate(stage1_text) + sum(tr._estimate(v) for v in best.values()),
                                                         18 * len(xs) + 24, think, headroom), ctx):
            stats["judge_calls"] += 1
            messages = judge_messages(tr, judged, stage1_text, dict(best), hints, baseline=first)
            reply = ask(messages, 18 * len(judged) + 24, stage="stage3.judge")
            verdicts.update(parse_judgements(reply.text, [(item[0][0] if isinstance(item[0], list) else item[0]).number for item in judged]))
        return verdicts

    judging = refine and tr.s.stage3_passes > 0
    last_pass = 1 + (tr.s.stage3_passes if judging else 0)
    history = {u.number: [best[u.number]] for u in active}
    notes: dict[str, list[str]] = {}                              # what became of a sentence's edits in the pass before: told to the model once for each kind of reason
    told: dict[str, set[str]] = {}                                # the kinds of reason each sentence has been told of an edit refused or put back
    found = {u.number: problems(u, best[u.number]) for u in editable}
    stats["problems_at_start"] = sum(count_problems(v) for v in found.values())
    for k in range(1, last_pass + 1):
        shown = {n: found[n] + notes.get(n, []) for n in found if found[n] or notes.get(n)}
        todo = editable if k == 1 else [u for u in editable if u.number in shown]
        if not todo:
            stats["converged"] = True
            break
        edits = edit_pass(todo, shown, k)
        stats["edit_passes"] = k
        stats["edits_proposed"] += len(edits)

        # the code takes each edit's sentence, in the order given, refuses one that has no ground in Stage 2's analysis of that sentence, and works out what it changed
        candidate: dict[str, str] = {}
        named_now: dict[str, set[str]] = {}                       # the words this pass's applied edits name, by sentence
        notes = {}
        noted: dict[str, set[str]] = {}                           # the kinds of reason told in this pass, by sentence
        asked = {u.number for u in todo}
        for e in edits:
            u = by_number[e["n"]]
            record = dict(e, **{"pass": k})
            result.edits.append(record)
            shown_sentence = best[u.number]                       # the sentence the model was shown
            before = candidate.get(u.number, shown_sentence)
            if u.number not in asked:                             # an edit nobody asked for changes nothing: a title with its words, or a sentence that is final in this pass
                stats["edits_refused"] += 1
                record["status"] = "refused: " + ("a title is never edited" if u.title else "the sentence was not asked in this pass")
                continue
            ground, issue = grounds(u, e["word"]), issue_of(e["issue"])
            record["ground"] = "; ".join(ground)
            record["issue"] = issue or e["issue"]
            if before and not u.title and not ground:             # (a sentence that is missing is written from the whole analysis)
                new, why = None, f"it names no word of this sentence's analysis ('{e['word']}'), so it has no ground in Stage 2"
                stats["ungrounded"] += 1
            elif before and not u.title and not issue:
                new, why = None, f"it does not say whether it rests on the grammar or on the meaning that the analysis gives `{e['word']}` (`issue` is '{e['issue']}')"
                stats["ungrounded"] += 1
            else:
                new, why = merged(shown_sentence, before, e["sentence"])
            if new is None:
                stats["edits_refused"] += 1
                record["status"] = "refused: " + why
                if "refused" not in told.get(u.number, set()) and why != "it changes nothing":      # an edit that changes nothing is the model saying the sentence stands
                    noted.setdefault(u.number, set()).add("refused")
                    notes.setdefault(u.number, []).append(f"an edit of yours was not applied ({why}): '{e['sentence']}'. If the analysis does show a fault there, give the edit "
                                                          f"again with `word` naming the word of the analysis it rests on")
                continue
            stats["edits_applied"] += 1
            if before and issue:
                stats[issue + "_edits"] += 1
            record["status"] = why
            if before:                                            # what the edit changed, worked out by the code: the words that are gone and the words in their place
                record["find"], record["replace"] = changed_span(before, new)
                record["words_replaced"] = words_replaced(before, new)
            candidate[u.number] = new
            named_now.setdefault(u.number, set()).update(named_words(u, e["word"]))
        changed = [u for u in todo if u.number in candidate and candidate[u.number] != best[u.number] and candidate[u.number] not in history[u.number]]
        stats["oscillation"] += sum(1 for u in todo if u.number in candidate and candidate[u.number] != best[u.number] and candidate[u.number] in history[u.number])
        record = {"pass": k, "kind": "edit", "asked": [u.number for u in todo], "problems": shown, "lines": {u.number: candidate.get(u.number, best[u.number]) for u in active},
                  "changed": [u.number for u in changed], "verdicts": {}, "decisions": {}}
        tr.runlog.keep(f"stage3.pass{k}.txt", "\n".join(f"{u.number} {candidate.get(u.number, best[u.number])}" for u in active) + "\n")
        after = {u.number: problems(u, candidate[u.number], named_now.get(u.number, set())) for u in changed}
        record["edited_problems"] = {n: v for n, v in after.items() if v}
        verdicts: dict[str, tuple[str, str]] = {}
        gone = {u.number: words_replaced(best[u.number], candidate[u.number]) if best[u.number] else 0 for u in changed}
        overreach = {u.number for u in changed                    # the fault is a word or a formula left out, and the edit takes words out of the sentence: more than its fault asks
                     if judging and found[u.number] and all(x.startswith(ADDS) for x in found[u.number]) and gone[u.number] > ADDS_MAY_TAKE}
        pasting = {u.number for u in changed                      # a meaning of the analysis pasted in where the sentence before had none: never the price of another mend
                   if judging and any(x.startswith(COPIED) and x not in found[u.number] for x in after[u.number])}
        # A sentence of the translation that is divided between numbered sentences is decided as one: an edit of one part may not break it at the join, the judge is given the
        # parts together, and they are kept or put back together (qwen's '… looked back and saw that' | 'the five collections are empty …': the second part was replaced by a
        # sentence of its own, the first kept its half, and the mend of the first alone 'said less')
        changed_n = {u.number for u in changed}
        team: dict[str, list[str]] = {}                           # a changed sentence -> the run it is one sentence with
        for joined in joined_runs(best, groups) if judging else []:
            team.update({n: joined for n in joined if n in changed_n})
        runs = sorted({tuple(r) for r in team.values()})
        now = lambda n: candidate[n] if n in changed_n else best[n]
        unfit = {u.number for u in changed if u.number in overreach or u.number in pasting or count_problems(after[u.number]) > count_problems(found[u.number])}
        broken = {n for r in runs if any((x in changed_n or y in changed_n) and not seam_ok(now(x), best[y], now(y)) for x, y in zip(r, r[1:])) for n in r if n in changed_n}
        dropped = {n for n, r in team.items() if any(m in unfit or m in broken for m in r if m in changed_n)}       # one part put back: all put back
        stats["seams"] += len(broken)
        record["joined"], record["broken"] = [list(r) for r in runs], sorted(broken)
        if judging:
            items = [(u, best[u.number], candidate[u.number], found[u.number], after[u.number]) for u in changed
                     if best[u.number] and u.number not in unfit and u.number not in team]
            for r in runs:                                        # the parts of one sentence, as one item under the first part's number
                mates = [m for m in r if m in changed_n]
                if not any(m in dropped for m in mates):
                    stats["teams"] += 1
                    items.append(([by_number[m] for m in r], " ".join(best[m] for m in r), " ".join(now(m) for m in r),
                                  [x for m in mates for x in found[m]], [x for m in mates for x in after[m]]))
            verdicts = judge(items, first=k == 1) if items else {}
        improved = 0
        for u in changed:
            history[u.number].append(candidate[u.number])
            old_n, new_n = count_problems(found[u.number]), count_problems(after[u.number])
            sound, says = verdicts.get(team[u.number][0] if u.number in team else u.number, ("yes", "same"))
            mates = [m for m in team.get(u.number, []) if m in changed_n]
            cause = ""
            if not best[u.number]:
                keep, why = True, "written: the free translation had no sentence for it"
            elif not judging:
                keep, why = True, "applied (the first edit pass alone, unjudged)"
            elif u.number in overreach:
                keep, why = False, f"the fault is a word left out, and the edit takes {gone[u.number]} words out of the sentence"
            elif new_n > old_n:
                keep, why = False, f"the check finds more problems in the edited sentence ({old_n} against {new_n})"
            elif u.number in pasting:
                keep, why = False, f"the edited sentence writes a meaning of the analysis word for word ({old_n} against {new_n} problems)"
            elif u.number in broken:
                keep, why, cause = False, f"it breaks the sentence that {', '.join(team[u.number])} are in the translation: the parts no longer fit at their join", "seam"
            elif u.number in dropped:
                keep, why, cause = False, f"it is one sentence with {', '.join(m for m in mates if m != u.number)}, whose edit was put back", "team"
            else:                                                 # the rule, applied by the code: sound English that says more of the original, or the same with fewer problems
                if mates:                                         # the parts of one sentence: their problems together, the judge's one answer
                    old_n, new_n = sum(count_problems(found[m]) for m in mates), sum(count_problems(after[m]) for m in mates)
                keep = sound == "yes" and (says == "more" or (says == "same" and new_n < old_n))
                why = f"the judge sound={sound}, says={says}, problems {old_n} against {new_n}" + (f" (decided as one sentence with {', '.join(team[u.number])})" if mates else "")
            record["decisions"][u.number] = ("B: " if keep else "A: ") + why
            for e in result.edits:
                if e["pass"] == k and e["n"] == u.number and not e["status"].startswith("refused"):
                    e["judged"] = "kept" if keep else "reverted"
            if keep:
                if not best[u.number]:
                    stats["written"] += 1
                best[u.number] = candidate[u.number]
                mended_words.setdefault(u.number, set()).update(named_now.get(u.number, set()))
                improved += 1
                stats["kept"] += 1
            else:
                stats["reverted"] += 1
                again = "If the analysis does show the fault, mend it again; if it does not, give no edit"
                new_problems = [x for x in after[u.number] if x not in found[u.number]]
                pasted = [re.match(re.escape(COPIED) + r" '([^']*)' \(for `([^`]*)`\)", x) for x in new_problems]
                if u.number in overreach:
                    kind = "overreach"
                    reason = f"the fault is a word left out: put its English at its place and change nothing else; this edit takes {gone[u.number]} words out of the sentence"
                elif cause == "seam":
                    kind = "seam"
                    reason = (f"in the translation {', '.join(team[u.number])} are one sentence, divided between them, and with this edit the parts no longer fit where "
                              "they join")
                    again = ("If the analysis does show the fault, mend the parts in the same answer so that each is a sentence of its own (the first ending with its stop), "
                             "or keep the words at the join as they are")
                elif cause == "team":
                    kind, reason = "team", why
                elif new_problems and all(pasted):                # (D6 iteration 1 left 8.2 unasked after such a put-back: its edit had the missing word and a person for subject)
                    kind = "pasted"
                    reason = "; ".join(f"for `{m.group(2)}` it writes the analysis's wording '{m.group(1)}' where the sentence has words of its own" for m in pasted)
                    again = ("If the fault you named is real, give the mend again and keep the sentence's own words for that word (for a word the sentence has no words "
                             "for, its meaning in words of your own)")
                elif new_problems:                                # at most two, so that the note does not bury the sentence (told nine, iteration 4's model built 7.1 anew)
                    kind = "check"
                    reason = "a check found in it: " + " / ".join(new_problems[:2]) + (f" / and {len(new_problems) - 2} more of the same kind" if len(new_problems) > 2 else "")
                elif sound == "no" and says == "more":
                    kind, reason = "unsound", "it mends the fault but is not sound English: a reader stumbles on it"
                    again = "Give the mend again so that the whole sentence reads as natural English"
                elif says == "less":
                    kind, reason = "judge", "a judge found that it has lost something of the original that the sentence before has, or says something the original does not"
                else:
                    kind, reason = "judge", "a judge found that it says what the sentence before says in other words: a sentence that says what its analysis says gets no edit"
                if kind not in told.get(u.number, set()):         # told once for each kind of reason: the fault may be real and the mend of it wrong
                    noted.setdefault(u.number, set()).add(kind)
                    notes.setdefault(u.number, []).append(f"an edit of yours gave '{candidate[u.number]}' and was put back ({reason}). {again}. Start again from the sentence "
                                                          f"after `Translation:`: copy it and change only what the fault requires")
        for n, kinds in noted.items():
            told.setdefault(n, set()).update(kinds)
        record["verdicts"] = {n: f"sound={s}, says={f}" for n, (s, f) in verdicts.items()}
        record["improved"] = improved
        result.passes.append(record)
        tr.runlog.keep(f"stage3.pass{k}b.txt", "\n".join(f"{u.number} {best[u.number]}" for u in active) + "\n")
        found = {u.number: problems(u, best[u.number]) for u in editable}
        if not judging:
            break
        if improved == 0 and not notes:
            stats["converged"] = True
            break
        if k == last_pass and (improved or notes):
            stats["backstop"] = any(found.values())               # the passes ran out with a problem still standing: reported, not hidden
    stats["problems_at_end"] = sum(count_problems(v) for v in found.values())
    for u in active:                                              # a sentence the free translation left out and the model never wrote: its glosses stand, said so
        if not best[u.number]:
            best[u.number] = " ".join(t.gloss for t in u.tokens if not t.punct)
            u.rejected.append("stage 3: the free translation has no sentence for this one and the model wrote none; its glosses stand")
            stats["fallback"] += 1
    stats["sentences_edited"] = sum(1 for u in active if base.get(u.number) and best[u.number] != base[u.number])
    stats["sentences_replaced"] = sum(1 for u in active if base.get(u.number) and not u.title          # more than half of the free translation's words gone from the sentence
                                      and 2 * words_replaced(base[u.number], best[u.number]) > len(words_of(base[u.number])))
    stats["unchanged"] = sum(1 for u in active if base.get(u.number) and best[u.number] == base[u.number])
    stats["translation_words"] = sum(len(words_of(base[u.number])) for u in active if base.get(u.number) and not u.title)
    stats["words_replaced"] = sum(words_replaced(base[u.number], best[u.number]) for u in active if base.get(u.number) and not u.title)
    tr.runlog.keep_json("stage3.edits.json", result.edits)
    tr.runlog.keep_json("stage3.passes.json", result.passes)

    return finish(tr, units, best, result, stats, t0)


def finish(tr, units: list, best: dict[str, str], result: Stage3Result, stats: dict, t0: float) -> Stage3Result:
    """The conventions on each unit's line, in document order, then the warnings; sets each unit's ``translation`` and keeps the
    stage's files."""
    active = [u for u in units if u.source.strip() and not u.kept_source]
    result.model_lines = dict(best)
    for u in units:
        if u.kept_source or not u.source.strip():
            continue
        result.lines[u.number] = tr._finish_line(u, best[u.number])
    tr._title_forms(units)                                        # the title as the source writes it, with its English in parentheses
    for u in units:
        if u.number in result.lines:
            result.lines[u.number] = u.translation
    if not tr.s.plain_terms:
        tr._enforce_first_use_conventions([u for u in units if not u.kept_source])
        for u in units:
            if u.number in result.lines:
                result.lines[u.number] = u.translation
    for u in units:
        if u.number in result.lines:
            found = warnings_for(tr, u, result.lines[u.number])
            seen = [n for n, text in result.lines.items() if text == result.lines[u.number] and n != u.number and len(text.split()) >= 5]
            if seen:
                found.append("the same line as " + ", ".join(seen))
            if found:
                result.warnings[u.number] = found
    stats.update(seconds=round(time.time() - t0, 2), warnings=sum(len(v) for v in result.warnings.values()))
    result.stats = stats
    tr.runlog.keep("stage3.txt", "\n".join(f"{u.number} {result.lines[u.number]}" for u in active) + "\n")
    tr.runlog.keep_json("stage3.json", [{"n": u.number, "source": u.source, "model": result.model_lines.get(u.number, ""), "final": result.lines.get(u.number, ""),
                                         "warnings": result.warnings.get(u.number, [])} for u in active])
    tr.runlog.stage("stage3", **stats)
    return result


def from_text(tr, units: list, text: str) -> Stage3Result:
    """Stage 3's lines read from a recorded text (``stage3.txt``: numbered lines): the same conventions and warnings, and no model call.
    A unit the text has no line for keeps its glosses, as when the model leaves one out."""
    t0 = time.time()
    active = [u for u in units if u.source.strip() and not u.kept_source]
    mark_titles(active)
    lines = parse_lines(text, [u.number for u in active])
    stats = {"units": len(active), "recorded": True, "edit_passes": 0, "edit_calls": 0, "judge_calls": 0, "reasks": 0, "converged": False, "oscillation": 0, "backstop": False,
             "fallback": 0}
    for u in active:
        if u.number not in lines:
            lines[u.number] = " ".join(t.gloss for t in u.tokens if not t.punct)
            u.rejected.append("stage 3: the recorded text has no line for this sentence; its glosses stand")
            stats["fallback"] += 1
    result = Stage3Result()
    result.passes.append({"pass": 0, "kind": "recorded", "lines": dict(lines)})
    tr.runlog.keep("stage3.pass0.txt", text if text.endswith("\n") else text + "\n")
    return finish(tr, units, lines, result, stats, t0)
