# Erdős #19: one quintet, profile (3,3,2,0,0)

[Proof](f1_33200_proof.md) · [Replay notes](README-33200.md) · [Full receipt](f1_33200_receipt.txt)

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the five counts are a permutation of `(3,3,2,0,0)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet have no further restriction. The two remaining rows are empty; no singleton rows are covered.

The independent full replay matched all four receipt lines byte for byte: 4,919 exterior cores, 278,109,747 initial pairs, 144,468,137 representatives of those pairs, 1,132 exact calls and zero failures. These are not counts of complete spaces. The audit added and checked 2,548 new variants, directly checked all 186,199 variants of the final bank, and separately verified the 1,132 witnesses from the exact search. The coverage certificate and all 3,466 exterior automorphisms were also rechecked.

## Build and replay

Start with the [32210 appendix](../n15-f1-heavy-32210/README.md) in a scratch directory and follow its README until it builds `bank-32210.txt`. The 32210 profile replay itself is not required. Copy the seven files named below from this directory into that scratch directory; they do not replace any 32210 files.

```text
README-33200.md
SHA256SUMS-33200
f1_33200.cpp
f1_33200_extra_v1.json
f1_33200_proof.md
f1_33200_receipt.txt
f1_verify_33200_extra_v1.py
```

Run the instructions in [README-33200.md](README-33200.md) there. They check the manifest and starting bank before building the new one, with SHA-256 `15935de577b63be3e040ab04ee0fe53773a9940381006709b736ff52fc58a466`. The underlying 523 v2 bank is an input pinned by hash in the 32210 appendix.
