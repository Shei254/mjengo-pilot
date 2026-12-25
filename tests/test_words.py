import pytest

from textkit.words import words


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
