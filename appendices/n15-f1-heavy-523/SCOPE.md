# Erdős #19: one quintet, heavy rows (5,2,3)

[Proof](f1_523_proof.md) · [Replay notes](README-523.md) · [Full receipt](f1_523_receipt.txt)

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. If the counts of other lines of size at least three through its five points are, in some order, `(5,2,3,a,b)` with `a` and `b` each independently 0 or 1, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction.

The independent full replay matched the six receipt lines byte for byte: 4,919 exterior cores, 54,428 initial groups of five marks, 28,389 representatives and zero failures. `PAIRS` counts the initial groups, not pairs or complete spaces. With the second supplement omitted, one case at core 1509 remains uncovered. With just the first omitted, one case remains uncovered at each of 2881, 3986 and 4050. The two supplements cover all four; they were missing witnesses, not counterexamples.

For a replay, follow the [533 appendix](../n15-f1-heavy-533/SCOPE.md), with its earlier dependencies, to build `bank-533.txt` in a scratch directory. Use the same catalogue, Python verifier and automorphisms. Copy the eight files listed in [the manifest](SHA256SUMS-523), plus the manifest, into that directory, then follow the [proof's replay commands](f1_523_proof.md). The two supplements verify 96 and 32 records. The final bank has SHA-256 `a2d7b0aec5d16166562188302c547235279afb4cdde135b11aa44aaf868bc3fc`; it is byte-identical to the uncompressed bank shipped as a pinned input in the [32210 appendix](../n15-f1-heavy-32210/README.md).
