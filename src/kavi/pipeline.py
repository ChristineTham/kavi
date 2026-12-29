"""The unified translation pipeline.

Regardless of whether the user chooses interlinear or prose output:
1. Every translatable block is segmented into units (sentences, verse lines, headings, list items, or table cells).
2. The units are analysed word by word using the language lexicon (DPD for Pāḷi; vidyut and Cologne for Sanskrit).
3. The unified model selects candidate parses, generates word-by-word glosses, and drafts the translation.
4. An agentic self-improving loop (review harness + revision turns) evaluates and improves the translation
   against the candidate parses, glossary rulings, and conventions.
5. Deterministic linting enforces technical terms and house styles.

Output rendering:
- Prose-only output (default): the interlinear lines are omitted, producing clean translated prose
  with the Markdown formatting and layout preserved exactly from the original text.
- Interlinear output (--interlinear): four lines per unit (source, analysis symbols, glosses, translated prose).
- Both forms are always accessible via Result.markdown, Result.en_markdown, and Result.interlinear_markdown.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import re
import sys
import time
import unicodedata
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Callable

from .chunks import CannotHalve, TokenEstimator, output_budget, pass_cost, plan, run_pass
from .cologne import nasal_variants
from .config import Settings
from .dpd import DPD, VERB_POS, Analysis, Headword, analyse_text, analysis_table
from .glossary import honorific_form
from .interlinear import (
    ANALYSIS_SCHEMA, COMPOUND_SCHEMA, analysis_prompt, analysis_system_prompt, analysis_unit_lines, parse_analysis, word_indices,
    Parse, Token, adverb_only, analyse_tokens, backtick_curb, format_mantra,
    is_source, modern, privative_rest, same_word, terms_of, token_terms, reconcile_case, units_pieces, vocative_rule,
    _clean_quotes, _conventional, _shown_meaning, mend_spelling,
)
from .language import ENCLITICS, LANGUAGE, PRONOUNS, SANDHI_MARKS, junction_marked, particles, pronoun_english, senses, set_language
from .lint import PARTICLE_ENGLISH, Finding, lint, HONORIFICS, HONORIFIC_MEANINGS, _clean_dict_gloss, _glossary_stem, _inside, _protected, dictionary_leak, gloss_once, renderings, term_key, trim_leak, undouble
from .models import ModelPool, Reply, clear_metal_cache
from .ollama import thinking_sampling
from . import stage1, stage3
from .runlog import RunLog
from .spelling import australian
from .segment import (
    Block, HAS_LETTERS_RE, PH_RE, parse_markdown, placeholders_ok, protect,
    render, restore, sanitise_markdown_angles, word_count,
)

Progress = Callable[[str], None]


@dataclass
class Unit:
    """One translatable piece: a sentence, heading, list item or table cell."""
    block: Block
    cell: tuple[int, int] | None = None          # (row, col) for a table cell
    source: str = ""                            # text as it stands in the document
    masked: str = ""                            # with placeholders
    kept: list[str] = field(default_factory=list)
    number: str = ""                            # e.g. "1.1" or "0.2"
    verse: bool = False
    tokens: list[Token] = field(default_factory=list)
    analyses_override: list[Analysis] | None = None
    draft: str = ""
    current: str = ""
    rejected: list[str] = field(default_factory=list)
    lint: list[Finding] = field(default_factory=list)
    open_findings: list[Finding] = field(default_factory=list)
    kept_source: bool = False
    answered: bool = False                      # the model's own answer parsed (glosses and a translation)
    opens: bool = True                          # the first unit of its paragraph or verse: a capital
    closes: bool = True                         # the last: a full stop (a paragraph)
    allowed: set[str] = field(default_factory=set)               # the words that may stand in backticks (address_keys): its describing words of address and its glossary terms
    address: set[str] = field(default_factory=set)               # of those, the describing words of address of its chunk
    terms: dict[str, str] = field(default_factory=dict)          # its glossary terms, stem -> rendering (not an adverbial use, not an honorific)
    core: set[str] = field(default_factory=set)                  # of those, the stems of its own words (not a member of a compound)
    rests: set[str] = field(default_factory=set)                 # and the terms that a word with the privative nis-/nir- stands on (niṣprapañca: prapañca)
    members: set[str] = field(default_factory=set)               # and the terms that are members of its compounds (rāgadveṣa: rāga, dveṣa), when it is no name or honorific
    leaks: list[str] = field(default_factory=list)               # Stage 2: the word glosses into which dictionary-entry text had leaked, as they came
    unanswered: set[int] = field(default_factory=set)            # Stage 2: the words the model left unanswered (the lexicon's first reading and dictionary meaning stand)
    s2_cached: bool = False                                      # Stage 2: its answer came from the cache
    title: bool = False                                          # Stage 3: a heading, or a line that only repeats it: its English is the free translation's, and it is not analysed
    departures: int = 0                                          # Stage 2: the words where the model's number named a candidate other than the first
    kept_first: int = 0                                          # and of those, the words where the lexicon's first candidate stood (parse policy lexicon)

    @property
    def text(self) -> str:
        return self.source

    @property
    def translation(self) -> str:
        """The latest text, with the inline markup still as placeholders (``final`` restores it)."""
        return self.current or self.draft or self.masked or self.source

    @translation.setter
    def translation(self, val: str) -> None:
        self.current = val

    @property
    def final(self) -> str:
        return restore(self.translation, self.kept) if self.kept else self.translation


    @property
    def words(self) -> int:
        return word_count(self.masked or self.source)

    @property
    def analyses(self) -> list[Analysis]:
        if self.analyses_override is not None:
            return self.analyses_override
        if not self.tokens:
            return []
        out: list[Analysis] = []
        for t in self.tokens:
            if t.analysis is None:
                continue
            if t.chosen and t.chosen.headword:
                ch = t.chosen.headword
                if t.chosen.case:
                    p_str = " ".join(x for x in (t.chosen.gender, t.chosen.case, t.chosen.number) if x)
                    ch = replace(ch, parses=[p_str])
                rest = [h for h in t.analysis.headwords if h is not t.chosen.headword]
                out.append(replace(t.analysis, headwords=[ch] + rest))
            else:
                out.append(t.analysis)
        return out

    @analyses.setter
    def analyses(self, val: list[Analysis]) -> None:
        self.analyses_override = val

    def analysis_line(self) -> str:
        return " ".join(t.parse.symbols() for t in self.tokens if not t.punct)

    def gloss_line(self) -> str:
        return " | ".join(t.gloss or t.surface for t in self.tokens if not t.punct)


@dataclass
class Result:
    markdown: str                                 # the page the caller asked for
    units: list[Unit]
    seconds: float
    model_calls: int
    en_markdown: str = ""                         # the plain-English page (Stage 3's lines in the document's layout)
    interlinear_markdown: str = ""                # the four-line interlinear page
    first_pass_en: str = ""                       # the Stage 1 page
    stage1_text: str = ""                         # Stage 1's free translation of the whole text
    stage1: object = None                         # stage1.Stage1Result
    stage2: dict = field(default_factory=dict)    # Stage 2's facts: passes, halvings, re-asks, unanswered words
    stage3: object = None                         # stage3.Stage3Result
    runlog: object = None                         # the run's calls and kept files

    @property
    def analyses(self) -> list[Analysis]:
        seen: set[str] = set()
        out = []
        for u in self.units:
            for a in u.analyses:
                if a.key not in seen:
                    seen.add(a.key)
                    out.append(a)
        return out

    def table(self) -> str:
        return analysis_table(self.analyses)

    def report(self) -> str:
        """What the run did and what is doubtful in it: each stage's facts, then every unit with its analysis, its checker findings
        and its warnings. The warnings never changed a line; they are for the loops and for the author's reading."""
        lines = ["# Run report", ""]
        if self.stage1 is not None:
            s = self.stage1.stats
            lines += ["## Stage 1: the free translation", "",
                      f"{s.get('passes', 0)} pass(es), {s.get('continuations', 0)} continuation(s), {s.get('tails', 0)} tail pass(es); "
                      f"{s.get('words_source', 0)} source words, {s.get('words_english', 0)} English; complete: {s.get('complete')}; "
                      f"paragraphs matched to blocks: {s.get('matched')}.", "", self.stage1_text, ""]
        if self.stage2:
            s2 = self.stage2
            compounds = f"compound glosses asked again: {s2['compound_asks']}, changed: {s2.get('compound_changed', 0)}; " if s2.get("compound_asks") else ""
            lines += ["## Stage 2: lines 2 and 3", "",
                      f"{s2.get('asked', 0)} unit(s) asked, {s2.get('cached', 0)} from the cache, {s2.get('passes', 0)} pass(es), "
                      f"{s2.get('halvings', 0)} halving(s), {s2.get('reasks', 0)} re-ask(s); words unanswered: {s2.get('unanswered', 0)}; {compounds}"
                      f"whole source: {s2.get('whole_source', '')}; parse policy: {s2.get('parse_policy', 'model')}, the model's number named another candidate "
                      f"than the first for {s2.get('model_departures', 0)} word(s), of which {s2.get('kept_first', 0)} the lexicon's first candidate kept.", ""]
        if self.stage3 is not None:
            s3 = self.stage3.stats
            lines += ["## Stage 3: line 4", "",
                      f"{s3.get('units', 0)} unit(s): {s3.get('unchanged', 0)} are the free translation's own words unchanged, {s3.get('sentences_edited', 0)} were edited "
                      f"(in {s3.get('sentences_replaced', 0)} of them more than half the words changed), {s3.get('written', 0)} written new (the free translation had no sentence for "
                      f"them), glosses stood in for {s3.get('fallback', 0)}; of the {s3.get('translation_words', 0)} words of the free translation Stage 3 replaced "
                      f"{s3.get('words_replaced', 0)}. Edit passes {s3.get('edit_passes', 0)} ({s3.get('edit_calls', 0)} call(s)): {s3.get('edits_proposed', 0)} edit(s) proposed, "
                      f"{s3.get('edits_applied', 0)} applied ({s3.get('grammar_edits', 0)} grounded on the grammar Stage 2 gives a word, {s3.get('meaning_edits', 0)} on its meaning), "
                      f"{s3.get('edits_refused', 0)} refused (of them {s3.get('ungrounded', 0)} because they named no word of the sentence's analysis, or neither its grammar nor its "
                      f"meaning: no ground in Stage 2); the code works out what each edit changed (`stage3.edits.json`); words of the analysis with no English in their sentence, "
                      f"found by the alignment call: {s3.get('no_english', 0)}; judge calls {s3.get('judge_calls', 0)}, edited sentences kept {s3.get('kept', 0)}, put back {s3.get('reverted', 0)}; "
                      f"problems the checks found: {s3.get('problems_at_start', 0)} at the start, {s3.get('problems_at_end', 0)} at the end; converged: {s3.get('converged')}; "
                      f"backstop reached: {s3.get('backstop')}; oscillations refused: {s3.get('oscillation', 0)}; re-asks {s3.get('reasks', 0)}; warnings {s3.get('warnings', 0)}.", ""]
        lines += ["## Units", ""]
        for i, u in enumerate(self.units, 1):
            num = f"Segment {u.number}" if u.number else f"Segment {i}"
            lines.append(f"### {num}\n\n> {u.source}\n\n{u.final}")
            if u.tokens:
                lines.append("\n**Analysis:**")
                for n, t in enumerate(u.tokens, 1):
                    if not t.punct:
                        flag = " (unanswered: the lexicon's reading)" if n in u.unanswered else ""
                        lines.append(f"- {n}. {t.surface} → {t.parse.symbols()} “{t.gloss}”{flag}")
            if u.lint:
                lines.append("\n**Checker:**")
                lines.extend(f"- {'fixed' if f.severity == 'fix' else 'to fix'}: {f}" for f in u.lint)
            if self.stage3 is not None and u.number in self.stage3.warnings:
                lines.append("\n**Warnings:** " + "; ".join(self.stage3.warnings[u.number]))
            if u.open_findings:
                lines.append("\n**Unresolved:** " + "; ".join(str(f) for f in u.open_findings))
            for rej in u.rejected:
                lines.append(f"- {rej}")
            lines.append("")
        return "\n".join(lines)


CASE_WORDS = {"instr": "by", "dat": "to", "abl": "from", "gen": "of", "loc": "in"}        # the English word that carries a name's case, shown beside the name in the text

LAYOUT_MARKS_RE = re.compile(r"\s*(?:/{1,2}|\|{1,2}|‖|।{1,2}|॥)\s*$")     # the daṇḍa that closes a line or a verse
EPITHET_RE = re.compile(r"`([^`\n]+)`\s*\(([^()\n]*)\)")


