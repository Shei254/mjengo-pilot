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
