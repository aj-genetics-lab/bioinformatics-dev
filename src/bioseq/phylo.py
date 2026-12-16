"""UPGMA: build a rooted tree from a distance matrix (assumes a molecular clock)."""
from __future__ import annotations


def upgma(names: list[str], dist: list[list[float]]) -> str:
    """Return the tree in Newick format with branch heights, e.g. ((A:1,B:1):2,C:3);"""
    if len(names) != len(dist) or any(len(row) != len(dist) for row in dist):
        raise ValueError("Distance matrix must be square and match the names")
    clusters = {i: (name, 1, 0.0) for i, name in enumerate(names)}  # id -> (newick, size, height)
    d = {(i, j): dist[i][j] for i in clusters for j in clusters if i < j}
    next_id = len(names)
    while len(clusters) > 1:
        (i, j), value = min(d.items(), key=lambda item: item[1])
        height = value / 2
        (ni, si, hi), (nj, sj, hj) = clusters.pop(i), clusters.pop(j)
        node = f"({ni}:{_fmt(height - hi)},{nj}:{_fmt(height - hj)})"
        for k in clusters:
            dik = d.pop((min(i, k), max(i, k)))
            djk = d.pop((min(j, k), max(j, k)))
            d[(k, next_id)] = (dik * si + djk * sj) / (si + sj)
        d.pop((i, j))
        clusters[next_id] = (node, si + sj, height)
        next_id += 1
    return next(iter(clusters.values()))[0] + ";"


def _fmt(x: float) -> str:
    return f"{x:g}"
