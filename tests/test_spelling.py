"""Australian spelling applied after a reply: only words with a certain Australian form change."""

from kavi.spelling import australian


def test_the_ize_and_yze_verbs_and_their_forms_take_s():
    assert australian("all things are characterized by emptiness; he realized it, recognizing the organization") == \
        "all things are characterised by emptiness; he realised it, recognising the organisation"
    assert australian("analyze, paralyzed, Realize.") == "analyse, paralysed, Realise."


def test_words_that_only_look_like_them_are_left_alone():
    text = "the size of the prize, seized and sized, a bronze maize honorific in the laboratory of the armory, the honorarium"
    assert australian(text) == text


def test_the_or_and_er_words_and_a_few_others_take_their_australian_form():
    assert australian("Color, favorite behavior, a savior's honorable labor; the center of the theaters") == "Colour, favourite behaviour, a saviour's honourable labour; the centre of the theatres"
    assert australian("practicing the practice, he practiced; aging gray defense") == "practising the practice, he practised; ageing grey defence"
