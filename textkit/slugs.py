"""Turn a title into the part of an address that names it."""

import re
import unicodedata


def slug(text: str, max_length: int | None = None) -> str:
    """The text in lower case ASCII, its words joined with hyphens, at most max_length characters."""
    if max_length is not None and max_length < 1:
        raise ValueError("max_length must be at least 1")
    plain = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    joined = "-".join(re.findall(r"[a-z0-9]+", plain.lower()))
    if max_length is None or len(joined) <= max_length:
        return joined
    cut = joined[:max_length + 1].rfind("-")
    return joined[:cut] if cut != -1 else joined[:max_length]