def address_keys(word: str) -> set[str]:
    """A word of address as the draft may write it: the avagraha of 'mite is often written out (amite)."""
    key = unicodedata.normalize("NFC", word).lower().lstrip("'’‘ʼ")
    return {key, "a" + key} if word[:1] in "'’‘ʼ" else {key}


def unwrap_unlisted(text: str, addressable: set[str]) -> str:
    """The Stage 1 draft writes `word` (English) for a describing word of address and for nothing else: where the word
    has no reading as a vocative in the chunk (a nominative predicate), the English stands alone."""
    return EPITHET_RE.sub(lambda m: m.group(0) if address_keys(m.group(1)) & addressable else m.group(2).strip(), text)


def clean_reply(text: str) -> str:
    """What the text's own marks left in a reply: the marks, the dots and the braces."""
    text = text.replace("‹", "").replace("›", "").replace("«", "").replace("»", "").replace("·", " ")
    return re.sub(r"\s*\{[^{}]*\}", "", text)


def settle_braces(text: str, glosses: list[tuple[str, str]]) -> str:
    """What a reply made of its segment's braces: two English words offered and both written ("by that therefore",
    "who/which") become the first, and the note of an accusative brace copied with its word ("you, object") is dropped.
    Only what this segment's braces offered: "the agent, object and instrument" elsewhere is text."""
    for _, english in glosses:
        english, _, note = english.partition(", ")
        options = english.split(" / ")
        if note:
            text = re.sub(r"(?<!\w)(" + "|".join(map(re.escape, options)) + rf"),\s*{re.escape(note)}\b", r"\1", text, flags=re.I)
        if len(options) > 1:
            text = re.sub(r"(?<!\w)" + r"(?:\s*/\s*|\s+)".join(map(re.escape, options)) + r"(?!\w)", options[0], text, flags=re.I)
    return text


def _whole(form: str, before: str = "", after: str = "") -> str:
    """The pattern of a form as a whole word of a source line: not inside a longer word, not after an apostrophe (an elided
    a- belongs to its word), and not where one of the line's own marks (``before``, ``after``) already stands."""
    return rf"(?<![\w'’‘{before}]){re.escape(form)}(?![\w{after}])"


def mark_words(line: str, describing: set[str], bare: set[str] = frozenset(), cases: dict[str, str] | None = None) -> str:
    """Each describing word of address between ‹ and ›, and each name, title or kinship word between « and », where it stands
    as a whole word of the line: marks that show a draft which words are written `word` (English) and which are copied bare
    (a single kind of mark left both unsure). The marks are not copied. A word written with the avagraha is shown with its
    elided a- restored (amite for 'mite): a far sentence about it did nothing, the restored word in place is complete. A name in
    an oblique case is followed by the English word that carries its case, in braces («devadattasya»{of}): the sentence far
    above that says the case word is still written was not followed, the word in place is."""
    cases = cases or {}
    for words, (left, right) in ((bare, "«»"), (describing, "‹›")):
        for w in sorted(words, key=len, reverse=True):
            for form in {w} | ({"'" + w[1:]} if w.startswith("a") else set()):
                line = re.sub(_whole(form, "‹«", "›»"), lambda m, w=w, left=left, right=right: f"{left}{w}{right}" + (f"{{{cases[w]}}}" if left == "«" and w in cases else ""), line)
    return line


FUSED_LONG = {"a": "ā", "ā": "ā", "i": "ī", "ī": "ī", "u": "ū", "ū": "ū"}          # two like vowels at a junction are one long vowel in the written word


def align_members(word: str, members: list[str]) -> list[str] | None:
    """A compound's written word cut into one piece for each member, or None where the members do not spell it out. A member ending in -s stands as the
    visarga, -r, -ś or -ṣ before the next member (cakṣus: cakṣuḥ, cakṣur) and -as as -o before a voiced consonant (manas: mano-). Where a member ends in a vowel and
    the next begins with the like vowel, the word has one long vowel for both (citta + āvaraṇa is cittāvaraṇa, viparyāsa + atikrānta is viparyāsātikrānta): the
    pieces are the members with their own vowels restored. The last piece is what is left."""
    pieces: list[str] = []
    pos, fused = 0, False                                        # fused: the long vowel at ``pos`` belongs to the previous member and to this one
    for i, m in enumerate(members):
        start = pos + 1 if fused else pos
        body = m[1:] if fused else m
        if i == len(members) - 1:
            rest = word[start:]
            if not rest or not rest.startswith(body[:max(2, min(3, len(body)))]):
                return None
            return pieces + [m[0] + rest if fused else rest]
        got = word[start:start + len(body)]
        nxt = members[i + 1]
        if got == body:
            piece, used, fused_next = got, len(got), False
        elif body.endswith("s") and got[:-1] == body[:-1] and got[-1:] in "ḥrśṣs":
            piece, used, fused_next = got, len(got), False
        elif body.endswith("as") and word[start:start + len(body) - 1] == body[:-2] + "o":
            piece, used, fused_next = word[start:start + len(body) - 1], len(body) - 1, False
        elif (m[-1:] in FUSED_LONG and nxt[:1] in FUSED_LONG and FUSED_LONG[m[-1]] == FUSED_LONG[nxt[0]]
              and word[start:start + len(body) - 1] == body[:-1] and word[start + len(body) - 1:start + len(body)] == FUSED_LONG[m[-1]]):
            piece, used, fused_next = m, len(body) - 1, True       # the member restored; its last vowel is the long vowel the next member shares
        else:
            return None
        pieces.append(m if fused and piece == body else (m[0] + piece if fused else piece))
        pos, fused = start + used, fused_next
    return pieces


def term_spans(members: list[str], glossary: dict[str, str]) -> list[tuple[int, int, str]]:
    """The glossary terms among a compound's members as (first, end, stem), the longest run of members first (sva + bhāva is svabhāva), a term with no
    ruling (an empty rendering) left out."""
    spans: list[tuple[int, int, str]] = []
    i = 0
    while i < len(members):
        for j in range(len(members), i, -1):
            joined = "".join(members[i:j])
            key = joined if glossary.get(joined) else next((v for v in nasal_variants(joined) if glossary.get(v)), "")
            if key:
                spans.append((i, j, key))
                i = j
                break
        else:
            i += 1
    return spans


def split_fused(line: str, fused: list[tuple[str, list[str]]]) -> str:
    """The words that sandhi fused with a small word, shown in the line as their parts joined by · (nāgacchasi as
    na·āgacchasi): a model reads a fused word whole and loses the small word, but obeys what stands in its place."""
    for src, parts in fused:
        line = re.sub(_whole(src, "‹·", "›·"), lambda m: "·".join(parts), line)
    return line


def gloss_particles(line: str, pairs: list[tuple[str, str]]) -> str:
    """Each particle or pronoun of the line followed by its English in braces (api{too / even}): a draft drops a small word
    unless the English stands beside it."""
    for word, english in pairs:
        line = re.sub(_whole(word, "‹", "›{"), lambda m: f"{m.group(0)}{{{english}}}", line)
    return line


SENTENCE_END_RE = re.compile(r"[.!?…][\"'”’)\]*_`]*$")


def close_sentence(text: str) -> str:
    """A paragraph or verse ends with a full stop: put one where the model left a comma, a semicolon or nothing."""
    text = text.rstrip()
    if not text or SENTENCE_END_RE.search(text):
        return text
    return re.sub(r"[,;:\s]+$", "", text) + "."


def echo_of(text: str, src: str) -> bool:
    """The model copied the source line instead of translating it: most of the words of its line are words of the source
    (a line of one or two words is a name or a title, which stays as it is)."""
    words = [w for w in re.findall(r"\w+", text.lower()) if len(w) >= 3]
    have = set(re.findall(r"\w+", src.lower()))
    return len(words) >= 3 and sum(w in have for w in words) >= 0.6 * len(words)


LAYOUT_MARK_ANY_RE = re.compile(r"(?<![\w`])(?:/{1,2}|\|{1,2}|‖|।{1,2}|॥)(?![\w`])")      # the daṇḍa, wherever it stands
BRACKET_RE = re.compile(r"\[([^\[\]\n]*)\]")                                            # a supplied word in square brackets
TICK_RE = re.compile(r"`([^`\n]+)`(?:\s*\(([^()\n]*)\))?")                                   # `word`, with or without its English
NEGATION_RE = re.compile(r"\b(?:not|no|never|nor|neither|nothing|nobody|nowhere|none|cannot)\b|n't", re.I)      # a verb's or noun's explicit negation
NEGATIVE_WORD_RE = re.compile(r"\bnon-?\w+|\w{3,}less\b|\bun(?!der|it\b|ion|ique|iver|til\b|to\b|less\b|derstand)\w{4,}|\bwithout\b|\bfree (?:of|from)\b|\babsence\b|\black(?:s|ing)?\b|\bdevoid\b", re.I)      # a negative written in a word: non-existence, fearless, unafraid


def _keys(word: str) -> set[str]:
    """address_keys with the niggahīta and class nasals in either spelling."""
    base = {k.replace("ṁ", "ṃ") for k in address_keys(word)}
    return base | {v for k in base for v in nasal_variants(k)}


def give_way(text: str, alternative: str, rendering: str, beside: list[str] | tuple = ()) -> str:
    """A forbidden alternative of a glossary term replaced by the term's ruled rendering, wherever it stands as a word; not inside the rendering where
    that already stands (hetu: primary cause | cause: the 'cause' of 'primary cause' is no alternative, and a gloss read back from a kept file would
    grow a 'primary' each time), nor inside the rendering of another term the same word stands for (``beside``)."""
    held = [(m.start(), m.end()) for ph in (rendering, *beside) if ph for m in re.finditer(r"\b" + re.escape(ph) + r"s?\b", text, re.I)]
    return re.sub(r"\b" + re.escape(alternative) + r"s?\b",
                  lambda m: m.group(0) if any(a <= m.start() and m.end() <= b for a, b in held) else rendering, text, flags=re.I)


def clean_ticks(text: str, allowed: set[str]) -> str:
    """Backticks are for a glossary term and for a describing word of address, and for nothing else: the English of any other
    word stands alone (a model told that technical terms keep the source word writes it round every word that looks like one)."""
    def one(m: re.Match) -> str:
        if _keys(m.group(1)) & allowed:
            return m.group(0)
        return m.group(2).strip() if m.group(2) is not None else m.group(1)
    return TICK_RE.sub(one, text)


def wrap_bare_terms(text: str, terms: dict[str, str]) -> str:
    """A glossary term written with its rendering in parentheses and no backticks (ākāśa (space)) is the house form without its marks."""
    for stem, gloss in terms.items():
        plurals = "|".join(map(re.escape, [gloss, gloss + "s", gloss + "es"]))
        text = re.sub(rf"(?<![`\w])({re.escape(stem)})\s*\(\s*({plurals})\s*\)", r"`\1` (\2)", text, flags=re.I)
    return text


def _forms_of(t: Token) -> list[str]:
    """The forms of a word a model may write for it: as the text has it, then its lemma and its stem (modern spelling)."""
    out = [t.surface]
    for form in ((t.chosen.lemma if t.chosen is not None else ""), (t.first.headword.stem if t.first is not None and t.first.headword is not None else "")):
        form = modern(form)
        if len(form) >= 4 and form not in out and form.lower() != t.surface.lower():
            out.append(form)
    return out


def fold_source_words(text: str, tokens: list[Token], allowed: set[str]) -> str:
    """A model that writes the source word beside its English (multiform `bahurūpā`, alone ekā) says each word twice: the source word
    (its form in the text, its lemma or its stem) goes where its gloss already stands in the sentence, and is replaced by the gloss where it
    does not. A name, an honorific or a title stays, in its bare form (tathāgatam: Tathāgata); a glossary term or a describing word of
    address stands as it is."""
    for t in tokens:
        first = t.first
        head = first.headword if first is not None else None
        if t.punct or not t.gloss or len(t.surface) < 3:
            continue
        if head is not None and (head.kind in ("name", "honorific") or head.stem.lower() in HONORIFICS):
            form = modern(honorific_form(head.stem, t.surface, head.parses, getattr(head, "family_set", "")) if head.kind != "name" else head.stem.capitalize())
            for other in _forms_of(t):
                if form and not (_keys(other) & allowed):          # a name or an honorific is bare in every case: `Śāriputra` (Śāriputra), `ārya` (noble) is the word
                    text = re.sub(rf"`{re.escape(other)}`(?:\s*\([^()\n]*\))?", lambda _, f=form: f, text, flags=re.I)
                if form and other != form:
                    text = re.sub(rf"(?<![\w`]){re.escape(other)}(?!\w)", lambda _, f=form: f, text)    # (not a word in backticks)
            continue
        if _keys(t.surface) & allowed or t.gloss.lower() == t.surface.lower():
            continue
        for form in _forms_of(t):
            if _keys(form) & allowed:
                continue                                    # the term itself, as the house form writes it after its first use (gantṛ), is no word left over
            m = re.search(rf"(?<![\w`])(?:`{re.escape(form)}`|{re.escape(form)})(?!\w)(?!\s*\()", text)
            if m is None:
                continue
            rest = (text[:m.start()] + " " + text[m.end():])
            content = [_stem(w) for w in re.findall(r"[^\W\d_]+", t.gloss) if w.lower() not in GLOSS_STOP]
            have = {_stem(w) for w in re.findall(r"[^\W\d_]+", rest)}
            text = re.sub(r"\s+([,;.!?])", r"\1", re.sub(r"\s{2,}", " ", rest)).strip() if content and all(w in have for w in content) \
                else text[:m.start()] + t.gloss + text[m.end():]
            break
    return text


