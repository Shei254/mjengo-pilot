import pytest

from textkit.templates import fill


@pytest.mark.parametrize("template, values, expected", [
    ("Hello $name", {"name": "Ada"}, "Hello Ada"),
    ("Hello $name", {"name": "Ada", "age": 36}, "Hello Ada"),
    ("$text", {"text": "<b> & $name"}, "<b> & $name"),
    ("Hello $name\n", {"name": "Ada"}, "Hello Ada\n"),
    ("${count}s for $$5", {"count": 3}, "3s for $5"),
])
def test_fill(template, values, expected):
    assert fill(template, values) == expected


def test_fill_missing_name():
    with pytest.raises(KeyError) as error:
        fill("Hello $name", {})
    assert error.value.args == ("name",)


def test_fill_stray_dollar():
    with pytest.raises(ValueError):
        fill("costs $5", {})
