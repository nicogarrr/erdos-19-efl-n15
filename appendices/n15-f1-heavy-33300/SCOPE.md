# Erdős #19: one quintet, profile (3,3,3,0,0)

[Proof](f1_33300_proof.md) · [Replay notes](README-33300.md) · [Full receipt](f1_33300_receipt.txt)

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(3,3,3,0,0)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet have no further restriction. There are no singleton rows in this claim.

The independent full replay matched all four receipt lines byte for byte: 4,919 exterior cores, 278,109,747 initial pairs, 144,468,137 representatives, 1,365 exact calls and zero failures. These are not counts of complete spaces. The auditor checked the 9,176 new witnesses across 1,282 cores, all 195,407 final variants, and 3,466 automorphisms. At core 27 the older bank leaves two uncovered cases; the final bank leaves one if exact verification is also disabled, and none with exact verification enabled. An uncovered case in a control is not a counterexample.

To replay, build `bank-33210.txt` according to the [33210 appendix](../n15-f1-heavy-33210/SCOPE.md), which links the earlier stages. Copy the six files listed in [the manifest](SHA256SUMS-33300), plus the manifest, into that same scratch directory. Follow the [proof's replay commands](f1_33300_proof.md). The final bank has SHA-256 `e2ca427ca9b76849870191c88c5493631077e6b682942796f5b163ac84601807`.
