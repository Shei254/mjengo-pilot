import pytest

from textkit.words import longest, words


@pytest.mark.parametrize("text, expected", [
    ("Hello, World!", ["hello", "world"]),
    ("Don't re-read", ["don't", "re-read"]),
    ("one,two - three", ["one,two", "three"]),
    ("“Crème” Don’t", ["crème", "don’t"]),
    ("dogs' $5 c++", ["dogs", "$5", "c++"]),
    ("", []),
    (" \t\n ", []),
])
def test_words(text, expected):
    assert words(text) == expected


@pytest.mark.parametrize("text, expected", [
    ("a quick fox", "quick"),
    ("one two six", "one"),
    ("Hello!", "hello"),
    ("a!!!!! fox", "fox"),
    ("don't stop", "don't"),
    ("", ""),
    (" \t\n ", ""),
    ("... - !", ""),
])
def test_longest(text, expected):
    assert longest(text) == expected
