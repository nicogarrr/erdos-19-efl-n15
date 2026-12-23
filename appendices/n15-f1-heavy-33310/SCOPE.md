# Erdős #19: one quintet, profile (3,3,3,1,0)

[Proof](f1_33310_proof.md) · [Replay notes](README-33310.md) · [Full receipt](f1_33310_receipt.txt)

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(3,3,3,1,0)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet have no further restriction. This claim has exactly one singleton row and one empty row.

The independent full replay reproduced all 15 receipt lines byte for byte: 4,919 exterior cores, 278,109,723 initial pairs, 144,468,133 representatives, 21,144 exact calls and zero failures. The counters do not count complete spaces. The orbit-key reduction keeps tied keys; the audit specifically checked core 0, where every eligible triple group has the same key.

For a replay, use the [33300 appendix](../n15-f1-heavy-33300/SCOPE.md) to build `bank-33300.txt` in a scratch directory. Its SHA-256 is `e2ca427ca9b76849870191c88c5493631077e6b682942796f5b163ac84601807`. Use the automorphism file and C++ include taken from the [32210 appendix](../n15-f1-heavy-32210/README.md). Copy this appendix's README, manifest, enumerator, proof and receipt into the same directory, then follow the [proof's replay commands](f1_33310_proof.md). This profile adds no new witness variants.
