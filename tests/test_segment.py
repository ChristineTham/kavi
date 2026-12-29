from kavi.segment import parse_markdown, render, split_sentences, protect, restore, placeholders_ok, sanitise_markdown_angles


def test_roundtrip_without_translation():
    text = open("tests/samples/balavatara.md", encoding="utf-8").read()
    blocks = parse_markdown(text)
    assert render(blocks) == text
    kinds = [b.kind for b in blocks]
    assert "heading" in kinds and "table" in kinds and "para" in kinds


def test_paragraph_translation_keeps_prefix_and_breaks():
    text = open("tests/samples/dhp.md", encoding="utf-8").read()
    blocks = parse_markdown(text)
    para = next(b for b in blocks if b.kind == "para")
    assert para.prefix == "> " and para.breaks[0] == "\\" and para.text.count("\n") == 2
    para.translation = "a\nb\nc"
    out = render(blocks)
    assert out.splitlines()[0] == "> a\\" and out.splitlines()[2] == "> c"


def test_sentences():
    s = split_sentences("Ekaṃ samayaṃ bhagavā viharati. Tatra kho bhagavā āmantesi— “Dveme, bhikkhave, antā.” Katame dve?")
    assert len(s) == 3 and s[-1] == "Katame dve?"


def test_placeholders():
    masked, kept = protect("see `sandhi` and [§12](/kaccayana/1-sandhikappa#m12) here")
    assert masked == "see %%0%% and %%1%% here" and restore(masked, kept).startswith("see `sandhi`")
    assert placeholders_ok("voir %%1%% et %%0%%", masked) and not placeholders_ok("voir %%0%%", masked)


def test_a_sentence_end_inside_a_bracket_that_closes_later_is_not_a_sentence_end():
    one = "bodhisattvasya(śca ?) prajñāpāramitāmāśritya viharati cittāvaraṇaḥ| cittāvaraṇanāstitvādatrasto"
    assert split_sentences(one) == ["bodhisattvasya(śca ?) prajñāpāramitāmāśritya viharati cittāvaraṇaḥ|", "cittāvaraṇanāstitvādatrasto"]
    assert split_sentences("Is it so (he asked. It is). Yes.") == ["Is it so (he asked. It is).", "Yes."]
    assert split_sentences("One (never closed. Two. Three") == ["One (never closed.", "Two.", "Three"]          # a bracket that never closes splits nothing


def test_protect_ignores_philological_angle_brackets_but_keeps_html():
    text = 'see <na>, <a>, <Upako>, <Speyer 7>, <sup>1</sup>, <i lang="sa-Latn">Ārya</i> and <Component />'
    masked, kept = protect(text)
    assert "<na>" in masked and "<a>" in masked and "<Upako>" in masked and "<Speyer 7>" in masked
    assert "<sup>" not in masked and "<i lang" not in masked and "<Component" not in masked
    assert restore(masked, kept) == text


def test_sanitise_markdown_angles():
    md = (
        "---\n"
        "note: >-\n"
        "  kept in front matter\n"
        "---\n\n"
        "> blockquote with <na>, <a>, <Upako>, <Speyer 7>, \\<iti>, `<code>`, <sup>1</sup> and <i lang=\"sa\">Ārya</i>\n\n"
        "Arrows: A -> B, C <-> D, E => F, if(->since), but <āhara mama-> and <= 24.45>.\n\n"
        "See [link](<https://example.com>) and <https://example.com> and <br> and <!-- ok -->.\n\n"
        "```\n<raw code block>\n```\n"
    )
    out = sanitise_markdown_angles(md)
    assert "note: >-\n" in out
    assert "> blockquote with ⟨na⟩, ⟨a⟩, ⟨Upako⟩, ⟨Speyer 7⟩, ⟨iti⟩, `<code>`, <sup>1</sup> and <i lang=\"sa\">Ārya</i>\n" in out
    assert "Arrows: A → B, C ↔ D, E ⇒ F, if(→since), but ⟨āhara mama-⟩ and ⟨= 24.45⟩.\n" in out
    assert "[link](<https://example.com>) and <https://example.com> and <br> and <!-- ok -->." in out
    assert "```\n<raw code block>\n```" in out
