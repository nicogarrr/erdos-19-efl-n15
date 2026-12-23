# Erdős #19: one quintet, profile (5,4,4,4,0)

[Proof](f1_54440_proof.md) · [Replay notes](README-54440.md) · [Full receipt](f1_54440_receipt.txt)

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(5,4,4,4,0)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction. This claim requires the fifth row to be empty and does not include a singleton row.

The independent full replay matched the nine receipt lines byte for byte: 4,919 exterior cores, 54,418 initial groups of five marks, 28,384 representatives, 164,073,726 pair steps and 41 exact calls, with zero failures. The first two group counts are after the necessary mark-count filter. A pair step tests two groups of four before adding a third; none of these counters counts complete spaces. The negative run omitting the supplement recorded 330,274 uncovered cases across the nine intervals, not counterexamples.

For replay, follow the [43200 appendix](../n15-f1-heavy-43200/SCOPE.md) to build `bank-43200-v2.txt` in a scratch directory. Copy the six files listed in [the manifest](SHA256SUMS-54440), plus the manifest, there. Use the same catalogue, Python module and exterior automorphisms, and follow the [proof's replay commands](f1_54440_proof.md). The 25,610 new variants produce a final bank with SHA-256 `049bee4c6e194a788139052ca264cedde2b30a76d76342d4792e0dfcf9c97165`.
