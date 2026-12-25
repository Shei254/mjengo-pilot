import pytest

from textkit.counting import most_used


@pytest.mark.parametrize("text, expected", [
    ("b a B, c a d", ["b", "a", "c", "d"]),
    ("b a a", ["a", "b"]),
    ("a b c d e f", ["a", "b", "c", "d", "e"]),
    ("", []),
    (" \t\n ", []),
])
def test_most_used(text, expected):
    assert most_used(text) == expected


def test_most_used_count():
    assert most_used("a b c", count=2) == ["a", "b"]


@pytest.mark.parametrize("text, count", [
    ("Hello", 0),
    ("Hello", -1),
    ("", 0),
    ("", -1),
])
def test_most_used_count_below_one(text, count):
    with pytest.raises(ValueError, match="at least 1"):
        most_used(text, count=count)
