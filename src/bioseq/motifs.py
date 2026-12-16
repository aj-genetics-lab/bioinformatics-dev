"""Find where a short pattern occurs in a sequence."""
from __future__ import annotations


def find_all(seq: str, pattern: str) -> list[int]:
    """1-based start positions, overlapping matches included."""
    if not pattern:
        raise ValueError("pattern must not be empty")
    seq, pattern = seq.upper(), pattern.upper()
    return [i + 1 for i in range(len(seq) - len(pattern) + 1) if seq[i:i + len(pattern)] == pattern]


def approximate_matches(seq: str, pattern: str, max_mismatches: int) -> list[int]:
    """1-based starts where pattern matches with at most max_mismatches substitutions."""
    seq, pattern, k = seq.upper(), pattern.upper(), len(pattern)
    return [
        i + 1
        for i in range(len(seq) - k + 1)
        if sum(x != y for x, y in zip(seq[i:i + k], pattern, strict=True)) <= max_mismatches
    ]


def most_frequent_kmers(seq: str, k: int) -> list[str]:
    from .composition import kmer_counts

    counts = kmer_counts(seq, k)
    top = max(counts.values(), default=0)
    return sorted(kmer for kmer, c in counts.items() if c == top)
