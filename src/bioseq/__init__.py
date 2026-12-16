"""bioseq: small, readable sequence-analysis helpers for learning."""
from .alignment import Alignment, identity, needleman_wunsch, smith_waterman
from .composition import base_counts, gc_content, gc_skew, kmer_counts, sliding_gc
from .distance import edit_distance, hamming, p_distance
from .fasta import Record, read, write
from .motifs import approximate_matches, find_all, most_frequent_kmers
from .phylo import upgma
from .transforms import complement, reverse_complement, transcribe

__all__ = [
    "Alignment", "Record", "approximate_matches", "base_counts", "complement", "edit_distance",
    "find_all", "gc_content", "gc_skew", "hamming", "identity", "kmer_counts",
    "most_frequent_kmers", "needleman_wunsch", "p_distance", "read", "reverse_complement",
    "sliding_gc", "smith_waterman", "transcribe", "upgma", "write",
]
__version__ = "0.1.0"
