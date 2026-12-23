# Erdős #19: one quintet, profile (4,3,2,0,0)

[Proof](f1_43200_proof.md) · [Replay notes](README-43200.md) · [Full receipt](f1_43200_receipt.txt) · [Two repaired cores](f1_43200_replayed_cores.txt)

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. If the counts of other lines of size at least three through its five points are a permutation of `(4,3,2,0,0)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction. This claim has no singleton rows.

The independent full replay matched all four receipt lines byte for byte: 4,919 exterior cores, 324,132,626 initial pairs of rows of sizes four and three, 134,950,113 representatives of those pairs, 299 exact calls and zero failures. These are not counts of complete spaces. Each of cores 1581 and 4317 has one uncovered case with the intermediate bank and none with the final bank. Those gaps were missing witnesses, not counterexamples. The auditor directly checked all 198,967 bank variants, including the 3,496 and 64 new variants, and separately checked the 299 witnesses from the exact search.

For a replay, follow the [33300 appendix](../n15-f1-heavy-33300/SCOPE.md) to build `bank-33300.txt` in a scratch directory. Copy the nine files listed in [the manifest](SHA256SUMS-43200), plus the manifest, into that same directory, then follow the [proof's replay commands](f1_43200_proof.md). The final bank has SHA-256 `04174db9d39800d6c37707c03f38ca2570bdef04bfb843b587ea831f97807fbe`.
