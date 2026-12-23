# Erdős #19: one quintet, profile (4,3,2,1,0)

[Proof](f1_43210_proof.md) · [Replay notes](README-43210.md) · [Full receipt](f1_43210_receipt.txt)

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(4,3,2,1,0)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet have no further restriction. This claim has exactly one singleton row and one empty row.

The independent full replay reproduced all 12 receipt lines byte for byte: 4,919 exterior cores, 324,132,620 initial pairs, 134,950,112 representatives, 16,810 exact calls and zero failures. The counters do not count complete spaces. The audit separately checked all 16,810 witnesses from the exact search. At core 4694 there are not enough eligible marks for the added singleton, accounting for the one fewer representative than in the no-singleton profile.

For a replay, use the [43200 appendix](../n15-f1-heavy-43200/SCOPE.md) to build `bank-43200-v2.txt` in a scratch directory. Its SHA-256 is `04174db9d39800d6c37707c03f38ca2570bdef04bfb843b587ea831f97807fbe`. Use the automorphism file and C++ include taken from the [32210 appendix](../n15-f1-heavy-32210/README.md). Copy this appendix's README, manifest, enumerator, proof and receipt into the same directory, then follow the [proof's replay commands](f1_43210_proof.md). This profile adds no new witness variants.
