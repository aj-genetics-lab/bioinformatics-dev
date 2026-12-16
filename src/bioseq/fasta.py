"""Read and write FASTA files.

A FASTA record is a header line starting with ">" followed by one or more sequence lines.
"""
from __future__ import annotations

from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Record:
    id: str
    description: str
    sequence: str


def parse(lines: Iterable[str]) -> Iterator[Record]:
    header, chunks = None, []
    for raw in lines:
        line = raw.strip()
        if not line or line.startswith(";"):
            continue
        if line.startswith(">"):
            if header is not None:
                yield _record(header, chunks)
            header, chunks = line[1:].strip(), []
        else:
            if header is None:
                raise ValueError("Sequence data found before the first '>' header")
            chunks.append(line.upper())
    if header is not None:
        yield _record(header, chunks)


def _record(header: str, chunks: list[str]) -> Record:
    rid, _, description = header.partition(" ")
    return Record(rid, description, "".join(chunks))


def read(path: str | Path) -> list[Record]:
    with open(path, encoding="utf-8") as handle:
        return list(parse(handle))


def format_record(record: Record, width: int = 60) -> str:
    header = f">{record.id}" + (f" {record.description}" if record.description else "")
    body = [record.sequence[i:i + width] for i in range(0, len(record.sequence), width)]
    return "\n".join([header, *body]) + "\n"


def write(records: Iterable[Record], path: str | Path, width: int = 60) -> None:
    with open(path, "w", encoding="utf-8") as handle:
        for record in records:
            handle.write(format_record(record, width))
