import pytest

from bioseq.fasta import Record, format_record, parse, read, write


def test_parse_multiline_records():
    text = """>seq1 first toy sequence
ACGT
acgt
; a comment line
>seq2
GGCC
""".splitlines()
    records = list(parse(text))
    assert records == [Record("seq1", "first toy sequence", "ACGTACGT"), Record("seq2", "", "GGCC")]


def test_sequence_before_header_is_an_error():
    with pytest.raises(ValueError):
        list(parse(["ACGT", ">x", "A"]))


def test_round_trip(tmp_path):
    records = [Record("a", "toy", "ACGT" * 40), Record("b", "", "TTTT")]
    path = tmp_path / "toy.fasta"
    write(records, path, width=50)
    assert read(path) == records
    assert max(len(line) for line in path.read_text().splitlines()[1:4]) == 50


def test_format_wraps_lines():
    assert format_record(Record("x", "", "ACGTAC"), width=4) == ">x\nACGT\nAC\n"
