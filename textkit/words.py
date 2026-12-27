"""Split text into lower-case words without the punctuation at their ends."""

import unicodedata


def words(text: str) -> list[str]:
    """The words of the text in order, in lower case, without the punctuation at their ends."""
    result = []
    for piece in text.split():
        start = 0
        end = len(piece)
        while start < end and unicodedata.category(piece[start]).startswith("P"):
            start += 1
        while end > start and unicodedata.category(piece[end - 1]).startswith("P"):
            end -= 1
        word = piece[start:end].lower()
        if word:
            result.append(word)
    return result


def longest(text: str) -> str:
    """The longest word of the text, the first of them on a tie, or "" when it has no words."""
    return max(words(text), key=len, default="")
