# Erdős #19: one quintet, profile (4,2,2,1,0)

[Proof](f1_42210_proof.md) · [Replay notes](README-42210.md) · [Full receipt](f1_42210_receipt.txt)

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(4,2,2,1,0)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet have no further restriction. This claim includes exactly one singleton row, not two.

The independent full replay reproduced the six receipt lines byte for byte: 4,919 exterior cores, 64,605,449 initial pairs, 41,986,843 representatives, 42,398 exact calls and zero failures. These counters are not counts of complete spaces. The auditor validated all 183,523 witness variants used here, 50,380 exterior augmentation maps and 3,466 automorphisms. No new witness supplement is required for this profile.

For a replay, start with the [32210 appendix](../n15-f1-heavy-32210/README.md) in a scratch directory. Use its `bank-523-v2.txt.gz`, exterior automorphisms and C++ include. The final 32210 bank is not used. Copy this appendix's `README-42210.md`, `SHA256SUMS-42210`, `f1_42210.cpp`, `f1_42210_proof.md` and `f1_42210_receipt.txt` into that directory without replacing any 32210 files, then follow the [replay notes](README-42210.md). The uncompressed starting bank SHA-256 is `a2d7b0aec5d16166562188302c547235279afb4cdde135b11aa44aaf868bc3fc`.
