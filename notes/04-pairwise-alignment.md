# Pairwise Alignment

Alignment lines up two sequences so that similar letters share a column, using gaps (`-`).

| Method | Aligns | Key idea |
| --- | --- | --- |
| Needleman-Wunsch | whole sequences (global) | fill a score table, trace back from the corner |
| Smith-Waterman | best matching region (local) | scores never go below 0, trace back from the best cell |

Both run in O(n·m) time and memory. Real tools (BLAST, minimap2) use heuristics to search
millions of sequences quickly. Distances: Hamming (equal length), edit distance (insertions and
deletions allowed).
