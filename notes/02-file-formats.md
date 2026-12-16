# Sequence File Formats

**FASTA** stores a name line starting with `>` and the sequence below it, often wrapped at 60 or
80 characters.

```
>toy_1 random sequence A
ATGCGTACGTTAGCCGATCG
```

**FASTQ** adds a quality line (one character per base) and is what sequencing machines produce.
**GenBank** files add annotations (features, references). Here we read and write FASTA with
`bioseq.fasta.read` and `bioseq.fasta.write`.
