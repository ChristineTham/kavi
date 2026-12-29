"""Markdown structure: cut a document into translatable blocks and put it back together.

The unit of translation is the paragraph (a run of plain lines with the same blockquote prefix), a heading,
a list item or a table cell. Code fences, HTML/JSX blocks, horizontal rules, blank lines and anything that
is only markup pass through untouched. Inline constructs that must survive verbatim — code spans, links,
footnote markers, tags, URLs — are swapped for ``%%n%%`` placeholders before the text reaches a model and
restored afterwards; a translation that loses or invents a placeholder is rejected by the caller.

Sentence splitting is for long paragraphs and for the word-by-word review: Pāḷi editions end sentences
with ``.``, ``?`` and ``!`` and mark verse pādas with ``|``/``||`` or a hard line break.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

# --------------------------------------------------------------------------------------
# Inline protection
# --------------------------------------------------------------------------------------

HTML_TAG_NAMES = (
    r"a|abbr|b|blockquote|br|caption|cite|code|col|colgroup|dd|del|details|dfn|div|dl|dt|em|"
    r"figcaption|figure|footer|h[1-6]|header|hr|i|iframe|img|ins|kbd|li|main|mark|nav|ol|p|pre|"
    r"q|rp|rt|ruby|s|samp|section|small|span|strong|sub|summary|sup|table|tbody|td|tfoot|th|thead|"
    r"time|tr|u|ul|var|wbr"
)
_HTML_ATTR_VAL = r'(?:"[^"\n]*"|\'[^\'\n]*\'|\{[^}\n]*\})'
_HTML_ATTR = rf"\s+[a-zA-Z_:][-a-zA-Z0-9_:.]*(?:\s*=\s*{_HTML_ATTR_VAL})?"
_HTML_REQ_ATTR = rf"\s+[a-zA-Z_:][-a-zA-Z0-9_:.]*\s*=\s*{_HTML_ATTR_VAL}"
_HTML_TAG_NAME = rf"(?:{HTML_TAG_NAMES}|[A-Z][A-Za-z0-9]*)"
_HTML_VOID_TAGS = r"br|hr|img|wbr|col"

HTML_CLOSE_RE = re.compile(rf"</({_HTML_TAG_NAME})\s*>")
# Unambiguously genuine HTML/JSX tags (void, self-closing, closing, or with at least one attr=val),
# HTML comments, or Markdown autolinks. Bare opening tags like <a> or <Upako> are only treated as
# HTML/JSX when a matching closing tag appears in the same text/document.
HTML_OR_AUTOLINK_RE = re.compile(
    rf"<(?:{_HTML_VOID_TAGS})(?:{_HTML_ATTR})*\s*/?>"
    rf"|<{_HTML_TAG_NAME}(?:{_HTML_ATTR})*\s*/>"
    rf"|<{_HTML_TAG_NAME}(?:{_HTML_ATTR})*{_HTML_REQ_ATTR}(?:{_HTML_ATTR})*\s*>"
    rf"|</{_HTML_TAG_NAME}\s*>"
    r"|<!--[^-\n]*(?:-(?!->)[^-\n]*)*-->"
    r"|<https?://[^>\s]+>"
    r"|<mailto:[^>\s]+>"
)
_HTML_BARE_OPEN_RE = re.compile(rf"<({_HTML_TAG_NAME})\s*>")

PH_RE = re.compile(r"%%\s*(\d+)\s*%%")
PROTECT_PATTERNS = [
    re.compile(r":badge\[[^\]\n]*\]\{[^}\n]*\}"),      # starlight-heading-badges
    re.compile(r"`[^`\n]+`"),                           # inline code
    HTML_OR_AUTOLINK_RE,                                # HTML / JSX tags, comments, autolinks
    re.compile(r"!?\[[^\]\n]*\]\([^)\n]*\)"),           # links / images
    re.compile(r"\[\^[^\]\n]+\]"),                      # footnote references
    re.compile(r"https?://\S+"),                        # bare URLs
    re.compile(r"\{[^{}\n]*\}"),                        # MDX expressions
]


def protect(text: str) -> tuple[str, list[str]]:
    kept: list[str] = []
    closed = {m.group(1) for m in HTML_CLOSE_RE.finditer(text)}

    def sub(m: re.Match) -> str:
        kept.append(m.group(0))
        return f"%%{len(kept) - 1}%%"

    for pat in PROTECT_PATTERNS:
        text = pat.sub(sub, text)
        if pat is HTML_OR_AUTOLINK_RE and closed:
            text = _HTML_BARE_OPEN_RE.sub(lambda m: sub(m) if m.group(1) in closed else m.group(0), text)
    return text, kept


def restore(text: str, kept: list[str]) -> str:
    for _ in range(len(kept) + 1):
        if not PH_RE.search(text):
            break
        text = PH_RE.sub(lambda m: kept[int(m.group(1))] if int(m.group(1)) < len(kept) else m.group(0), text)
    return text


def placeholders_ok(output: str, masked: str) -> bool:
    return sorted(int(m.group(1)) for m in PH_RE.finditer(output)) == sorted(int(m.group(1)) for m in PH_RE.finditer(masked))


# --------------------------------------------------------------------------------------
# Block structure
# --------------------------------------------------------------------------------------

FENCE_RE = re.compile(r"^(\s*)(`{3,}|~{3,})(.*)$")
HR_RE = re.compile(r"^\s{0,3}([-*_])\s*(?:\1\s*){2,}$")
HEADING_RE = re.compile(r"^(\s{0,3}#{1,6}\s+)(.*?)\s*$")
QUOTE_RE = re.compile(r"^((?:\s*>\s?)+)(.*)$")
LIST_RE = re.compile(r"^(\s*(?:[-*+]|\d+[.)])\s+)(.*)$")
MDX_RE = re.compile(r"^\s*(?:import|export)\s")
TABLE_RE = re.compile(r"^\s*\|")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")
ANCHOR_ONLY_RE = re.compile(r"^\s*<[^>]*>\s*$")
HARDBREAK_RE = re.compile(r"(\s*\\|\s{2,})$")
HAS_LETTERS_RE = re.compile(r"[^\W\d_]", re.UNICODE)


@dataclass
class Block:
    kind: str                      # 'verbatim' | 'heading' | 'list' | 'para' | 'table'
    lines: list[str]               # the original lines
    prefix: str = ""               # blockquote / heading / list marker to put back
    text: str = ""                 # translatable text (paragraph lines joined with \n, hard breaks stripped)
    breaks: list[str] = field(default_factory=list)   # the hard-break token of each paragraph line
    cells: list[list[str]] = field(default_factory=list)  # table: rows of cells
    translation: str | None = None
    cell_translations: list[list[str | None]] = field(default_factory=list)

    @property
    def translatable(self) -> bool:
        return self.kind in ("heading", "list", "para", "table") and bool(HAS_LETTERS_RE.search(self.text or " ".join(c for r in self.cells for c in r)))


def is_table_start(lines: list[str], i: int, quote: str) -> int:
    """Return j > i if lines[i:j] forms a table (has TABLE_SEP_RE), else 0."""
    j = i
    while j < len(lines):
        q2, r2 = split_quote(lines[j])
        if q2 != quote or not TABLE_RE.match(r2):
            break
        j += 1
    if j > i and any(TABLE_SEP_RE.match(split_quote(l)[1]) for l in lines[i:j]):
        return j
    return 0


def split_quote(line: str) -> tuple[str, str]:
    m = QUOTE_RE.match(line)
    return (m.group(1), m.group(2)) if m else ("", line)


def is_structural(rest: str) -> bool:
    s = rest.strip()
    if not s:
        return True
    return bool(HR_RE.match(rest) or MDX_RE.match(rest) or ANCHOR_ONLY_RE.match(rest))


def jsx_block_len(lines: list[str], start: int) -> int:
    _, rest = split_quote(lines[start])
    if not rest.lstrip().startswith("<"):
        return 0
    depth = 0
    for offset in range(start, len(lines)):
        _, body = split_quote(lines[offset])
        depth += body.count("<") - body.count(">")
        if depth <= 0:
            return offset - start + 1
    return 1


def parse_markdown(text: str) -> list[Block]:
    lines = text.split("\n")
    blocks: list[Block] = []
    i = 0

    # frontmatter passes through verbatim
    if lines and lines[0].strip() == "---":
        close = next((j for j in range(1, len(lines)) if lines[j].strip() == "---"), None)
        if close is not None:
            blocks.append(Block("verbatim", lines[: close + 1]))
            i = close + 1

    while i < len(lines):
        line = lines[i]
        quote, rest = split_quote(line)

        fence = FENCE_RE.match(rest)
        if fence:
            marker = fence.group(2)
            j = i + 1
            while j < len(lines):
                _, body = split_quote(lines[j])
                j += 1
                if body.strip().startswith(marker):
                    break
            blocks.append(Block("verbatim", lines[i:j]))
            i = j
            continue

        span = jsx_block_len(lines, i)
        if span:
            blocks.append(Block("verbatim", lines[i: i + span]))
            i += span
            continue

        if is_structural(rest):
            blocks.append(Block("verbatim", [line]))
            i += 1
            continue

        table_end = is_table_start(lines, i, quote)
        if table_end:
            block_lines = lines[i:table_end]
            rows: list[list[str]] = []
            for l in block_lines:
                _, r2 = split_quote(l)
                if TABLE_SEP_RE.match(r2):
                    rows.append([])
                else:
                    rows.append([c.strip() for c in r2.strip().strip("|").split("|")])
            blocks.append(Block("table", block_lines, prefix=quote, cells=rows))
            i = table_end
            continue

        heading = HEADING_RE.match(rest)
        if heading:
            blocks.append(Block("heading", [line], prefix=quote + heading.group(1), text=heading.group(2)))
            i += 1
            continue

        item = LIST_RE.match(rest)
        if item:
            blocks.append(Block("list", [line], prefix=quote + item.group(1), text=item.group(2).strip()))
            i += 1
            continue

        group: list[str] = []
        j = i
        while j < len(lines):
            q2, r2 = split_quote(lines[j])
            lazy = bool(group) and quote.strip() and q2 == "" and not is_structural(r2)   # a blockquote's lazy continuation line
            if (q2 != quote and not lazy) or is_structural(r2) or HEADING_RE.match(r2) or LIST_RE.match(r2) or is_table_start(lines, j, quote):
                break
            if FENCE_RE.match(r2) or jsx_block_len(lines, j):
                break
            group.append(r2)
            j += 1
        breaks = [(m.group(0) if (m := HARDBREAK_RE.search(g)) else "") for g in group]
        stripped = [HARDBREAK_RE.sub("", g) for g in group]
        blocks.append(Block("para", lines[i:j], prefix=quote, text="\n".join(stripped), breaks=breaks))
        i = j
    return blocks


def render(blocks: list[Block]) -> str:
    out: list[str] = []
    for b in blocks:
        if b.kind == "verbatim" or (b.translation is None and not b.cell_translations):
            out.extend(b.lines)
        elif b.kind in ("heading", "list"):
            out.append(b.prefix + (b.translation or b.text))
        elif b.kind == "para":
            parts = (b.translation or b.text).split("\n")
            if len(parts) == len(b.breaks):
                suffixes = b.breaks
            else:
                canonical = next((x for x in b.breaks[:-1] if x), "")
                suffixes = [canonical] * (len(parts) - 1) + [b.breaks[-1] if b.breaks else ""]
            out.extend(b.prefix + p + s for p, s in zip(parts, suffixes))
        elif b.kind == "table":
            for row, line, trs in zip(b.cells, b.lines, b.cell_translations or [[None] * len(r) for r in b.cells]):
                if not row:
                    out.append(line)
                    continue
                cells = [t if t is not None else c for c, t in zip(row, trs)]
                out.append(b.prefix + "| " + " | ".join(cells) + " |")
    return "\n".join(out)


# --------------------------------------------------------------------------------------
# Sentences
# --------------------------------------------------------------------------------------

SENT_END_RE = re.compile(r"[.?!।॥][”’\"')\]]*(?:\s+(?=\S)|$)|\s*\|\|?\s+(?=\S)|\s+//?(?:\s+(?=\S)|$)|\n")
ABBREV_RE = re.compile(r"\b(?:[A-Z][a-z]?|Ma|Saṃ|Aṅ|Dī|Vi|Su|Ni|Pe|Ud|Iti|Dha|Vibh|Pu|Dhs|Ma\.\s*Ni)\.$")


def split_sentences(text: str) -> list[str]:
    """Sentences (or verse lines) of a paragraph, punctuation kept, order kept."""
    pieces: list[str] = []
    start = 0
    for m in SENT_END_RE.finditer(text):
        cand = text[start:m.end()].strip()
        if not cand:
            start = m.end()
            continue
        if m.group(0) != "\n" and ABBREV_RE.search(text[start:m.start() + 1].strip()):
            continue                      # "Ma. Ni." style abbreviation, not a sentence end
        before = text[start:m.start() + 1]
        if m.group(0) != "\n" and any(before.count(o) > before.count(c) and c in text[m.start() + 1:] for o, c in ("()", "[]")):
            continue                      # inside a bracket that closes later: an editor's query "(śca ?)", not a sentence end
        pieces.append(cand)
        start = m.end()
    tail = text[start:].strip()
    if tail:
        pieces.append(tail)
    return pieces or [text.strip()]


def word_count(text: str) -> int:
    return len(re.findall(r"[^\W\d_]+", PH_RE.sub(" ", text)))


_KEEP_ANGLES_RE = re.compile(
    r"`[^`\n]+`"
    r"|\]\(<[^>\s]+>\)"
    rf"|{HTML_OR_AUTOLINK_RE.pattern}"
    rf"|{_HTML_BARE_OPEN_RE.pattern}"
)

_ARROW_SUBS = (
    (re.compile(r"(?<=[\s(])<->(?=\s)"), "↔"),
    (re.compile(r"(?<=[\s(])->(?=[\s\w])"), "→"),
    (re.compile(r"(?<=[\s(])<-(?=\s)"), "←"),
    (re.compile(r"(?<=[\s(;])=>(?=\s)"), "⇒"),
)


def _replace_prose_angles(seg: str) -> str:
    for pat, repl in _ARROW_SUBS:
        seg = pat.sub(repl, seg)
    seg = seg.replace(r"\\<", "⟨").replace(r"\\>", "⟩").replace(r"\<", "⟨").replace(r"\>", "⟩")
    return seg.replace("<", "⟨").replace(">", "⟩")


def _sanitise_angles_line(line: str, closed_tags: set[str] | None = None) -> str:
    """Replace non-HTML '<' and '>' on one Markdown line with Unicode arrows or '⟨'/'⟩'."""
    quote, rest = split_quote(line)
    if "<" not in rest and ">" not in rest:
        return line
    parts: list[str] = []
    pos = 0
    for m in _KEEP_ANGLES_RE.finditer(rest):
        if m.group(1) is not None and (not closed_tags or m.group(1) not in closed_tags):
            continue
        if m.start() > pos:
            parts.append(_replace_prose_angles(rest[pos:m.start()]))
        parts.append(m.group(0))
        pos = m.end()
    if pos < len(rest):
        parts.append(_replace_prose_angles(rest[pos:]))
    return quote + "".join(parts)


def sanitise_markdown_angles(text: str) -> str:
    """Convert non-HTML '<' and '>' in Markdown prose to Unicode arrows or '⟨'/'⟩'.

    Preserves YAML front matter, fenced code blocks, inline code spans, Markdown blockquote prefixes,
    genuine HTML/JSX tags, HTML comments, autolinks, and CommonMark angle-bracket link destinations.
    """
    closed_tags = {m.group(1) for m in HTML_CLOSE_RE.finditer(text)}
    lines = text.splitlines(keepends=True)
    out: list[str] = []
    i = 0
    if lines and lines[0].strip() == "---":
        out.append(lines[0])
        i = 1
        while i < len(lines):
            out.append(lines[i])
            if lines[i].strip() == "---":
                i += 1
                break
            i += 1
    fence_char = ""
    fence_len = 0
    while i < len(lines):
        raw = lines[i]
        nl = "\r\n" if raw.endswith("\r\n") else ("\n" if raw.endswith("\n") else "")
        body = raw[:-len(nl)] if nl else raw
        m = FENCE_RE.match(body)
        if not fence_char and m:
            fence_char, fence_len = m.group(2)[0], len(m.group(2))
            out.append(raw)
        elif fence_char:
            out.append(raw)
            if m and m.group(2)[0] == fence_char and len(m.group(2)) >= fence_len and not m.group(3).strip():
                fence_char, fence_len = "", 0
        else:
            out.append(_sanitise_angles_line(body, closed_tags) + nl)
        i += 1
    return "".join(out)
