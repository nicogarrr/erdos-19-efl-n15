# Erdős #19: one quintet, profile (3,3,2,1,0)

[Proof](f1_33210_proof.md) · [Replay notes](README-33210.md) · [Full receipt](f1_33210_receipt.txt) · [Control at core 683](f1_33210_replayed_core.txt)

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(3,3,2,1,0)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet have no further restriction. This claim includes exactly one singleton row, not two.

The independent full replay matched all eleven receipt lines byte for byte: 4,919 exterior cores, 278,109,747 initial pairs, 144,468,137 representatives, 86,111 exact calls and zero failures. These are replay counts, not counts of complete spaces. The auditor directly checked all 186,231 variants in the final bank and separately verified all 86,111 witnesses from the exact search. The old bank leaves one uncovered case at core 683, which disappears with the 32 new variants; it is not a counterexample.

To replay, follow the [32210 appendix](../n15-f1-heavy-32210/README.md) and the [33200 appendix](../n15-f1-heavy-33200/SCOPE.md) to build `bank-33200.txt` in a scratch directory. Copy the seven files listed in [the manifest](SHA256SUMS-33210), plus the manifest, into that same directory, where they do not replace any existing files. Follow the [proof's replay commands](f1_33210_proof.md). The final bank has SHA-256 `3db3246c0b1bfbb47349bd69e0a44305df728e8f9958afe4b9942b3b1c482c9e`.
