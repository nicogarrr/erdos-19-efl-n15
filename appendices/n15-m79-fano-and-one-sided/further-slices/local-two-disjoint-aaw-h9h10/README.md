# Pure m79: local 15-colourings with exactly two disjoint AAW triples

Let a 15-point finite linear space have 13 triples and no larger line. Fix a 7|8 cut `A|W` with exactly two triples that meet `A` in two points and `W` in one. Suppose these two AAW triples are disjoint as sets. Let `h` count the AWW triples, and `k` be their row excess, the sum over `a` in `A` of `max(0,h_a−1)`. If `(h,k)` is `(9,2)` or `(10,3)`, the space admits a proper 15-line-colouring. This includes cases failing the initial local A-side degree filter `D`.

This is a local theorem for a given cut. It does not assert that a qualifying cut exists, that intersecting AAW triples can be handled, or that a whole m79 key is closed. The finite A-side tables count row templates and hue patterns, not complete 15-point spaces. The W-side construction and the final matching steps are mathematical.

## Proof and replay

The [consolidated package](m79-local-b-consolidated-v1.zip) preserves the exact checked files, SHA-256 `b892fed7ed9380afe0a66b7c0729e5d235745e34da3e8da88adb3b805b31f4a8`. Check `SHA256SUMS` after extraction. The joint proof and h10 sources are in the inner `m79-local-r2-h9h10-v1.zip`, with the h9 A and W proof components and their independent checks in the two companion archives.

**h9 archive identity.** The joint proof cites SHA-256 beginning `8c38dfee` for the original A/W container. The actual A-universal D-true component has SHA-256 `9c07c916eedcb692d4835afac0e6a859b8962f13d94879c14a4fdd2c3e84e6de`. It is byte-identical in that original container and in the consolidated package, where it is nested in the companion archive of SHA-256 `83c1c817f684709f4c67eb8aa26eea8e743891cbfc591d8e0d0a406c032f47bd` at `erdos19-h9k2-independent/direct-control/a-universal-compact.zip`. These are hashes at different levels, not alternative A witnesses.

| A-side replay | Orbits | Labelled templates | Verified literal colourings |
| --- | ---: | ---: | ---: |
| h9/k2, universal component | 191 | 42,495 | 2,310,192 |
| h9/k2, separate D-false check | 7 | 2,025 | 21,476 |
| h10/k3, restricted product | 82 | 4,875 | 4,370,875 |

The separate h9 D-false check is a cross-check of the same local band, not a third theorem. The h10 proof uses the ninth-hue absorption step in the exceptional `4111111` profile before forming the final matching.
