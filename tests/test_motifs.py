import pytest

from bioseq.motifs import approximate_matches, find_all, most_frequent_kmers


def test_find_all_overlapping():
    assert find_all("GATATATGCATATACTT", "ATAT") == [2, 4, 10]
    with pytest.raises(ValueError):
        find_all("ACGT", "")


def test_approximate():
    assert approximate_matches("AAAAA", "AAT", 1) == [1, 2, 3]
    assert approximate_matches("ACGT", "TTTT", 1) == []


def test_frequent_kmers():
    assert most_frequent_kmers("ACGTTGCATGTCGCATGATGCATGAGAGCT", 4) == ["CATG", "GCAT"]
