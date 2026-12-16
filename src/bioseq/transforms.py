"""Basic strand operations taught in every molecular biology course."""
from .composition import validate

_COMPLEMENT = str.maketrans("ACGTN", "TGCAN")


def complement(seq: str) -> str:
    return validate(seq).translate(_COMPLEMENT)


def reverse_complement(seq: str) -> str:
    """The opposite strand, read 5' to 3'."""
    return complement(seq)[::-1]


def transcribe(seq: str) -> str:
    """DNA coding strand to RNA: T becomes U."""
    return validate(seq).replace("T", "U")
