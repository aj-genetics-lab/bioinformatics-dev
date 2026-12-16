"""Distances between sequences."""


def hamming(a: str, b: str) -> int:
    """Number of positions that differ; sequences must have equal length."""
    if len(a) != len(b):
        raise ValueError("Hamming distance needs sequences of equal length")
    return sum(x != y for x, y in zip(a, b, strict=True))


def edit_distance(a: str, b: str) -> int:
    """Levenshtein distance (substitution, insertion, deletion each cost 1), O(len(a)*len(b))."""
    previous = list(range(len(b) + 1))
    for i, x in enumerate(a, start=1):
        current = [i]
        for j, y in enumerate(b, start=1):
            current.append(min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + (x != y)))
        previous = current
    return previous[-1]


def p_distance(a: str, b: str) -> float:
    """Share of differing sites between two aligned sequences of equal length."""
    return hamming(a, b) / len(a) if a else 0.0