def finish_line(text: str, opens: bool, closes: bool, para: bool, keep_brackets: bool = False) -> str:
    """What the discourse pass does to its draft, done to the text of the later stages: no layout marks, no brackets round a
    supplied word (unless the source has brackets there: a title's [saṃkṣiptamātṛkā]), a capital where a paragraph or verse begins and a
    full stop where a paragraph ends."""
    text = LAYOUT_MARK_ANY_RE.sub(" ", text)
    if not keep_brackets:
        text = BRACKET_RE.sub(r"\1", text)
    text = re.sub(r"\s+([,;.!?])", r"\1", re.sub(r"\s{2,}", " ", text)).strip()
    text = re.sub(r"\b(the|a|an|of|to|in|by|with|from|for)\s+\1\b", r"\1", text, flags=re.I)     # "the the greatness": a gloss that brings its own article
    text = re.sub(r"\b([Aa])(?= `?[AEIOUaeiouĀĪŪāīūṛ])(?= `?\w*[āīūṃṁṅñṭḍṇḷṛṝśṣḥ])", r"\1n", text)       # "an `āryasatya`", not "a `āryasatya`"
    if opens and text:
        if text.startswith("`") and len(text) > 1:
            text = "`" + text[1].upper() + text[2:]
        else:
            text = text[:1].upper() + text[1:]
    return close_sentence(text) if closes and para else text


GLOSS_STOP = {"the", "a", "an", "of", "by", "to", "in", "from", "with", "for", "at", "on", "into", "through", "among", "and", "or", "as",
              "is", "are", "be", "been", "being", "was", "were", "it", "this", "that", "these", "those", "who", "which", "not"}


def _stem(word: str) -> str:
    word = word.lower().strip("'’")
    if word.endswith("ves"):
        return word[:-3] + "f"                                   # selves, lives
    for suffix in ("ing", "ed", "es", "s", "ly"):
        if len(word) > len(suffix) + 3 and word.endswith(suffix):
            return word[: -len(suffix)]
    return word


def unrendered(text: str, tokens: list[Token]) -> list[tuple[str, str]]:
    """The particles of a unit (api, iva, eva, ca, kho: the closed set of small words the discourse pass shows with their English)
    whose English the sentence does not render: (word, English). Only these: a small word's English is a set the lexicon knows, where
    a noun's or verb's gloss, or the gloss a model gave an indefinite (kutaś cit), is a choice the sentence may rightly make
    otherwise, and forcing it into a sentence that had it right would make the line worse."""
    table = particles()
    out = []
    for t in tokens:
        first = t.first
        if t.punct or first is None or first.headword is None or not any(p.kind == "ind" for p in t.candidates):
            continue
        stem = first.headword.stem.replace("ṁ", "ṃ")
        if stem not in table or stem == "sma":
            continue
        options = set(table[stem].split(" / ")) | set(PARTICLE_ENGLISH.get(stem, ()))
        alpha = [o for o in options if o[:1].isalpha()]
        if alpha and not any(re.search(rf"(?<![\w`]){re.escape(o)}(?![\w`])", text, re.I) for o in alpha):
            out.append((t.surface, table[stem].split(" / ")[0]))
    return out


GRAMMAR_TAG_RE = re.compile(
    r"\[(?:neuter|masculine|feminine|nominative|accusative|instrumental|dative|ablative|genitive|locative|vocative|"
    r"singular|plural|dual|past|present|future|optative|imperative)[^\]]*\]|\(\s*past\s*\)", re.I)


def _untranslated_words(text: str, analyses: list[Analysis], glossary: dict[str, str]) -> set[str]:
    """Words of the source standing in the English as they are (outside backticks and italics): a finite verb or absolutive of four
    letters, or any other word of five. A name, an honorific, a kinship word and a glossary stem are bare by rule."""
    out = set()
    for a in analyses:
        h = a.headwords[0] if a.headwords else None
        if h is None or h.kind or h.stem.lower() in HONORIFICS or h.stem in glossary:
            continue
        if len(a.surface) < (4 if (h.pos in VERB_POS or h.pos == "abs") else 5):
            continue
        for form in {a.surface, modern(h.stem)} if len(h.stem) >= 5 else {a.surface}:
            if re.search(r"(?<![`\w*])" + re.escape(form) + r"(?![`\w*])", text, re.I):
                out.add(a.surface.lower())
    return out


