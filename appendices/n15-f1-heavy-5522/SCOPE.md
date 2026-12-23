# Erdős #19: one quintet, profile (5,5,2,2)

[Proof](f1_5522_proof.md) · [Replay notes](README-5522.md) · [Full receipt](f1_5522_receipt.txt)

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the five counts are a permutation of `(5,5,2,2,0)` or `(5,5,2,2,1)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet have no further restriction. This covers only the stated profiles.

The independent full replay reproduced the receipt byte for byte: 4,919 exterior cores, 961,314 initial pairs of five-mark groups, 86,559 pair representatives and zero failures. These are not counts of complete spaces. Without the second supplement the control at core 676 finds one uncovered case, not a counterexample. The first supplement is retained to reproduce the audited bank exactly, although the audit also obtained full coverage without it.

## Build and replay

Start with the [5523 appendix](../n15-f1-heavy-5523/README.md) and its `bank-5523.txt` in a scratch directory. The 5523 profile replay is not required. Copy the eight files listed in this appendix's [manifest](SHA256SUMS-5522), plus the manifest itself, into that directory; none replace 5523 files. Then follow the [replay notes](README-5522.md). The two verifiers check 16 and 32 new records, and the final bank has SHA-256 `b5caf03f1874dead2ff6505ef9b3db88f3f786d8cbef6dfd89bc8b86a97c5308`.
