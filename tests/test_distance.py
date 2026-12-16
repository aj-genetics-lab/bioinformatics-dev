import pytest

from bioseq.distance import edit_distance, hamming, p_distance


def test_hamming():
    assert hamming("GAGCCTACTAACGGGAT", "CATCGTAATGACGGCCT") == 7
    with pytest.raises(ValueError):
        hamming("A", "AA")


def test_edit_distance():
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("", "ACG") == 3 and edit_distance("ACG", "ACG") == 0


def test_p_distance():
    assert p_distance("AAAA", "AAAT") == 0.25
