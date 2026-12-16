# Phylogenetic Trees

A phylogenetic tree shows how sequences are related. **UPGMA** repeatedly joins the two closest
clusters and averages their distances to the rest. It assumes all lineages change at the same
rate (a molecular clock), so it is a teaching method; neighbour-joining and maximum likelihood are
used in research.

```python
from bioseq import upgma
upgma(["A", "B", "C"], [[0, 2, 6], [2, 0, 6], [6, 6, 0]])  # '(C:3,(A:1,B:1):2);'
```
Trees are written in **Newick** format: nested brackets with branch lengths after colons.
