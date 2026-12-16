from pathlib import Path

from bioseq.cli import main, summarize

TOY = Path(__file__).resolve().parents[1] / "data" / "examples" / "toy.fasta"


def test_summary_of_toy_file():
    rows = summarize(TOY)
    assert [r["id"] for r in rows] == ["toy_1", "toy_2", "toy_3"]
    assert all(r["length"] == 45 for r in rows)


def test_main_prints_a_table(capsys):
    assert main([str(TOY)]) == 0
    out = capsys.readouterr().out.splitlines()
    assert out[0].split() == ["id", "length", "GC"] and len(out) == 4
