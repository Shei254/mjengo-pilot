"""Fill the values into a text template."""

from collections.abc import Mapping
from string import Template


def fill(template: str, values: Mapping[str, object]) -> str:
    """The template with each $name replaced by its value; KeyError for a name that values lacks."""
    return Template(template).substitute(values)
