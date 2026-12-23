# Erdős #19: one quintet, three rows of four with up to two singleton rows

[Proof](PROOF.md) · [Replay instructions](README.md) · [Positive receipt](receipt-positive.txt) · [Directed negative controls](receipt-fixtures.txt)

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(4,4,4,0,0)`, `(4,4,4,1,0)` or `(4,4,4,1,1)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction. No other profiles are claimed.

The independent full replay used a fixed bank, without adaptive witness generation, and reproduced the per-core trace byte for byte. The 4,919 exterior cores yielded 103,842,555 initial pairs of groups, 31,408,699 pair representatives and zero failures. A separate enumerator reproduced both counts in every core. The verifier also counts triples of groups, maximal requests and exact calls; none of these is a count of complete spaces.

The kit checks all 43 directed fixtures against both banks. The earlier bank covers none of those fixtures, and the final bank covers all 43. A separate control on `[4900,4919)` finds 21 uncovered requests with the old bank, all in core 4916; the final bank covers them. A second solver verified all 64 cases across the two sets of controls using a direct residual-flow check. These are directed controls, not a whole-domain negative count or counterexamples.

The included 522 ancestor contains the 5544 start. The manifest and replay script validate the dependency chain. The additional 35,292 records on 3,732 cores produce the final bank with SHA-256 `764c16fd3b254f637e26086ea2e920866a3267e270fd3fc773deec0bd75b272d`; the independent audit separately validated all 188,826 final variants.
