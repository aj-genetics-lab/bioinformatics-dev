# Sequence Statistics

- **GC content** = (G + C) / (A + C + G + T). It differs between genomes and regions.
- **GC skew** = (G − C) / (G + C) along a sliding window.
- **k-mers** are all substrings of length k. A sequence of length n has n − k + 1 of them.
  k-mer counts are the basis of many fast comparison methods.

```python
from bioseq import gc_content, kmer_counts, sliding_gc
gc_content("GGCCAATT")      # 0.5
kmer_counts("AAAT", 2)       # {'AA': 2, 'AT': 1}
```
