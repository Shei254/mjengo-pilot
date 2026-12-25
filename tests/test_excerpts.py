import pytest

from textkit.excerpts import excerpt


@pytest.mark.parametrize("text, max_words, expected", [
    ("Hello,  big\nWorld!", 2, "Hello, big…"),
    ("Hello,  big\nWorld!", 3, "Hello, big World!"),
    ("Hello, big World!", 1, "Hello,…"),
])
def test_excerpt(text, max_words, expected):
    assert excerpt(text, max_words=max_words) == expected


def test_excerpt_default():
    thirty = " ".join(["a"] * 30)
    assert excerpt(thirty) == thirty
    assert excerpt(thirty + " b") == thirty + "…"


@pytest.mark.parametrize("text", ["", " \t\n "])
def test_excerpt_blank(text):
    assert excerpt(text) == ""


@pytest.mark.parametrize("text, max_words", [
    ("Hello", 0),
    ("Hello", -1),
    ("", 0),
    ("", -1),
])
def test_excerpt_max_words_below_one(text, max_words):
    with pytest.raises(ValueError, match="at least 1"):
        excerpt(text, max_words=max_words)
