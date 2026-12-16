# DNA and the Central Dogma

DNA is a chain of four nucleotides: **A**, **C**, **G**, **T**. Two strands pair A-T and C-G and run in
opposite directions (5'→3' and 3'→5').

| Step | What happens | In code |
| --- | --- | --- |
| Complement | each base pairs with its partner | `complement("ACGT")` |
| Reverse complement | the other strand read 5'→3' | `reverse_complement("AAACG") == "CGTTT"` |
| Transcription | DNA → RNA, T becomes U | `transcribe("ATGC") == "AUGC"` |

The central dogma: DNA → RNA → protein. This repository works only with the sequence text.
