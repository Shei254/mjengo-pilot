"""How a text starts, its words as written."""


def excerpt(text: str, max_words: int = 30) -> str:
    """The first max_words words of the text joined by single spaces, ending with … when words were left out."""
    if max_words < 1:
        raise ValueError("max_words must be at least 1")
    pieces = text.split()
    if len(pieces) <= max_words:
        return " ".join(pieces)
    return " ".join(pieces[:max_words]) + "…"
