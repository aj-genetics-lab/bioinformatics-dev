from bioseq.alignment import identity, needleman_wunsch, smith_waterman


def _rescore(top, bottom, match, mismatch, gap):
    pairs = zip(top, bottom, strict=True)
    return sum(gap if "-" in (x, y) else (match if x == y else mismatch) for x, y in pairs)


def test_global_alignment_keeps_every_letter_and_its_score():
    aln = needleman_wunsch("GATTACA", "GCATGCU")
    assert aln.top.replace("-", "") == "GATTACA" and aln.bottom.replace("-", "") == "GCATGCU"
    assert len(aln.top) == len(aln.bottom)
    assert aln.score == _rescore(aln.top, aln.bottom, 1, -1, -2)


def test_identical_sequences():
    aln = needleman_wunsch("ACGT", "ACGT")
    assert aln == aln.__class__("ACGT", "ACGT", 4)
    assert identity(aln) == 1.0


def test_local_alignment_finds_the_shared_region():
    aln = smith_waterman("TTTTACGTACGTTTTT", "GGGACGTACGGGG")
    assert aln.top == aln.bottom == "ACGTACG"
    assert aln.score == 14


def test_local_score_is_never_negative():
    assert smith_waterman("AAAA", "TTTT").score == 0
