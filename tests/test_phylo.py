import pytest

from bioseq.distance import p_distance
from bioseq.phylo import upgma


def test_upgma_textbook_example():
    names = ["A", "B", "C"]
    dist = [[0, 2, 6], [2, 0, 6], [6, 6, 0]]
    assert upgma(names, dist) == "(C:3,(A:1,B:1):2);"


def test_upgma_from_toy_sequences():
    seqs = {"s1": "ACGTACGT", "s2": "ACGTACGA", "s3": "TTGTACCA"}
    names = list(seqs)
    dist = [[p_distance(seqs[a], seqs[b]) for b in names] for a in names]
    tree = upgma(names, dist)
    assert "(s1:" in tree and "s2:" in tree and tree.endswith(";")


def test_bad_matrix():
    with pytest.raises(ValueError):
        upgma(["A", "B"], [[0, 1]])
