"""The length of a post as X (formerly Twitter) counts it."""

import re
import struct
import unicodedata

from textkit._post_patterns import ASCII_DOMAIN, EMOJI, LINK, NO_PROTOCOL_BEFORE, PIECE, TCO_LINK

# What X documents: https://docs.x.com/fundamentals/counting-characters
# and https://raw.githubusercontent.com/twitter/twitter-text/master/config/v3.json
MAX_LENGTH = 280
LINK_LENGTH = 23
EMOJI_WEIGHT = 2
DEFAULT_WEIGHT = 2
ONE_WEIGHT_RANGES = ((0x0000, 0x10FF), (0x2000, 0x200D), (0x2010, 0x201F), (0x2032, 0x2037))

# The limits of twitter-text on what is a link.
_DEFAULT_PROTOCOL = "https://"
_MAX_LINK_LENGTH = 4096
_MAX_LABEL_LENGTH = 63
_MAX_TCO_CODE_LENGTH = 40

_SURROGATE_PAIR = re.compile(r"[\ud800-\udbff][\udc00-\udfff]")
# Python's ignore-case also matches these four to ASCII i, s and k, which JavaScript's does not. Each gets a stand-in
# that the patterns treat the same in every other way.
_NO_ASCII_FOLD = str.maketrans("\u0130\u0131\u017f\u212a", "\u0100\u0100\u0100\u2100")


def _to_units(text: str) -> str:
    data = text.encode("utf-16-le", "surrogatepass")
    return "".join(chr(unit) for unit, in struct.iter_unpack("<H", data))


def _from_units(units: str) -> str:
    return units.encode("utf-16-le", "surrogatepass").decode("utf-16-le", "surrogatepass")


def _label_length(label: str) -> int:
    if len(label) > _MAX_LABEL_LENGTH:  # never shorter in punycode, which is slow to make for a long label
        return len(label)
    parts = re.split("[\u3002\uff0e\uff61]", label)  # punycode.js takes these for dots too
    return len(".".join(p if p.isascii() else "xn--" + p.encode("punycode").decode("ascii") for p in parts))


def _is_valid(url: str, protocol: str, domain: str) -> bool:
    if domain.startswith("xn--") and not ASCII_DOMAIN.search(domain):
        return False
    if len(protocol) + len(url) > _MAX_LINK_LENGTH:
        return False
    return all(0 < _label_length(label) <= _MAX_LABEL_LENGTH for label in _from_units(domain).split("."))


def _links_in(piece: str):
    """The (start, end) of each link in a piece, as extractUrlsWithIndices.js finds them.

    A piece has no whitespace but for the one character before it, which a match takes as the character before a link.
    """
    for match in LINK.finditer(piece.translate(_NO_ASCII_FOLD)):
        start, end = match.span("url")
        url = piece[start:end]
        protocol = match["protocol"]
        domain = piece[slice(*match.span("domain"))]
        if not _is_valid(url, protocol or _DEFAULT_PROTOCOL, domain):
            continue
        if protocol:
            tco = TCO_LINK.match(match["url"])
            if not tco:
                yield start, end
            elif len(tco["code"]) <= _MAX_TCO_CODE_LENGTH:
                yield start, start + tco.end()
        elif not NO_PROTOCOL_BEFORE.search(match["before"]):
            # Only the ASCII and accented Latin parts of the domain are links.
            found, ascii_end = [], 0
            for ascii_domain in ASCII_DOMAIN.findall(match["domain"]):
                ascii_start = match["domain"].find(ascii_domain, ascii_end)
                ascii_end = ascii_start + len(ascii_domain)
                found.append((start + ascii_start, start + ascii_end))
            if found and match["path"]:
                # The last one takes the path. Its length is the link's without the rest of the domain.
                first, last_end = found[-1]
                found[-1] = first, first + len(url) - len(domain) + last_end - first
            yield from found


def _spans(units: str) -> dict[int, tuple[int, int]]:
    """For the start of each link and emoji: where it ends and what it counts."""
    emoji = {match.start(): (match.end(), EMOJI_WEIGHT) for match in EMOJI.finditer(units)}
    links = {}
    for piece in PIECE.finditer(units):
        if "." in piece[0]:
            for start, end in _links_in(piece[0]):
                links[piece.start() + start] = (piece.start() + end, LINK_LENGTH)
    return emoji | links


def post_length(text: str) -> int:
    """The length of the text as X counts it in a post."""
    units = _to_units(unicodedata.normalize("NFC", text))
    spans = _spans(units)
    length = position = 0
    while position < len(units):
        if position in spans:
            position, weight = spans[position]
        elif pair := _SURROGATE_PAIR.match(units, position):
            position, weight = pair.end(), DEFAULT_WEIGHT
        else:
            code = ord(units[position])
            one = any(first <= code <= last for first, last in ONE_WEIGHT_RANGES)
            position, weight = position + 1, 1 if one else DEFAULT_WEIGHT
        length += weight
    return length


def fits(text: str) -> bool:
    """Whether the text is short enough for one post."""
    return post_length(text) <= MAX_LENGTH
