import pytest

from textkit.reading import minutes


@pytest.mark.parametrize("text, expected", [
    ("word " * 1, 1),
    ("word " * 200, 1),
    ("word " * 201, 2),
    ("word " * 400, 2),
    ("word " * 401, 3),
    ("word " * 5000, 25),
    ("", 0),
    (" \t\n ", 0),
    (" \t\n" + " \t\n".join(["word"] * 200) + " \t\n", 1),
    (" \t\n" + " \t\n".join(["word"] * 201) + " \t\n", 2),
    ("word " * 200 + "-", 2),
    (" ".join(["well-known"] * 200), 1),
])
def test_minutes(text, expected):
    assert minutes(text) == expected
