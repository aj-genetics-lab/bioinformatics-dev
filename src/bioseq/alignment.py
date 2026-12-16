"""Pairwise alignment with dynamic programming (linear gap penalty)."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Alignment:
    top: str
    bottom: str
    score: int


def _score(x: str, y: str, match: int, mismatch: int) -> int:
    return match if x == y else mismatch


def needleman_wunsch(a: str, b: str, match: int = 1, mismatch: int = -1, gap: int = -2) -> Alignment:
    """Global alignment: every character of both sequences is aligned."""
    n, m = len(a), len(b)
    score = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        score[i][0] = i * gap
    for j in range(1, m + 1):
        score[0][j] = j * gap
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            score[i][j] = max(score[i - 1][j - 1] + _score(a[i - 1], b[j - 1], match, mismatch),
                              score[i - 1][j] + gap, score[i][j - 1] + gap)
    top, bottom, i, j = [], [], n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0 and score[i][j] == score[i - 1][j - 1] + _score(a[i - 1], b[j - 1], match, mismatch):
            top.append(a[i - 1]); bottom.append(b[j - 1]); i -= 1; j -= 1
        elif i > 0 and score[i][j] == score[i - 1][j] + gap:
            top.append(a[i - 1]); bottom.append("-"); i -= 1
        else:
            top.append("-"); bottom.append(b[j - 1]); j -= 1
    return Alignment("".join(reversed(top)), "".join(reversed(bottom)), score[n][m])


def smith_waterman(a: str, b: str, match: int = 2, mismatch: int = -1, gap: int = -2) -> Alignment:
    """Local alignment: the best-scoring matching region; scores never drop below zero."""
    n, m = len(a), len(b)
    score = [[0] * (m + 1) for _ in range(n + 1)]
    best, best_pos = 0, (0, 0)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            score[i][j] = max(0, score[i - 1][j - 1] + _score(a[i - 1], b[j - 1], match, mismatch),
                              score[i - 1][j] + gap, score[i][j - 1] + gap)
            if score[i][j] > best:
                best, best_pos = score[i][j], (i, j)
    top, bottom = [], []
    i, j = best_pos
    while i > 0 and j > 0 and score[i][j] > 0:
        if score[i][j] == score[i - 1][j - 1] + _score(a[i - 1], b[j - 1], match, mismatch):
            top.append(a[i - 1]); bottom.append(b[j - 1]); i -= 1; j -= 1
        elif score[i][j] == score[i - 1][j] + gap:
            top.append(a[i - 1]); bottom.append("-"); i -= 1
        else:
            top.append("-"); bottom.append(b[j - 1]); j -= 1
    return Alignment("".join(reversed(top)), "".join(reversed(bottom)), best)


def identity(alignment: Alignment) -> float:
    """Share of aligned columns (including gaps) where both rows agree."""
    cols = len(alignment.top)
    same = sum(x == y and x != "-" for x, y in zip(alignment.top, alignment.bottom, strict=True))
    return same / cols if cols else 0.0
