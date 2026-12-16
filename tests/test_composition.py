import pytest

from bioseq.composition import base_counts, gc_content, gc_skew, kmer_counts, sliding_gc


def test_counts_and_gc():
    assert base_counts("acgtNN") == {"A": 1, "C": 1, "G": 1, "T": 1, "N": 2}
    assert gc_content("GGCCAATT") == 0.5
    assert gc_content("NNNN") == 0.0
    assert gc_skew("GGGC") == 0.5 and gc_skew("AT") == 0.0


def test_invalid_characters():
    with pytest.raises(ValueError, match="X"):
        base_counts("ACGX")


def test_kmers():
    assert kmer_counts("AAAT", 2) == {"AA": 2, "AT": 1}
    assert sum(kmer_counts("ACGTACGT", 3).values()) == 6
    with pytest.raises(ValueError):
        kmer_counts("ACGT", 0)


def test_sliding_gc():
    assert sliding_gc("GGAA", window=2) == [1.0, 0.5, 0.0]
    assert sliding_gc("GGAA", window=2, step=2) == [1.0, 0.0]
