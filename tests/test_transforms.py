from bioseq.transforms import complement, reverse_complement, transcribe


def test_strands():
    assert complement("ACGTN") == "TGCAN"
    assert reverse_complement("AAACG") == "CGTTT"
    assert reverse_complement(reverse_complement("ACGGT")) == "ACGGT"
    assert transcribe("ATGC") == "AUGC"
