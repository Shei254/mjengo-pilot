import pytest

from textkit.slugs import slug


@pytest.mark.parametrize("text, expected", [
    ("Hello, World!", "hello-world"),
    ("  Crème   brûlée ", "creme-brulee"),
    ("a--b__c", "a-b-c"),
    ("", ""),
])
def test_slug(text, expected):
    assert slug(text) == expected


@pytest.mark.parametrize("text, max_length, expected", [
    ("A Day at the Museum", 10, "a-day-at"),
    ("Hello, World!", 4, "hell"),
    ("Hello, World!", 60, "hello-world"),
    ("Hello, World!", 11, "hello-world"),
    ("Hello, World!", 10, "hello"),
    ("Hello, World!", 6, "hello"),
    ("Hello, World!", 5, "hello"),
    ("", 5, ""),
    ("!!!", 5, ""),
])
def test_slug_max_length(text, max_length, expected):
    assert slug(text, max_length=max_length) == expected


@pytest.mark.parametrize("text, max_length", [
    ("Hello, World!", 0),
    ("Hello, World!", -1),
    ("", 0),
])
def test_slug_max_length_below_one(text, max_length):
    with pytest.raises(ValueError, match="at least 1"):
        slug(text, max_length=max_length)