class Translator:
    def __init__(self, settings: Settings, dpd: DPD, models: ModelPool, progress: Progress | None = None,
                 use_cache: bool = True, runlog: RunLog | None = None):
        self.s = settings
        self.dpd = dpd
        set_language(dpd)
        self.models = models
        self.progress = progress or (lambda msg: sys.stderr.write(msg + "\n"))
        self.calls = 0
        self.runlog = runlog or RunLog()                 # every model call and every kept file of the run (runlog.py)
        self._estimate = TokenEstimator()                # prompt tokens from text, corrected by what the server counts
        self._names_capitalised = True                   # does the text capitalise names? (``_capitalises_names``, set when Stage 2 starts)
        self.overruns = 0                                # calls that spent their whole budget thinking and wrote no answer (asked again without thinking)
        self.cache_path = settings.cache_dir / "translations.json" if use_cache else None
        self.cache: dict[str, dict] = {}
        if self.cache_path and self.cache_path.exists():
            try:
                self.cache = json.loads(self.cache_path.read_text(encoding="utf-8"))
            except (ValueError, OSError):        # truncated or unreadable: start afresh
                self.cache = {}
        self._seen_spans: set[str] = set()
        self._dirty = False
        self._glossed: set[str] = set()

    # -- cache ------------------------------------------------------------------------


    def save_cache(self) -> None:
        if self.cache_path and self._dirty:              # nothing new: the file is left as it is
            self._dirty = False
            self.cache_path.parent.mkdir(parents=True, exist_ok=True)
            tmp = self.cache_path.with_suffix(".json.tmp")
            tmp.write_text(json.dumps(self.cache, ensure_ascii=False), encoding="utf-8")
            tmp.replace(self.cache_path)

    # -- analysis ---------------------------------------------------------------------

    def analyse(self, text: str) -> list[Analysis]:
        return analyse_text(self.dpd, text)

    def _translatable(self, text: str) -> bool:
        """Letters outside the inline markup, in the source language."""
        bare = PH_RE.sub(" ", protect(text)[0])
        return bool(HAS_LETTERS_RE.search(bare)) and is_source(self.dpd, bare)

    @staticmethod
    def _unit(block: Block, text: str, number: str, **kw) -> Unit:
        masked, kept = protect(text)                     # links, footnote marks, tags and code spans as %%n%%
        return Unit(block=block, source=text, masked=masked, kept=kept, number=number, **kw)

    @staticmethod
    def _fit_placeholders(unit: Unit, text: str) -> str:
        """A translation that lost, repeated or invented a placeholder: the strays go and the missing ones are put
        at the end, so that no link or footnote mark of the source is dropped from the page."""
        if not unit.kept or placeholders_ok(text, unit.masked):
            return text
        if not PH_RE.search(text) and all(k in text for k in unit.kept):
            return text                                  # the markup itself stands in the text
        seen: set[str] = set()

        def once(m: re.Match) -> str:
            n = m.group(1)
            if int(n) >= len(unit.kept) or n in seen:
                return ""
            seen.add(n)
            return f"%%{n}%%"

        text = re.sub(r"\s{2,}", " ", PH_RE.sub(once, text)).strip()
        missing = [f"%%{i}%%" for i in range(len(unit.kept)) if str(i) not in seen]
        return (text + " " + " ".join(missing)).strip() if missing else text

    def _title_of_names(self, unit: Unit) -> bool:
        """A heading or cell of up to three words that are all names, honorifics, technical terms or numbers."""
        if unit.block.kind not in ("heading", "table") or unit.words > 3:
            return False
        words = unit.analyses or analyse_text(self.dpd, unit.source)
        if not words:
            return False
        for a in words:
            h = a.governing(self.s.glossary_map)
            if h is None or not (h.kind or h.stem in self.s.glossary_map):
                return False
        return True

    def _gloss_once(self, text: str, exempt: frozenset[str] | set[str] = frozenset()) -> str:
        """A technical term or honorific is written `word` (gloss) on its first use in the document and as the plain word after (Sanskrit) or plain gloss after (Pāli).
        A describing word of address (``exempt``) is written `word` (English) wherever it stands."""
        text = gloss_once(text, self._seen_spans, exempt)
        self._glossed |= self._seen_spans
        return text

    def _enforce_first_use_conventions(self, units: list[Unit]) -> None:
        """Deterministically enforces the first-use convention across the entire document:
        First occurrence in text: `term` (gloss)
        Subsequent occurrences: plain term (Sanskrit) or plain gloss (Pāli)."""
        seen: set[str] = set()
        glossary = self.s.glossary_map
        is_sa = LANGUAGE.get("code") == "sa"

        for u in units:
            if u.kept_source or not u.translation or u.block.kind == "heading" or u.title:      # a title stays as the source writes it, with its English beside it
                continue
            text = u.translation

            # Preserve italicized mantras from internal term wrapping
            mantras = []
            def save_mantra(m: re.Match) -> str:
                mantras.append(m.group(0))
                return f"__MANTRA_{len(mantras)-1}__"
            text = re.sub(r"\*[^*]+\*", save_mantra, text)

            # 1. the spans already written: the first of each term stays
            text = gloss_once(text, seen, {term_key(k) for k in u.address})

            # 2. For any glossary term present in this unit's source (its own words and compound members):
            #    - First occurrence across the document: `term` (gloss).
            #    - Subsequent occurrences (Sanskrit): harmonise any bare English gloss for that stem in a unit
            #      whose source carries it (including compound members like kāmopādānaṃ -> upādāna of sensuality)
            #      so standalone and compound uses stay consistently in Sanskrit.
            stems = [_glossary_stem(h, glossary) for h in (a.governing(glossary) for a in u.analyses) if h and _glossary_stem(h, glossary) in u.core]
            stems += [s for s in u.terms if (s in u.rests or s in u.members) and s not in stems]
            # Longest English gloss first so e.g. "primary cause" (hetu) is harmonised before "cause" (pratyaya)
            stems.sort(key=lambda s: len(glossary.get(s, "")), reverse=True)
            for stem in stems:
                gloss = glossary[stem]
                if not gloss:
                    continue                         # a context-dependent term (dhamma): left alone, as in lint
                key = term_key(stem)
                if key in seen:
                    if is_sa:
                        shared = sum(1 for other in stems if glossary.get(other) == gloss) > 1
                        if not shared:
                            plurals = "|".join(map(re.escape, [gloss + "s", gloss + "es"] + ([gloss[:-1] + "ves"] if gloss.endswith("f") else [])))
                            rx_pl = re.compile(r"(?<![`\w-])(?:" + plurals + r")(?![`\w-])(?!\s*\()", re.I)
                            rx_sg = re.compile(r"(?<![`\w-])" + re.escape(gloss) + r"(?![`\w-])(?!\s*\()", re.I)
                            def _sub_bare(rx: re.Pattern, repl_word: str, s: str) -> str:
                                sp = _protected(s)
                                out, pos = [], 0
                                for mm in rx.finditer(s):
                                    if _inside(mm.start(), sp):
                                        continue
                                    # Guard English participles/verbs that collide with glossary nouns (e.g. "when feeling a vedanā", "being endowed", "is going")
                                    pre = s[max(0, mm.start() - 24):mm.start()].lower()
                                    post = s[mm.end():min(len(s), mm.end() + 24)].lower()
                                    matched_low = mm.group(0).lower()
                                    if matched_low == "feeling" and (
                                        re.search(r"\b(?:when|while|am|is|are|was|were|be|been|not)\s+$", pre)
                                        or re.match(r"\s+(?:a|an|the|this|that|these|those|it|them)\b", post)
                                    ):
                                        continue
                                    if matched_low == "being" and not re.search(r"\b(?:a|this|that|each|every|any|one|living|sentient)\s+$", pre):
                                        continue
                                    if matched_low == "going" and (
                                        re.search(r"\b(?:am|is|are|was|were|be|been|not)\s+$", pre)
                                        or re.match(r"\s+(?:to|forth|out|away|down|up|back|in|into|on)\b", post)
                                    ):
                                        continue
                                    if matched_low in ("cause", "form", "view", "focus", "contact", "fuel") and re.search(r"\b(?:to|would|will|shall|may|might|can|could|does not|do not|did not)\s+$", pre):
                                        continue
                                    w = repl_word[:1].upper() + repl_word[1:] if mm.group(0)[:1].isupper() else repl_word
                                    out.append(s[pos:mm.start()] + w)
                                    pos = mm.end()
                                out.append(s[pos:])
                                return "".join(out)
                            text = _sub_bare(rx_pl, stem + "s", text)
                            text = _sub_bare(rx_sg, stem, text)
                    continue
                bare = next((m for m in TICK_RE.finditer(text) if m.group(2) is None and _keys(m.group(1)) & _keys(stem)), None)
                if bare is not None:                 # `term` with no rendering: it gets its rendering at this first use
                    text = text[:bare.end()] + f" ({gloss})" + text[bare.end():]
                    seen.add(key)
                    continue
                # the bare term or the bare gloss (its plural too), as a whole word outside any existing `term` (gloss) span
                spans = _protected(text)
                plurals = "|".join(map(re.escape, [gloss, gloss + "s", gloss + "es"] + ([gloss[:-1] + "ves"] if gloss.endswith("f") else [])))
                shared = sum(1 for other in stems if glossary.get(other) == gloss) > 1          # vidyā and jñāna are both "knowledge": the English word does not say which
                for pat, shown in ((re.escape(stem), None), (plurals, stem)):
                    if shown is not None and shared:
                        continue
                    rx = re.compile(r"(?<![`\w-])(?:" + pat + r")(?![`\w-])(?!\s*\()", re.I)
                    m = next((mm for mm in rx.finditer(text) if not _inside(mm.start(), spans)), None)
                    if m:
                        wrapped = f"`{shown or m.group(0)}` ({gloss if shown is None else m.group(0)})"
                        text = text[:m.start()] + wrapped + text[m.end():]
                        seen.add(key)
                        break

            for idx, m_text in enumerate(mantras):
                text = text.replace(f"__MANTRA_{idx}__", m_text)

            u.current = u.translation = text

    @staticmethod
    def _capitalises_names(units: list[Unit]) -> bool:
        """Whether the text capitalises names, which ``_unname`` relies on. A text romanised wholly in lower case (the DSBC's) cannot tell a
        name from an ordinary word by its first letter; a text that can has capitals inside its sentences (the first word of a unit does not count)."""
        return any(w[:1].isupper() for u in units for w in re.findall(r"[^\W\d_]+", u.masked or u.source)[1:])

    @staticmethod
    def _unname(t: Token, chosen: Parse | None) -> Parse | None:
        """The dictionaries list a name after a word's ordinary readings (ekā "N. of Durgā" beside eka "one"): a model drawn to it for
        a word the text does not capitalise, and the lexicon does not read first as a name, gets the ordinary reading of the same case,
        number and gender. Not a word that is only a name, nor one that addresses someone by name (ānanda, subhūte)."""
        if (chosen is None or chosen.headword is None or chosen.headword.kind != "name" or t.only_names
                or t.surface[:1].isupper() or Translator._name_in_address(t)):
            return chosen
        plain = [p for p in t.candidates if p.headword is not None and p.headword.kind != "name"]
        same = [p for p in plain if p.case == chosen.case and p.number == chosen.number and (not chosen.gender or not p.gender or p.gender == chosen.gender)]
        return (same or plain or [chosen])[0]

    @staticmethod
    def _english_of(t: Token, h: Headword | None) -> str:
        """The gloss of a word that describes the one addressed: its English alone. The model's `word` (English), else the
        dictionary's; the bare source word is no English."""
        english = re.sub(r"`[^`]*`\s*\(([^()]*)\)", r"\1", t.gloss).replace("`", "").strip()
        if not english or _keys(english) & _keys(t.surface):
            english = (_clean_dict_gloss(h.meaning or h.meaning_2 or "") if h else "") or english
        return english

    def _clean_forms(self, unit: Unit, text: str) -> str:
        """The form rules of the house on the English of a unit: backticks only on a describing word of address and a glossary term
        of the unit, a glossary term wrapped where it stands bare, a source word folded into its gloss, no layout marks or
        brackets, a capital and a full stop where a paragraph or verse begins and ends."""
        text = wrap_bare_terms(text, unit.terms)
        if unit.block.kind != "heading" and not unit.title:      # a title stays as the text gives it, whatever the glosses of its words
            text = fold_source_words(text, unit.tokens, unit.allowed)
        text = clean_ticks(text, unit.allowed)
        return finish_line(text, unit.opens, unit.closes, unit.block.kind == "para" and not unit.title, keep_brackets="[" in unit.source)

    def _apply_tokens(self, unit: Unit, choice: dict[int, int], gloss: dict[int, str]) -> None:
        """Stage 2's answer for a unit: for every word the parse it was given (the lexicon's first reading where the model chose
        none) and its gloss, with the house conventions of the gloss line (a name or honorific bare, a describing vocative's gloss
        its English alone, the glossary's renderings). Nothing here reads a translation."""
        glossary = self.s.glossary_map
        alternatives = self.s.glossary_alternatives
        for n, t in enumerate(unit.tokens, 1):
            if t.punct:
                t.gloss = t.surface
                continue
            c = choice.get(n)
            given = c is not None and bool(t.candidates) and 1 <= c <= len(t.candidates)
            if given:
                t.chosen = t.candidates[c - 1]
                if c != 1:
                    unit.departures += 1
                    policy = self.s.parse_policy_for()
                    if policy == "lexicon" or (policy == "words" and same_word(t.chosen, t.candidates[0])):
                        t.chosen = t.candidates[0]       # the lexicon's reading: its form (and under "lexicon" its word) is not the model's to choose
                        unit.kept_first += 1
            elif t.candidates:
                t.chosen = t.candidates[0]
            t.gloss = gloss.get(n, "")
            said = t.gloss                               # as the model wrote it, before the house conventions
            if not given:                                # the model's own parse stands: a gloss's preposition decides only where it gave none
                t.chosen = reconcile_case(t.chosen, t.candidates, t.gloss)
            if self._names_capitalised:                  # a name is told from an ordinary word by its capital only where the text writes one
                t.chosen = self._unname(t, t.chosen)
            terms = token_terms(t, glossary) if t.gloss else set()
            ruled = {s: glossary[s] for s in terms if glossary.get(s)}        # the ruled terms this word stands for (its own, a compound's members)
            ruled_here = list(ruled.values())
            for stem, alts in alternatives.items():
                render = ruled.get(stem)
                if not render:
                    continue
                beside = [g for s, g in ruled.items() if s != stem]            # another member's ruled rendering is that member's (hetu beside pratyaya: "causes and primary causes")
                if renderings(t.gloss, render, beside):
                    continue                             # the gloss has the term as ruled: what else it says is its other members' English (sahabhāva "being existent together")
                taken = {g.lower() for g in beside}
                for alt in sorted(alts, key=len, reverse=True):
                    if alt.lower() not in taken:
                        t.gloss = give_way(t.gloss, alt, render, beside)
            for stem in terms:                           # the term itself left in the gloss as the source word (mantra, Prajñāpāramitā): its rendering
                render = glossary.get(stem)
                word = modern(stem)
                if render and word.lower() != render.lower() and stem not in HONORIFICS and t.gloss:
                    t.gloss = re.sub(r"(?<![`\w])" + re.escape(word) + r"(?![`\w])", render, t.gloss, flags=re.I)
                if render and stem not in HONORIFICS and t.gloss:
                    t.gloss = mend_spelling(t.gloss, render)             # the rendering misspelt inside a longer gloss (appreceptions)
            own = senses().get(t.chosen.lemma) if t.chosen is not None and t.chosen.kind == "ind" else None
            if own and re.fullmatch(r"(?i)\s*(?:is|are|was|were|am|be|been|being)\s*", t.gloss):
                t.gloss = own.split(";")[0].strip()      # an indeclinable is glossed by its own meaning, never by a verb: the particle's table sense (eva "indeed")
            h = t.chosen.headword if t.chosen else None
            is_voc = (h is None or (h.pos not in ("ind", "card", "pron") and h.kind != "name")) and (
                (t.chosen and t.chosen.case == "voc") or (not t.chosen and h and bool(h.parses) and all("voc" in p for p in h.parses))
            )
            name_like = bool(h and h.kind != "name" and (h.kind == "honorific" or h.stem.lower() in HONORIFICS or h.stem.lower() in HONORIFIC_MEANINGS))
            name_meaning = bool(h and re.match(r"(?i)\s*(?:n\. of\b|of an? |of the )", h.meaning or h.meaning_2 or ""))   # the dictionary says it names someone
            describing = bool(is_voc and h is not None and h.kind != "name" and not name_like and unit.block.kind != "heading"
                              and not t.surface[:1].isupper() and not name_meaning and "visarga lost" not in (h.grammar or ""))        # a vocative that says what the one addressed is like
            t.describing = describing
            is_hon = name_like or (bool(is_voc) and not describing)
            ruled = h is not None and not is_voc and LANGUAGE.get("code") != "sa" and bool(glossary.get(h.stem))
            if ruled:                                    # samaṇa "wanderer": the ruling, as the checker has it
                t.gloss = _conventional(t.gloss, glossary[h.stem])
            elif describing:                             # its gloss is its English alone; the word itself stands in the sentence as `word` (English)
                t.gloss = self._english_of(t, h)
            elif is_hon:
                form = honorific_form(h.stem if h else t.surface, t.surface, h.parses if h else [], getattr(h, "family_set", ""))
                if (h is not None and t.chosen is not None and t.chosen.number == "pl" and t.chosen.case != "voc"
                        and modern(form).lower() == modern(t.surface).lower()):       # buddhā: the Buddhas, not the case form of the text
                    form = honorific_form(h.stem, h.stem, [], getattr(h, "family_set", "")) + "s"
                t.gloss = _conventional(t.gloss, modern(form))
            elif h is not None:
                gstem = _glossary_stem(h, glossary)
                if glossary.get(gstem):
                    t.gloss = _conventional(t.gloss, glossary[gstem])
                elif h.kind == "name":
                    t.gloss = _conventional(t.gloss, modern(h.stem).capitalize())
                if not t.gloss:
                    t.gloss = "(end quote)" if t.chosen and t.chosen.lemma == "iti" else (_clean_dict_gloss(h.meaning or h.meaning_2 or "?") or "?")
            elif not t.gloss:
                t.gloss = "?"
            t.gloss = australian(clean_ticks(t.gloss, unit.allowed).strip())     # a word gloss is English: the source word is not in backticks in it, and Australian spelling
            if is_voc:
                t.gloss = re.sub(r"^(?:O|Oh),?\s+", "", t.gloss).strip()   # and the "O" of address is not part of a word's gloss
            t.gloss = undouble(t.gloss, said, [g for g in ruled_here if g])
            if dictionary_leak(t.gloss, t.surface):      # a dictionary entry in the model's gloss or in the lexicon's fallback: cut at its mark
                unit.leaks.append(f"{t.surface}: {t.gloss}")
                t.gloss = trim_leak(t.gloss)
            elif dictionary_leak(t.gloss, t.surface, gloss=True):
                unit.leaks.append(f"{t.surface}: {t.gloss}")


    # -- translation & revision --------------------------------------------------------

    @staticmethod
    def _shown(u: Unit) -> str:
        """The unit's source as a model is shown it: the daṇḍa that closes a verse line is layout, not text."""
        return LAYOUT_MARKS_RE.sub("", (u.masked or u.source).strip())


    def _term_uses(self, chunk: list[Unit]) -> dict[str, str]:
        """The glossary's rulings for the terms of this chunk, stem -> rendering (a term used only as an adverb left out)."""
        glossary = self.s.glossary_map
        uses: dict[str, list[Token]] = {}                # each stem the chunk's words stand for, with those words
        for u in chunk:
            for t in u.tokens:
                if not t.punct:
                    for stem in token_terms(t, glossary):
                        uses.setdefault(stem, []).append(t)
        return {stem: gloss for stem, gloss in glossary.items() if gloss and stem in uses and not self._adverb_only(stem, uses[stem], glossary)}

    def _term_rules(self, chunk: list[Unit], skip: set[str] | frozenset = frozenset()) -> str:
        """The glossary's rulings for the terms of this chunk: "stem -> gloss (never 'alternative')". A stem in ``skip`` (a name or title the text
        keeps bare) is left out: one word with two instructions is obeyed by neither."""
        alternatives = self.s.glossary_alternatives
        out = []
        for stem, gloss in self._term_uses(chunk).items():
            if stem not in skip:
                never = ", ".join(f"'{x}'" for x in alternatives.get(stem, [])[:3])
                out.append(f"{modern(stem)} -> {gloss}" + (f" (never {never})" if never else ""))
        return "; ".join(out)

    @staticmethod
    def _adverb_only(stem: str, tokens: list[Token], keys=None) -> bool:
        """Every occurrence of the term in the chunk is the instrumental singular of an a-stem (sukhena, bhāvena): an adverb
        of manner as often as a noun, and the glossary's noun would be forced on it."""
        return adverb_only(stem, tokens, keys)

    def _prepare_forms(self, units: list[Unit]) -> None:
        """What each unit may carry in backticks and which glossary terms it holds: the describing words of address of the whole text,
        and the glossary's terms of the unit (an adverbial use and an honorific left out). A word counts by the reading in force: the one Stage 2
        chose once it has chosen, the lexicon's first before (``stage2`` prepares the forms before it asks and again when the choices are made:
        gantur chosen as gantṛ where the lexicon's first is gantu makes gantṛ a term of the unit)."""
        glossary = self.s.glossary_map
        active = [u for u in units if not u.kept_source and u.source.strip()]
        for u in active:
            if not u.tokens:
                u.tokens = analyse_tokens(self.dpd, u.masked or u.source)
        for chunk in ([active] if active else []):       # the whole text is one chunk
            kept = self._kept_words(chunk)
            address = self._address_words(chunk, kept)
            keys = set().union(*(_keys(w) for w in address)) if address else set()
            for u in chunk:
                stems = {s for s in terms_of(u.tokens, glossary) if glossary.get(s) and s not in HONORIFICS and not adverb_only(s, u.tokens, glossary)}
                u.terms = {s: glossary[s] for s in stems}
                words = [(tok, tok.parse.headword) for tok in u.tokens]      # each word with its headword by the reading in force (none for punctuation or an unread word)
                heads = [_glossary_stem(head, glossary) for _, head in words if head is not None]
                u.core = set(heads) & stems
                u.rests = {privative_rest(h) for h in heads} & stems
                u.members = set()
                for tok, head in words:
                    if head is not None and head.kind not in ("name", "honorific") and head.stem.lower() not in HONORIFICS and head.pos not in VERB_POS:
                        u.members |= (token_terms(tok, glossary) - {_glossary_stem(head, glossary)}) & stems
                u.members -= u.core | u.rests
                forms: set[str] = set()
                left: set[str] = set()                           # a term the glossary leaves to the context (dharma:): where the translation keeps the word, it stands
                for tok, head in words:
                    own = _glossary_stem(head, glossary) if head is not None else None
                    for s in token_terms(tok, glossary) & stems:
                        forms |= _keys(s)                        # the term itself, wherever it stands as a member of a compound
                        if s == own:
                            forms |= _keys(tok.surface)          # and the word that is the term, in its form
                    if own is not None and own in glossary and not glossary[own]:
                        left |= _keys(own) | _keys(tok.surface)
                u.allowed = keys | forms | left
                u.address = keys - forms                   # a word that is a glossary term of the unit (a term's vocative) is governed by the term rules

    @staticmethod
    def _glosses(u: Unit) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
        """A segment's particles, and its oblique pronouns, each as it stands in the line with its English: words a draft
        drops unless the English stands beside them (api, iva, eva; tasya, tvayi), or takes for the subject (an accusative).
        Only a word that is one of these itself, not a member of a fused word whose reading may be wrong (māyeva); and a
        particle only where the form has an indeclinable reading (nāma "by name", not the noun nāmaṃ)."""
        table = particles()
        small: dict[str, str] = {}
        pronouns: dict[str, str] = {}
        words = [] if u.block.kind == "heading" else [t for t in u.tokens if not t.punct]
        for i, t in enumerate(words):
            first = t.first
            if first is None or first.headword is None:
                continue
            stem, word = first.headword.stem.replace("ṁ", "ṃ"), modern(t.surface)
            if stem == "yāvat" and LANGUAGE.get("code") == "sa" and Translator._closes_a_list(words, i):
                small.setdefault(word, "and so forth up to")             # the word that closes an abbreviated list, in place: a rule at a distance was read in one run of three
            elif stem in table:
                if any(p.kind == "ind" for p in t.candidates):
                    small.setdefault(word, table[stem])
            elif first.kind == "pron" and word not in ENCLITICS and (english := pronoun_english(stem, first.case, first.number, first.gender)):
                pronouns.setdefault(word, english)
        return list(small.items()), list(pronouns.items())

    @staticmethod
    def _closes_a_list(words: list[Token], i: int) -> bool:
        """``yāvat`` between two items of one kind, a nominal before it and a negation then a nominal of the same case after it (cakṣurdhātuḥ yāvat na manodhātuḥ: eye
        component, and so forth up to no mind component): the formula that closes an abbreviated list. Before a verb it is 'as long as' (yāvat na utpadyate)."""
        if i == 0 or i + 2 >= len(words):
            return False
        before, neg, after = words[i - 1].first, words[i + 1].first, words[i + 2].first
        return (before is not None and after is not None and neg is not None and neg.headword is not None and neg.headword.stem == "na"
                and before.kind == "noun" and after.kind == "noun" and before.case == after.case)

    @staticmethod
    def _marked_words(u: Unit, kept: dict[str, str], listed: set[str]) -> tuple[set[str], set[str]]:
        """The words of a segment to mark in the text: the possible describing words of address, and apart from them every
        name, title or kinship word of the kept list in whatever case (copied bare). A model finds a word of address inside
        its clause seldom, and the inflected form of a name beside a list far away not at all (a name translated, a bare
        word given English). A word is marked by its own stem, not as a member of a compound."""
        describing: set[str] = set()
        bare: set[str] = set()
        for t in ([] if u.block.kind == "heading" else u.tokens):
            first = t.first
            if first is None:
                continue
            word = modern(t.surface)
            stem = first.headword.stem if first.headword is not None else ""
            if stem in kept and (stem in HONORIFICS or t.only_names or first.case == "voc"):
                bare.add(word)                           # a name that is also a common word (citta) only where it addresses
            elif word in listed:
                describing.add(word)
        return describing, bare

    @staticmethod
    def _fusions(u: Unit, kept: dict[str, str] | None = None) -> list[tuple[str, list[str]]]:
        """The words of a segment that sandhi fuses with a function word (a particle, na, a pronoun), with their parts, for
        split_fused: a model reading the fused form loses the small word (nāgacchasi, prāpyeva). Only a split of two or three
        known words at a vowel sandhi is given, and not a reading the lexicon only generates (kvip), because a wrong split
        shown in the text would be obeyed (tvat + nātha is a compound; sukhena + ayānti, mai + eva are wrong)."""
        functions = {"na"} | set(particles()) | PRONOUNS
        shown: list[tuple[str, list[str]]] = []
        for src, parts in itertools.groupby([] if u.block.kind == "heading" else u.tokens, key=lambda t: t.src):
            g = list(parts)
            heads = [t.first.headword if t.first is not None else None for t in g]
            marked = bool(src) and any(c in SANDHI_MARKS for c in src)   # nâpi, tayaîvâvasthayâvasthā: the edition itself marks where its words meet
            if not src or not 2 <= len(g) <= (5 if marked else 3) or any(h is None or ("(kvip)" in (h.grammar or "") and not marked) for h in heads):
                continue
            surfaces = [modern(t.surface) for t in g]
            if not marked and not all(re.search(r"[aāiīuūṛeo]$", x) for x in surfaces[:-1]) and not Translator._consonant_junction(surfaces, heads):
                continue
            pair = (modern(src), surfaces)
            sanskrit = LANGUAGE.get("code") == "sa"
            hidden_a = sanskrit and ("'" in src or "’" in src)         # mantro'nuttara: the avagraha stands for an elided a-, and says where the words part
            names = sanskrit and bool(kept) and all(h.stem in kept for h in heads)   # āryāvalokiteśvarabodhisattvo: a title and two names, each to be kept bare
            if (marked or any(h.stem in functions for h in heads) or hidden_a or names or Translator._m_pair(surfaces)
                    or (sanskrit and surfaces[0] in ("tasmāt", "yasmāt", "kasmāt"))) and pair not in shown:
                shown.append(pair)
        return shown

    @staticmethod
    def _consonant_junction(surfaces: list[str], heads: list) -> bool:
        """A cut at a final consonant (yāvat + na, rūpāt + na, tān + ca, yat + rūpaṃ, tasmāt + śāriputra) or at a final -m written on to a vowel is the same junction as a
        vowel's, shown only where a wrong cut is unlikely: before na or a particle of the table, after a relative, a demonstrative, yāvat, tāvat or the ablative of a
        pronoun, or between two words of six letters or more at an -m (Sanskrit: the Pāli junctions are written otherwise)."""
        return LANGUAGE.get("code") == "sa" and (heads[-1].stem in ({"na"} | set(particles())) or heads[0].stem in ("yad", "tad", "yāvat", "tāvat")
                                                 or surfaces[0] in ("tasmāt", "yasmāt", "kasmāt") or Translator._m_pair(surfaces))

    @staticmethod
    def _m_pair(surfaces: list[str]) -> bool:
        """Two words of six letters or more, the first ending in -m (or ṃ) written on to the second's initial vowel (satyam amithyatvāt, prajñāpāramitām āśritya): the
        junction changes nothing. Not a first word ending in -sam (pratyayasam + utpanna is a compound, sam a prefix). In the author's Diamond and MMK 55 of the 60
        pairs of five letters or more are right, and the wrong ones are of five letters (param, nāsām, abhūm) or end in -sam."""
        return (LANGUAGE.get("code") == "sa" and len(surfaces) == 2 and surfaces[0].endswith(("m", "ṃ")) and len(surfaces[0]) >= 6 and len(surfaces[1]) >= 6
                and surfaces[1][:1] in "aāiīuūṛeo" and not surfaces[0].endswith("sam"))

    def _compound_displays(self, u: Unit, kept: dict[str, str]) -> dict[str, str]:
        """Sanskrit: the compounds of a unit shown as their members joined by ·, so that a model reading a word of thirty letters by eye does not merge
        or lose a member; a member the glossary rules on is followed by its English in braces and a name or title is marked « ». Only a compound whose
        every reading has the same members, that the members spell out (``align_members``), that is no term or name as a whole and is no adverb in
        -ena, and that has three members or more or a ruled or kept member."""
        if LANGUAGE.get("code") != "sa" or u.block.kind == "heading":
            return {}
        glossary = self.s.glossary_map
        out: dict[str, str] = {}
        for t in u.tokens:
            first = t.first
            if t.punct or first is None or first.kind != "noun" or len(first.members) < 2:
                continue
            members = [m.replace("ṁ", "ṃ") for m in first.members]
            word = modern(t.surface)
            if ("na" in members or any(tuple(p.members) != tuple(first.members) for p in t.candidates)
                    or (first.headword is not None and (first.headword.stem in glossary or first.headword.stem in kept))
                    or (first.case == "instr" and first.number == "sg" and word.endswith(("ena", "eṇa")))):
                continue
            pieces = align_members(word, members)
            if pieces is None:
                continue
            at = {i: (j, stem) for i, j, stem in term_spans(members, glossary)}
            parts: list[str] = []
            marked = False
            k = 0
            while k < len(members):
                j, stem = at.get(k, (k + 1, None))
                piece = "".join(pieces[k:j])
                if members[k] in kept and j == k + 1:
                    parts.append(f"«{piece}»")
                    marked = True
                elif stem is not None and stem not in kept:
                    parts.append(f"{piece}{{{glossary[stem]}}}")
                    marked = True
                else:
                    parts.append(piece)
                k = j
            if marked or len(members) >= 3:
                from .sanskrit import NUMERALS
                listed = (first.number == "pl" and len(members) >= 4 and members[-1] not in ("upama", "upamā", "sama", "nibha", "saṃnibha", "ābha", "sadṛśa", "tulya")
                          and not any(m in NUMERALS or len(m) < 3 for m in members))   # a plural compound of four members or more is a dvandva, a list (the Heart's lists are all plural; its title is a singular chain); not a simile, a numeral chain or a cut through a prefix
                out[word] = ("+" if listed else "·").join(parts)
        return out

    @staticmethod
    def _kept_words(chunk: list[Unit]) -> dict[str, str]:
        """The names, titles and honorifics of this chunk, stem -> as it is to be written: what the draft must leave
        as it is. A word the dictionary knows as a name but also reads as an ordinary word is left out (it may be a
        description here) unless it stands in the vocative (`_name_in_address`: ānanda is "joy" and Ānanda, and one
        addressed so is addressed by name), and so is a stem that is only a homonym behind the first reading. A heading
        names the text and takes its English in parentheses, so it contributes nothing."""
        out: dict[str, str] = {}
        for u in chunk:
            if u.block.kind == "heading":
                continue
            for t in u.tokens:
                first = t.first
                h = first.headword if first else None
                if h is None:
                    continue
                proper = h.kind == "name" or t.surface[:1].isupper()      # Rāhulabhadra: one name, not rāhula + bhadra
                stems = {h.stem} if proper else {h.stem} | {m.replace("ṁ", "ṃ") for m in first.members}
                for stem in sorted(stems):
                    if stem in HONORIFICS:
                        voc = [f"{first.case} {first.number}"] if first.case == "voc" else []      # a vocative stays as it stands (amba)
                        out.setdefault(stem, modern(honorific_form(stem, modern(t.surface) if voc else stem, voc, h.family_set)))
                    elif t.only_names or (stem == h.stem and Translator._name_in_address(t)):
                        out.setdefault(stem, modern(stem.capitalize()))
        return out

    @staticmethod
    def _name_in_address(t: Token) -> bool:
        """A word of the text whose first reading is a vocative singular and whose stem the dictionary also knows as a
        name (ānanda: "joy", and Ānanda; subhūte: subhūta, and Subhūti). Not a part cut from a compound or a junction,
        whose stem form only looks like a vocative; and not a form whose first reading is another case (the hymn's
        'moghadarśane, a locative by its first reading and a nāga's name in the dictionary, stays a describing word)."""
        first = t.first
        if first is None or first.headword is None or t.src or t.analysis is None:
            return False
        return (first.case == "voc" and first.number == "sg"
                and any(h.kind == "name" and h.stem == first.headword.stem for h in t.analysis.headwords))

    @staticmethod
    def _address_words(chunk: list[Unit], kept: dict[str, str]) -> list[str]:
        """The words that can be describing words of address, which a model seldom finds for itself: the lexicon's own
        first reading is a vocative singular, or the form allows a vocative singular and no nominative and no reading as a
        verb, a pronoun or an indeclinable. Left out: names and titles (they stay bare), a word the dictionary also knows
        as a particle or an absolutive, headings, and a locative that agrees with the noun beside it."""
        def locative(t: Token, first: bool = False) -> bool:
            return any(p.case == "loc" and p.number == "sg" for p in (t.candidates[:1] if first else t.candidates))

        out: dict[str, None] = {}
        for u in chunk:
            if u.block.kind == "heading":                # a title names; it addresses no one
                continue
            words = [t for t in u.tokens if not t.punct]
            for n, t in enumerate(words):
                c = t.candidates
                if not (len(t.surface) >= 4 and c and c[0].kind == "noun"):
                    continue
                if t.only_names or (c[0].headword is not None and c[0].headword.stem in kept):
                    continue
                if locative(t) and any(locative(x, first=True) for x in words[max(0, n - 1):n] + words[n + 1:n + 2]):
                    continue                             # āśaye śuddhe: a locative with the noun it agrees with
                if t.analysis is not None and any(h.pos in ("ind", "ger", "abs", "inf") for h in t.analysis.headwords):
                    continue                             # also a particle or an absolutive (Pāli nāma, vata, paṭicca): no address
                first = c[0].case == "voc" and c[0].number == "sg"          # the lexicon's own first reading (kalyāṇi)
                by_form = (not any(p.kind in ("verb", "ind", "affix", "pron") for p in c)
                           and any(p.case == "voc" and p.number == "sg" for p in c)
                           and not any(p.case == "nom" and p.number in ("sg", "pl") for p in c))
                if first or by_form:
                    out[modern(t.surface)] = None
        return list(out)


    # -- Stage 2: lines 2 and 3, from the original text and the lexicon alone ---------------

    STAGE2_VERSION = "s2-6"                      # part of the cache key: change it when Stage 2's wording changes (s2-4: the form field, the heading as the listed words, rules 2, 3, 5; s2-5: rule 2's compound sentence with two examples, a table particle's sense alone, the strict parse policy; s2-6: the compound glosses asked again)
    CONTEXT_FALLBACK = 262144                    # the window assumed of a model that does not report one
    S2_REASKS = 2                                # a unit still missing words is asked again this often, then falls back

    def _context_of(self, model) -> int:
        return getattr(model, "num_ctx", 0) or self.s.context_tokens or self.CONTEXT_FALLBACK

    def _observe(self, prompt: str, reply) -> None:
        """Correct the token estimate with what the server counted for this prompt."""
        self._estimate.observe(len(prompt), reply.prompt_tokens)

    def _s2_key(self, u: Unit) -> str:
        cands = "|".join(f"{t.key}:" + ",".join(p.symbols() for p in t.candidates) for t in u.tokens if not t.punct)
        raw = "\x00".join(["stage2", self.STAGE2_VERSION, modern(u.source).strip(), Path(self.s.model_for(2)).name,
                           str(self.s.think_for(2)), self.s.parse_policy_for(), "|".join(self.s.glossary_terms), cands])
        return hashlib.sha256(raw.encode()).hexdigest()

    def _remember2(self, u: Unit) -> None:
        """Cache a unit whose Stage 2 answer the model gave in full: never a fallback, never a cache hit."""
        if u.unanswered or u.s2_cached:
            return
        choice = {str(i): (t.candidates.index(t.chosen) + 1 if t.chosen in t.candidates else 1)
                  for i, t in enumerate(u.tokens, 1) if not t.punct and t.candidates}
        gloss = {str(i): t.gloss for i, t in enumerate(u.tokens, 1) if not t.punct}
        entry = {"stage": 2, "choice": choice, "gloss": gloss, "source": u.source}
        key = self._s2_key(u)
        if self.cache.get(key) != entry:
            self.cache[key] = entry
            self._dirty = True

    def _recall2(self, u: Unit) -> bool:
        c = self.cache.get(self._s2_key(u))
        if not c or c.get("stage") != 2 or not c.get("gloss"):
            return False
        self._apply_tokens(u, {int(k): v for k, v in c.get("choice", {}).items()}, {int(k): v for k, v in c["gloss"].items()})
        return True

    @staticmethod
    def _unanswered_words(u: Unit, answer) -> set[int]:
        """The numbers of the words of a unit that have no gloss in ``answer`` (a (choice, gloss) pair, or None)."""
        gloss = answer[1] if answer else {}
        return {n for n, t in enumerate(u.tokens, 1) if not t.punct and n not in gloss}

    @classmethod
    def _missing_words(cls, u: Unit, answer) -> list[tuple[int, str]]:
        """The words of a unit still without an answer, as (the number the prompt gives the word, the word): what an asking-again pass names."""
        gone = cls._unanswered_words(u, answer)
        return [(w, u.tokens[n - 1].surface) for w, n in enumerate(word_indices(u.tokens), 1) if n in gone]

    def stage2(self, units: list[Unit], whole_source: str = "", answers_from: str | None = None) -> dict:
        """Stage 2, lines 2 and 3 of every unit: for each word a parse chosen from the lexicon's candidates and a gloss. The model
        is given the original text and the lexicon's data and nothing else: no translation is shown to it or asked of it. The passes
        are planned by the context window alone (one pass when the whole text fits), a pass that fails halves, a unit still
        missing words is asked again, and a word still unanswered keeps the lexicon's first reading and dictionary meaning
        (``unit.unanswered``). ``answers_from`` is the text of a recorded Stage 2 answer (``stage2.json``, the shape of the model's own
        reply): its answers are used instead of asking. Returns the facts of the stage for ``run.json``."""
        t0 = time.time()
        active = [u for u in units if u.source.strip()]
        for u in active:
            if not u.tokens:
                u.tokens = analyse_tokens(self.dpd, u.masked or u.source)
        for u in active:
            if self._title_of_names(u):                  # a title of names stays as the source writes it
                u.kept_source = True
        self._names_capitalised = self._capitalises_names(active)
        self._prepare_forms(units)                       # what each unit may carry in backticks, from the lexicon alone
        todo: list[Unit] = []
        for u in active:
            if u.kept_source or not any(not t.punct for t in u.tokens):
                self._apply_tokens(u, {}, {})            # nothing to ask: the lexicon's reading and the conventions' glosses
            elif answers_from is None and self._recall2(u):
                u.s2_cached = True
            else:
                todo.append(u)
        stats: dict = {"units": len(active), "asked": len(todo), "cached": sum(u.s2_cached for u in active), "passes": 0,
                       "halvings": 0, "reasks": 0, "unanswered": 0, "plan": [], "whole_source": "none",
                       "parse_policy": self.s.parse_policy_for(), "model_departures": 0, "kept_first": 0}
        if todo and answers_from is not None:
            found = parse_analysis(answers_from, [(u.number, u.tokens) for u in todo], by_word=False)       # a recorded answer carries token numbers
            for u in todo:
                self._stage2_apply(u, *found.get(u.number, ({}, {})), stats)
        elif todo:
            self._stage2_ask(todo, whole_source, stats)
        self._prepare_forms(units)                       # again, from the readings chosen: the terms of a unit are those of its words as they are now read
        stats["seconds"] = round(time.time() - t0, 2)
        self.runlog.keep_json("stage2.json", self.stage2_record(active))
        self.runlog.stage("stage2", **stats)
        self.save_cache()
        return stats

    def _stage2_apply(self, u: Unit, choice: dict[int, int], gloss: dict[int, str], stats: dict) -> None:
        u.unanswered = self._unanswered_words(u, (choice, gloss))
        u.answered = not u.unanswered
        stats["unanswered"] += len(u.unanswered)
        u.departures = u.kept_first = 0
        self._apply_tokens(u, choice, gloss)
        stats["model_departures"] = stats.get("model_departures", 0) + u.departures
        stats["kept_first"] = stats.get("kept_first", 0) + u.kept_first
        self._remember2(u)

    @staticmethod
    def stage2_record(units: list[Unit]) -> dict:
        """Stage 2's result in the shape of the model's own answer, so that it can be read back (``--stage2-from``) and so that a
        reference made by hand has the same form: for each unit its words, the parse chosen (a number into the candidates) and the gloss."""
        out = []
        for u in units:
            words = [{"n": n, "word": modern(t.surface), "parse": (t.candidates.index(t.chosen) + 1 if t.chosen in t.candidates else 1),
                      "gloss": t.gloss} for n, t in enumerate(u.tokens, 1) if not t.punct]
            out.append({"n": u.number, "source": u.source, "words": words, "unanswered": sorted(u.unanswered)})
        return {"units": out}

    def _s2_planner(self, todo: list[Unit], whole_source: str, ctx: int):
        """What Stage 2's passes are planned from: the whole text when it fits in half the window, the cost of a pass, the reply a pass
        expects, and the messages of a pass."""
        glossary = self.s.glossary_map
        think, headroom = self.s.think_for(2), self.s.thinking_headroom
        whole = whole_source if whole_source.strip() and self._estimate(whole_source) <= ctx // 2 else ""
        unit_tokens = {id(u): self._estimate("\n".join(analysis_unit_lines(u.number, self._shown(u), u.tokens))) for u in todo}
        fixed = self._estimate(analysis_prompt([], glossary, whole)) + 300          # the header, the rules, the whole text

        def reply_tokens(chunk: list[Unit]) -> int:
            return 60 + sum(40 + 45 * sum(1 for t in u.tokens if not t.punct) for u in chunk)

        def cost(chunk: list[Unit]) -> int:
            return pass_cost(fixed + sum(unit_tokens[id(u)] for u in chunk), reply_tokens(chunk), think, headroom)

        def messages_for(chunk: list[Unit], missing: dict[str, list[tuple[int, str]]] | None = None) -> list[dict]:
            prompt = analysis_prompt([(u.number, self._shown(u), u.tokens) for u in chunk], glossary, whole, missing)
            return [{"role": "system", "content": analysis_system_prompt()}, {"role": "user", "content": prompt}]

        return whole, cost, reply_tokens, messages_for

    def _stage2_ask(self, todo: list[Unit], whole_source: str, stats: dict) -> None:
        model = self.models.get("stage2")
        ctx = self._context_of(model)
        think = self.s.think_for(2)
        headroom = self.s.thinking_headroom
        whole, cost, reply_tokens, messages_for = self._s2_planner(todo, whole_source, ctx)
        stats["whole_source"] = "included" if whole else ("omitted: too long for the window" if whole_source.strip() else "none")

        def attempt(chunk: list[Unit]):
            missing = {u.number: self._missing_words(u, answers.get(u.number)) for u in chunk} if round_no else None     # a pass that asks again
            messages = messages_for(chunk, missing)
            prompt = messages[-1]["content"]
            budget = output_budget(reply_tokens(chunk), ctx, self._estimate(prompt), think, headroom, self.s.max_output_tokens)
            self.progress(f"stage 2: {len(chunk)} unit(s) [{chunk[0].number}…{chunk[-1].number}]")
            stats["passes"] += 1
            reply = self._generate("stage2", model, messages, budget, think, ANALYSIS_SCHEMA, units=[u.number for u in chunk])
            return parse_analysis(reply.text, [(u.number, u.tokens) for u in chunk], use_form=bool(think)) or None     # nothing usable: halve

        def halved(n: int, first: int, second: int) -> None:
            stats["halvings"] += 1
            self.progress(f"stage 2: a pass of {n} units failed; trying {first} and {second}")

        answers: dict[str, tuple[dict[int, int], dict[int, str]]] = {}
        pending = list(todo)
        for round_no in range(1 + self.S2_REASKS):       # the first ask, then the units still missing words
            if not pending:
                break
            if round_no:
                stats["reasks"] += len(pending)
            for chunk in plan(pending, cost, ctx):
                stats["plan"].append([u.number for u in chunk])
                try:
                    results = run_pass(chunk, attempt, on_halve=halved)
                except CannotHalve:
                    results = []                         # one unit the model would not answer: its words fall back
                for found in results:
                    for number, (choice, gloss) in found.items():
                        kept_choice, kept_gloss = answers.setdefault(number, ({}, {}))
                        for k, v in choice.items():
                            kept_choice.setdefault(k, v)
                        for k, v in gloss.items():
                            kept_gloss.setdefault(k, v)
            pending = [u for u in pending if self._unanswered_words(u, answers.get(u.number))]
        for u in todo:
            self._stage2_apply(u, *answers.get(u.number, ({}, {})), stats)
        if self.s.compound_check and LANGUAGE.get("code") == "sa":
            self._mend_compounds(todo, answers, stats)

    COMPOUND_RELATION_RE = re.compile(r"\b(?:of|by|in|on|at|to|for|from|with|without|and|or|than|as|is|are|being)\b", re.I)
    ACTION_NOUN_RE = re.compile(r"(?:tion|sion|ment|ance|ence|ing|ness|ity|ure|age|er|or)$", re.I)          # destruction, payment, cessation, pacifier: a noun of action or state

    def _compound_asks(self, units: list[Unit]) -> list[tuple[Unit, int, Token]]:
        """The compound words (Sanskrit) of these units whose gloss is two words or more, ends in a noun of action or state (destruction, cessation, pacifier) and has
        nothing relating it to the words before it, once the glossary's renderings of the members are set aside (knowledge exhaustion for vidyākṣaya, ageing and
        death exhaustion for jarāmaraṇakṣaya): the model turns the order of a compound's words on a few characters of a prompt of twenty thousand tokens, and a
        short call about these words alone is obeyed. Not a name, a title, a negation, a describing word of address, a compound that is itself a glossary term, or a list."""
        glossary = self.s.glossary_map
        out: list[tuple[Unit, int, Token]] = []
        for u in units:
            if u.kept_source or u.block.kind == "heading":
                continue
            for n, t in enumerate(u.tokens, 1):
                c, h = t.chosen, (t.chosen.headword if t.chosen is not None else None)
                if t.punct or c is None or h is None or c.kind != "noun" or len(c.members) < 2 or c.members[0] == "na" or t.describing:
                    continue
                if h.kind in ("name", "honorific") or h.stem in glossary or h.stem.lower() in HONORIFICS or any(m in HONORIFICS for m in c.members):
                    continue
                gloss = t.gloss.strip()
                rest = gloss
                for rendering in sorted((glossary[stem] for _, _, stem in term_spans([m.replace("ṁ", "ṃ") for m in c.members], glossary)), key=len, reverse=True):
                    rest = re.sub(re.escape(rendering), " ", rest, flags=re.I)             # "ageing and death" is one member's English, its "and" relates nothing
                if (len(gloss.split()) >= 2 and "," not in gloss and self.ACTION_NOUN_RE.search(gloss.split()[-1]) and not self.COMPOUND_RELATION_RE.search(rest)):
                    out.append((u, n, t))
        return out

    def _mend_compounds(self, units: list[Unit], answers: dict, stats: dict) -> None:
        """Ask once, in one short call, for the glosses of the compounds ``_compound_asks`` finds, and keep an answer that differs and carries a word that relates
        the members. A question to the model, never a correction made in code: "mind component" is as good as "component of mind", and the model is asked to keep
        what already reads as English."""
        asks = self._compound_asks(units)
        stats["compound_asks"], stats["compound_changed"] = len(asks), 0
        if not asks:
            return
        glossary = self.s.glossary_map
        lines = []
        for i, (u, n, t) in enumerate(asks, 1):
            c = t.chosen
            ms = [m.replace("ṁ", "ṃ") for m in c.members]
            at = {i: (j, stem) for i, j, stem in term_spans(ms, glossary)}
            parts, k = [], 0
            while k < len(ms):                              # a term that spans members (jarā + maraṇa is jarāmaraṇa) is shown whole, with its ruling
                j, stem = at.get(k, (k + 1, None))
                parts.append(f"{stem} ({glossary[stem]})" if stem else ms[k])
                k = j
            members = " + ".join(parts)
            lines.append(f"{i}. {modern(t.surface)} = {members}; meanings: {_shown_meaning(c)[:140] or '—'}; first gloss: \"{t.gloss}\"")
        prompt = (f"Below are compound words of a {LANGUAGE['name']} text, each with its members and the gloss first written for it. A compound's gloss renders every member, in English order, "
                  "joined by the word that relates them (of, by, in, and). Where the last word of a gloss names an action or a state (destruction, payment, cessation) and nothing relates it "
                  "to the words before it, the gloss is in Sanskrit order: put that word first and join the rest with \"of\": \"enemy destruction\" becomes \"destruction of enemies\", "
                  "\"debt payment\" becomes \"payment of debts\". Give each gloss again in one to six English words, in Australian spelling, with the glossary's rendering for a member "
                  "that has one (shown in brackets).\n\n" + "\n".join(lines) + "\n\nAnswer in JSON, {\"words\": [{\"n\": 1, \"gloss\": \"...\"}]}: one entry for every word above, giving its gloss again.")
        messages = [{"role": "system", "content": analysis_system_prompt()}, {"role": "user", "content": prompt}]
        model = self.models.get("stage2")
        ctx, think = self._context_of(model), self.s.think_for(2)
        budget = output_budget(50 + 40 * len(asks), ctx, self._estimate(prompt), think, self.s.thinking_headroom, self.s.max_output_tokens)
        self.progress(f"stage 2: {len(asks)} compound gloss(es) asked again")
        reply = self._generate("stage2", model, messages, budget, think, COMPOUND_SCHEMA, part="compound glosses", words=[modern(t.surface) for _, _, t in asks])
        try:
            given = {int(w["n"]): str(w["gloss"]).strip() for w in json.loads(reply.text).get("words", []) if isinstance(w, dict)}
        except (ValueError, KeyError, TypeError, AttributeError):
            return                                           # nothing usable: the first glosses stand
        changed: dict[str, dict[int, str]] = {}
        for i, (u, n, t) in enumerate(asks, 1):
            new = given.get(i, "")
            if new and new.lower() != t.gloss.strip().lower() and self.COMPOUND_RELATION_RE.search(new) and 2 <= len(new.split()) <= 12:
                changed.setdefault(u.number, {})[n] = new
        for u in units:
            if u.number in changed:
                choice, gloss = answers.get(u.number, ({}, {}))
                u.departures = u.kept_first = 0              # counted once already, when the unit was first applied
                self._apply_tokens(u, choice, {**gloss, **changed[u.number]})
                self._remember2(u)
                stats["compound_changed"] += len(changed[u.number])

    def _chat(self, stage: str, model, messages: list[dict], max_tokens: int, thinking, schema: dict | None = None, overrun_retry: bool = True) -> Reply:
        """One model call of Stage 1 or 3, from the cache when the same prompt has been answered by this model before (a complete
        answer only: never a reply cut at its limit), and always in the run's call log. Stage 2 is cached by unit instead."""
        name = self.s.model_for(int(stage[5]))
        raw = "\x00".join(["call", stage, name, str(thinking), str(self.s.temperature), str(self.s.thinking_sampling), str(self.s.seed),
                           "|".join(self.s.glossary_terms), json.dumps(messages, ensure_ascii=False), "schema" if schema else ""])
        key = hashlib.sha256(raw.encode()).hexdigest()
        hit = self.cache.get(key)
        if hit and hit.get("stage") == "call" and hit.get("text"):
            reply = Reply(hit["text"], "stop")
            self.runlog.call(stage, messages, reply, model=name, cached=True)
            return reply
        reply = self._generate(stage, model, messages, max_tokens, thinking, schema, overrun_retry=overrun_retry)
        if reply.finish_reason != "length" and reply.text.strip():
            self.cache[key] = {"stage": "call", "text": reply.text}
            self._dirty = True
        return reply

    def _generate(self, stage: str, model, messages: list[dict], max_tokens: int, thinking, schema: dict | None = None, overrun_retry: bool = True, **log) -> Reply:
        """One call to the model, kept in the run's call log. A call that thinks is sampled as its model's makers say, with the run's seed
        (``Settings.thinking_sampling``); any other call is greedy. A call that spends its whole budget thinking and writes no answer
        (finish ``length``, no text) is a thinking overrun: halving a pass would not shorten the thinking, so the same call is asked
        again without thinking, and the run says so (``run.json``: ``thinking_overruns``)."""
        name = self.s.model_for(int(stage[5]))
        extra = {"schema": schema} if schema else {}

        def call(think, budget: int) -> Reply:
            options = {"temperature": self.s.temperature}
            if think and self.s.thinking_sampling:
                options = thinking_sampling(name)
            self.calls += 1
            reply = model.chat(messages, max_tokens=budget, thinking=think, seed=self.s.seed, **options, **extra)
            self._observe(messages[-1]["content"], reply)
            return reply

        reply = call(thinking, max_tokens)
        if overrun_retry and thinking and reply.finish_reason == "length" and not reply.text.strip():       # (a caller that asks again itself, with thinking, says so)
            self.overruns += 1
            self.runlog.call(stage, messages, reply, model=name, overrun=True, **log)
            self.progress(f"{stage}: the model spent its whole budget thinking and wrote no answer; asking again without thinking")
            reply = call(False, max(256, max_tokens - self.s.thinking_headroom))
            self.runlog.call(stage, messages, reply, model=name, retry="without thinking", **log)
            return reply
        self.runlog.call(stage, messages, reply, model=name, **log)
        return reply

    def stage_prompts(self, text: str, stage: int, segments: list[tuple[str, str]] | None = None, stage1_from: str | Path | None = None,
                      stage2_from: str | Path | None = None, stage3_baselines: str | Path | None = None) -> tuple[list[list[dict]], int]:
        """The exact prompts a stage would send for this document, built by the code that sends them (``kavi prompt``): what a subagent
        making a reference is given, so that it has the context the model has. Returns the messages of each pass shown and the number
        of passes the planner cuts the text into (one when the whole text fits, the usual case). Stage 1 shows its first pass, since a
        later pass is given the earlier replies; Stage 2 shows every pass; Stage 3 shows its copy call and its first edit pass and needs Stage 1's
        text and Stage 2's answers, recorded (and, to show each sentence's own words of the free translation in the edit pass, a run's
        ``stage3.baselines.txt``)."""
        _, units = self.build_units(text, segments)
        for u in units:
            if u.source.strip() and not u.tokens:
                u.tokens = analyse_tokens(self.dpd, u.masked or u.source)
        whole = stage1.plain_text(units)
        ctx = self.s.context_tokens or self.CONTEXT_FALLBACK
        read = lambda p: Path(p).expanduser().read_text(encoding="utf-8")
        if stage == 1:
            return stage1.prompts(self, units, ctx)
        if stage == 2:
            for u in units:
                if u.source.strip() and self._title_of_names(u):
                    u.kept_source = True
            todo = [u for u in units if u.source.strip() and not u.kept_source and any(not t.punct for t in u.tokens)]
            _, cost, _, messages_for = self._s2_planner(todo, whole, ctx)
            chunks = plan(todo, cost, ctx)
            return [messages_for(chunk) for chunk in chunks], len(chunks)
        if not (stage1_from and stage2_from):
            raise ValueError("Stage 3's prompt is built from Stage 1's translation and Stage 2's analysis: give --stage1-from and --stage2-from")
        self.stage2(units, whole, answers_from=read(stage2_from))        # the recorded answers are applied; no model is asked
        return stage3.prompts(self, units, read(stage1_from).strip(), whole, ctx, read(stage3_baselines) if stage3_baselines else None)

    @staticmethod
    def _term_counts(unit: Unit, glossary: dict[str, str]) -> dict[str, int]:
        """How many words of a unit stand for each ruled term of the glossary. A word that is itself a ruled term (by the reading in force) stands
        for that term alone (abhāva is not also a bhāva, nor svabhāva); any other word stands for the ruled terms among its members (``token_terms``:
        the longest run of members first). The checker needs the number: a term that already stands as ruled as often as the unit has it is
        rendered, and its alternatives found beside it render other words (1.3: four `pratyaya` (causes), one of them the `hetu` (primary cause))."""
        counts: dict[str, int] = {}
        for t in unit.tokens:
            if t.punct:
                continue
            head = t.parse.headword
            own = _glossary_stem(head, glossary).replace("ṁ", "ṃ") if head is not None else ""
            for s in ([own] if glossary.get(own) else [s for s in token_terms(t, glossary) if glossary.get(s)]):
                counts[s] = counts.get(s, 0) + 1
        return counts

    def _finish_line(self, unit: Unit, text: str) -> str:
        """The house conventions on a unit's English line (Stage 3): the checker's mends, a mantra's form, the first-use gloss,
        the placeholders, and the form rules; sets the unit's ``translation`` and its checker findings."""
        text = re.sub(r"`{2,}(?=[^`\s])", "`", text)       # a model's slip, ``word` (English): one backtick opens a span
        if unit.title:                                   # a title is the free translation's, as it stands: no glossary mends, no first-use wrapping, no mantra form
            fixed, findings = text, []
        else:
            glossary = self.s.glossary_map
            fixed, findings = lint(unit.analyses, text, glossary, alternatives=self.s.glossary_alternatives,
                                   glossed=self._glossed, exempt={term_key(k) for k in unit.address}, term_counts=self._term_counts(unit, glossary))
            fixed = format_mantra(unit.source, fixed)
        fixed = self._fit_placeholders(unit, self._gloss_once(fixed, {term_key(k) for k in unit.address}))
        unit.current = unit.translation = undouble(australian(modern(self._clean_forms(unit, fixed))), text, list(unit.terms.values()))
        unit.draft = unit.translation
        unit.lint = findings
        unit.open_findings = [f for f in findings if f.severity == "ask"]
        return unit.translation

    # -- document rendering ------------------------------------------------------------

    def render_group(self, u: Unit, with_translation: bool = True) -> list[str]:
        num_str = f"{u.number} " if u.number else ""
        lines = [f"{num_str}{modern(u.source).strip()}  ", u.analysis_line() + "  ", u.gloss_line() + ("  " if with_translation else "")]
        if with_translation:
            lines.append(u.final)
        return lines

    def build_units(self, text: str, segments: list[tuple[str, str]] | None = None) -> tuple[list[Block], list[Unit]]:
        """The translatable units of a document (sentences, verse lines, headings, list items, table cells), each with where it
        stands in its paragraph or verse."""
        if hasattr(self.dpd, "junction_marks"):
            self.dpd.junction_marks = junction_marked(text)          # an edition that marks its vowel junctions (nâpi): its marked words are cut there
        blocks = parse_markdown(text)
        units_all: list[Unit] = []
        seg_pos = 0
        para_no = 0
        other_no = 0
        for b in blocks:
            if not b.translatable or not HAS_LETTERS_RE.search(b.text or " ".join(c for r in b.cells for c in r)):
                continue
            if b.kind in ("heading", "list"):
                if not self._translatable(b.text):
                    continue
                other_no += 1                            # headings and list items do not use up paragraph numbers
                units_all.append(self._unit(b, b.text, f"{'0' if b.kind == 'heading' else 'L'}.{other_no}"))
            elif b.kind == "table":
                for ri, row in enumerate(b.cells):
                    for ci, cell in enumerate(row):
                        if self._translatable(cell):
                            units_all.append(self._unit(b, cell, f"T.{ri}.{ci}", cell=(ri, ci)))
            elif b.kind == "para":
                if not self._translatable(b.text):
                    continue                             # English prose on a mixed page stays as it is
                para_no += 1
                pieces, seg_pos, verse = units_pieces(b.text, segments, para_no, seg_pos)
                units_all.extend(self._unit(b, txt, num, verse=verse) for num, txt in pieces)
        for i, u in enumerate(units_all):                # where each unit stands in its paragraph or verse: a capital, a full stop
            u.opens = i == 0 or units_all[i - 1].block is not u.block
            u.closes = i + 1 == len(units_all) or units_all[i + 1].block is not u.block
        return blocks, units_all

    def _title_forms(self, units: list[Unit]) -> None:
        """The title of the text stays as the source writes it, with its English in parentheses."""
        for u in units:
            if u.block.kind == "heading" and u.block.prefix.strip() == "#" and not u.kept_source and not u.kept and u.translation:
                title = modern(u.source).strip()
                if title and not re.search(re.escape(title), u.translation, re.I):
                    u.current = u.translation = f"{title} ({u.translation})"

    def _settings_record(self, until: int, **given) -> dict:
        s = self.s
        return {"lang": s.lang, "until": until, "models": {n: s.model_for(n) for n in (1, 2, 3)}, "thinking": {n: s.think_for(n) for n in (1, 2, 3)},
                "context_tokens": s.context_tokens, "max_output_tokens": s.max_output_tokens, "thinking_headroom": s.thinking_headroom,
                "stage3_passes": s.stage3_passes, "plain_terms": s.plain_terms, "stage1_off": list(s.stage1_off), "temperature": s.temperature,
                "thinking_sampling": s.thinking_sampling, "seed": s.seed,
                "glossary": str(s.glossary) if s.glossary else None, **{k: str(v) for k, v in given.items() if v}}

    def translate_markdown(self, text: str, segments: list[tuple[str, str]] | None = None, interlinear: bool = False, until: int = 3,
                           stage1_from: str | Path | None = None, stage2_from: str | Path | None = None,
                           stage3_from: str | Path | None = None, refine: bool = True) -> Result:
        """The three stages over a whole document. Stage 1 translates the whole text freely; Stage 2 gives lines 2 and 3 from the
        text and the lexicon alone; Stage 3 writes line 4 from the two. ``until`` stops after a stage (Stage 2 is independent of
        Stage 1, so 2 runs Stage 2 alone); ``stage1_from``, ``stage2_from`` and ``stage3_from`` take a recorded stage file instead of
        running that stage. The three pages are always built from what the run has; ``interlinear`` only chooses which one is
        ``Result.markdown``. Every call and every stage's output is kept in the run log."""
        t0 = time.time()
        calls0 = self.calls
        blocks, units_all = self.build_units(text, segments)
        self._seen_spans.clear()
        self._glossed.clear()
        for u in units_all:
            if u.source.strip() and not u.tokens:
                u.tokens = analyse_tokens(self.dpd, u.masked or u.source)
        whole = stage1.plain_text(units_all)
        result = Result("", units_all, 0.0, 0, runlog=self.runlog)
        read = lambda p: Path(p).expanduser().read_text(encoding="utf-8")

        if until in (1, 3):                              # Stage 1: the free translation of the whole text
            if stage1_from:
                result.stage1_text = read(stage1_from).strip()
                self.runlog.keep("stage1.txt", result.stage1_text + "\n")
            else:
                result.stage1 = stage1.run(self, units_all, whole)
                result.stage1_text = result.stage1.text
        if until in (2, 3):                              # Stage 2: lines 2 and 3, from the text and the lexicon alone
            given = read(stage2_from) if stage2_from else None
            result.stage2 = self.stage2(units_all, whole, answers_from=given)
        if until == 3:                                   # Stage 3: line 4, from Stage 1 and Stage 2
            if stage3_from:
                result.stage3 = stage3.from_text(self, units_all, read(stage3_from))
            else:
                result.stage3 = stage3.run(self, units_all, result.stage1_text, whole, refine=refine)

        en_md, inter_md, fp_md = self._pages(text, blocks, units_all, result.stage1_text, english=until == 3, analysis=until >= 2)
        result.en_markdown, result.interlinear_markdown, result.first_pass_en = en_md, inter_md, fp_md
        result.markdown = fp_md if until == 1 else (inter_md if interlinear or until == 2 else en_md)
        self.runlog.keep("interlinear.md", inter_md)
        self.runlog.keep("english.md", en_md)
        self.runlog.keep("stage1-page.md", fp_md)
        result.seconds, result.model_calls = time.time() - t0, self.calls - calls0
        self.runlog.keep("report.md", result.report())
        self.runlog.finish(self._settings_record(until, stage1_from=stage1_from, stage2_from=stage2_from, stage3_from=stage3_from),
                           units=len(units_all), model_calls=result.model_calls, thinking_overruns=self.overruns)
        self.save_cache()
        clear_metal_cache()
        return result

    def _pages(self, text: str, blocks: list[Block], units_all: list[Unit], stage1_text: str, english: bool, analysis: bool) -> tuple[str, str, str]:
        """The three pages in the document's own layout: plain English (Stage 3's lines), the four-line interlinear, and the Stage 1
        page (the free translation's paragraphs, one for each block when their counts agree, else the free text as it is)."""
        blocks_en, blocks_inter, blocks_fp = parse_markdown(text), parse_markdown(text), parse_markdown(text)
        para_groups: dict[int, list[Unit]] = {}
        for u in units_all:
            para_groups.setdefault(id(u.block), []).append(u)
        ordered = [b for b in blocks if id(b) in para_groups]
        matched = stage1.match_paragraphs(len(ordered), stage1_text) if stage1_text else None
        fp_of = {id(b): para for b, para in zip(ordered, matched)} if matched else {}
        for b, b_en, b_inter, b_fp in zip(blocks, blocks_en, blocks_inter, blocks_fp):
            b_units = para_groups.get(id(b))
            if not b_units:
                continue
            fp = fp_of.get(id(b))
            if b.kind in ("heading", "list"):
                if english:
                    b_en.translation = b_inter.translation = b_units[0].final
                if fp:
                    b_fp.translation = fp
            elif b.kind == "table":
                for tb in (b_en, b_inter, b_fp):
                    tb.cell_translations = [[None] * len(r) for r in b.cells]
                cells = (fp or "").split("\n")
                for k, u in enumerate(b_units):
                    if u.cell is not None:
                        ri, ci = u.cell
                        if english:
                            b_en.cell_translations[ri][ci] = b_inter.cell_translations[ri][ci] = u.final
                        if fp and len(cells) == len(b_units):
                            b_fp.cell_translations[ri][ci] = cells[k]
            elif b.kind == "para":
                verse = b_units[0].verse
                out_inter: list[str] = []
                for u in b_units:
                    if out_inter:
                        out_inter.append("")
                    out_inter.extend(self.render_group(u, with_translation=english and not verse)[: (4 if english else 3) if analysis else 1])
                if verse and english:
                    out_inter.append("")
                    out_inter.extend(f"{u.final}  " for u in b_units[:-1])
                    out_inter.append(b_units[-1].final)
                b_inter.kind = "verbatim"
                b_inter.lines = out_inter
                if verse:
                    if english:
                        b_en.kind = "verbatim"
                        b_en.lines = [b_en.prefix + f"{u.final}  " for u in b_units[:-1]] + [b_en.prefix + b_units[-1].final]
                    if fp:
                        b_fp.kind = "verbatim"
                        rows = fp.split("\n")
                        b_fp.lines = [b_fp.prefix + f"{row}  " for row in rows[:-1]] + [b_fp.prefix + rows[-1]]
                else:
                    if english:
                        b_en.kind = "para"
                        b_en.translation = " ".join(u.final for u in b_units)
                    if fp:
                        b_fp.kind = "para"
                        b_fp.translation = fp
        en_md, inter_md, fp_md = render(blocks_en), render(blocks_inter), render(blocks_fp)
        if stage1_text and not matched:
            fp_md = stage1_text.strip() + "\n"           # the counts do not agree: the free text, as it is
        return (
            sanitise_markdown_angles(en_md),
            sanitise_markdown_angles(inter_md),
            sanitise_markdown_angles(fp_md),
        )
