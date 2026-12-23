# Erdős #19: one quintet, profile (5,2,2) with up to two singleton rows

[Proof](PROOF.md) · [Replay instructions](README.md) · [Positive receipt](receipt-positive.txt) · [Negative receipt](receipt-negative.txt)

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(5,2,2,0,0)`, `(5,2,2,1,0)` or `(5,2,2,1,1)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet have no further restriction. This covers only these three profiles.

The independent full replay reproduced the positive receipt and per-core trace byte for byte: 4,919 exterior cores, 54,428 initial groups of five marks, 28,389 representatives and zero failures. The `PAIRS` field counts the initial groups, not pairs or complete spaces. A second enumerator reproduced both counts for all 4,919 cores. The 47 uncovered cases without the final supplement are missing witnesses with the smaller bank, not counterexamples. All 47 disappear with the final bank; the independent audit compared both banks on the 24 modified cores.

The kit includes the full 5544 starting appendix, with its own manifest. The positive and negative modes both validate the witness-bank rebuild; the negative mode then deliberately runs the profile using the older, smaller bank. The 27 additional records produce the final bank with SHA-256 `53a47edd17b92a3612076a05f2b1f901ed0fae3ddd7157bc8357f9370725c3d3`. The auditor separately checked all 153,534 final variants, including valid assignments for the exterior quadruples.
