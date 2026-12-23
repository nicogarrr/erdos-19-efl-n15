# Erdős #19: one quintet, profile (5,4,4,2,0)

[Proof](f1_54420_proof.md) · [Bank reconstruction and replay notes](README-54420-cadena.md) · [Full receipt](f1_54420_receipt.txt)

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(5,4,4,2,0)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction. The fifth row must be empty, so no singleton row is covered here.

The independent full replay matched all seven receipt lines byte for byte: 4,919 exterior cores, 54,427 initial groups of five marks, 28,388 representatives, 164,073,730 visited pairs of four-mark groups, 28 exact calls and zero failures. These are not counts of complete spaces. With the smaller bank, 39 cases in 31 cores were uncovered. The audit separately checked complete proper colourings for all 39. They were missing witnesses, not counterexamples. It also checked all 258,697 variants of the final bank and all 28 exact witnesses.

For a replay, follow the [54440 appendix](../n15-f1-heavy-54440/SCOPE.md) to build `bank-54440.txt` in a scratch directory. Copy the eleven files listed in [the manifest](SHA256SUMS-54420), plus the manifest, there. Run the [bank reconstruction](README-54420-cadena.md) with the same catalogue, Python module and automorphisms, then the enumerator in the [proof](f1_54420_proof.md). The two 5443 supplements supply exterior witnesses only; this appendix does not claim the 5443 profile or use its enumerator. The final 54420 bank has SHA-256 `42b624f14f9c667c9a044ff366d5e5172b4ef074d20643fdc7a53ab4b6c39566`.
