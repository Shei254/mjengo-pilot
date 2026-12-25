"""Find the words a text uses most."""

from collections import Counter

from textkit.words import words


def most_used(text: str, count: int = 5) -> list[str]:
    """Up to count distinct words of the text, most used first."""
    if count < 1:
        raise ValueError("count must be at least 1")
    return [word for word, _ in Counter(words(text)).most_common(count)]
