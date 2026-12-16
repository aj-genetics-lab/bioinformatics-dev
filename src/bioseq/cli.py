"""Command line: summary statistics for every record in a FASTA file.

    python -m bioseq data/examples/toy.fasta
"""
from __future__ import annotations

import argparse

from .composition import gc_content
from .fasta import read


def summarize(path: str) -> list[dict]:
    return [
        {"id": r.id, "length": len(r.sequence), "gc": round(gc_content(r.sequence), 4)}
        for r in read(path)
    ]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="bioseq", description="FASTA summary statistics")
    parser.add_argument("fasta")
    args = parser.parse_args(argv)
    rows = summarize(args.fasta)
    print(f"{'id':<20}{'length':>8}{'GC':>8}")
    for row in rows:
        print(f"{row['id']:<20}{row['length']:>8}{row['gc']:>8.2%}")
    return 0
