"""Composition statistics for DNA sequences."""
from __future__ import annotations

from collections import Counter

DNA = "ACGT"


def validate(seq: str, alphabet: str = DNA + "N") -> str:
    seq = seq.upper()
    bad = sorted(set(seq) - set(alphabet))
    if bad:
        raise ValueError(f"Unexpected characters: {''.join(bad)}")
    return seq


def base_counts(seq: str) -> dict[str, int]:
    counts = Counter(validate(seq))
    return {base: counts.get(base, 0) for base in DNA + "N"}


def gc_content(seq: str) -> float:
    """Share of G and C among A, C, G and T (N is ignored)."""
    counts = base_counts(seq)
    called = sum(counts[b] for b in DNA)
    return (counts["G"] + counts["C"]) / called if called else 0.0


def gc_skew(seq: str) -> float:
    """(G - C) / (G + C); 0.0 when there is no G or C."""
    counts = base_counts(seq)
    total = counts["G"] + counts["C"]
    return (counts["G"] - counts["C"]) / total if total else 0.0


def kmer_counts(seq: str, k: int) -> dict[str, int]:
    if k < 1:
        raise ValueError("k must be at least 1")
    seq = validate(seq)
    counts = Counter(seq[i:i + k] for i in range(len(seq) - k + 1))
    return dict(sorted(counts.items()))


def sliding_gc(seq: str, window: int, step: int = 1) -> list[float]:
    seq = validate(seq)
    return [gc_content(seq[i:i + window]) for i in range(0, len(seq) - window + 1, step)]
