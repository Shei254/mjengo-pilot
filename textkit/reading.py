"""Say how long a text takes to read."""

import math


def minutes(text: str) -> int:
    """The whole minutes the text takes to read at 200 words a minute, rounded up."""
    return math.ceil(len(text.split()) / 200)
