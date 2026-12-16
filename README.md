# bioinformatics-dev

[![CI](https://github.com/aj-genetics-lab/bioinformatics-dev/actions/workflows/ci.yml/badge.svg)](https://github.com/aj-genetics-lab/bioinformatics-dev/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-Apache%202.0-green)

Learning computational biology and DNA sequence analysis by writing the core algorithms in plain,
readable Python, with notes and tests for each one.

## What is inside

| Module | Topic |
| --- | --- |
| `bioseq.fasta` | Read and write FASTA files |
| `bioseq.composition` | Base counts, GC content, GC skew, k-mers, sliding windows |
| `bioseq.transforms` | Complement, reverse complement, transcription |
| `bioseq.distance` | Hamming, edit distance, p-distance |
| `bioseq.alignment` | Needleman-Wunsch (global), Smith-Waterman (local), identity |
| `bioseq.motifs` | Exact and approximate pattern search, frequent k-mers |
| `bioseq.phylo` | UPGMA trees in Newick format |
| `bioseq.cli` | `python -m bioseq file.fasta` summary table |

## Study notes

Short notes for each topic live in [notes/](notes/README.md), with a [glossary](notes/glossary.md).

## Quick start

```bash
git clone https://github.com/aj-genetics-lab/bioinformatics-dev.git
cd bioinformatics-dev
pip install -e ".[dev]"
python -m bioseq data/examples/toy.fasta
```

```python
from bioseq import gc_content, needleman_wunsch, reverse_complement
reverse_complement("AAACG")                  # 'CGTTT'
needleman_wunsch("GATTACA", "GCATGCU").score
```

## Repository layout

```text
src/bioseq/        the package
tests/             one test file per module
notes/             study notes and glossary
data/examples/     made-up toy sequences
```

## Roadmap

- [x] FASTA, composition, strand operations
- [x] Distances, global and local alignment
- [x] Motif search and UPGMA trees
- [ ] FASTQ quality statistics
- [ ] Multiple sequence alignment basics
- [ ] Notebook walkthroughs with plots

## Tests

`pytest` runs **24 tests** and `ruff check .` checks style; GitHub Actions runs both on every
push. See [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## License

[Apache 2.0](LICENSE)
