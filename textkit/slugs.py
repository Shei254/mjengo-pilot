"""Turn a title into the part of an address that names it."""

import re
import unicodedata


def slug(text: str) -> str:
    """The text in lower case ASCII, its words joined with hyphens."""
    plain = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return "-".join(re.findall(r"[a-z0-9]+", plain.lower()))
