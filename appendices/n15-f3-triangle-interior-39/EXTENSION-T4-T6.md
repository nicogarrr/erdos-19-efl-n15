# Extension package: four, five and six private triples

The separate reviewer replayed all four extension checks and confirmed this argument after one correction: multi-exterior long lines include those with **at least two** exterior points, even if all three occur on the line. The [corrected full audit proof](f3-T0-through-T6-proof-audit.md) records the first route. A [second proof](f3_T0_T6_proof-es.md) and its [combined verifier](f3_T0_T6_verify.py) avoid recolouring any exterior-interior line in an anchor: two disjoint lines share a reserved non-anchor colour to enlarge the chosen private triple's list. Both routes use the conditional 39-orbit interior method. The separate [late-star note](late-star-capsule-es.md) is not a premise of either proof.

## Exact claim of this package

Use the three-quintet triangle geometry, and the same `T` and `e` as the [main appendix](README.md). A proper 15-line-colouring exists for `4 <= T <= 6` and any admissible `e`. The following proof gives the additional argument for this band; the underlying finite checks only enumerate private systems and restrictions on the anchor matching, not exterior configurations.

## Lists on private triples

First colour every line that meets both the exterior and the interior with the twelve non-anchor colours, as in the main appendix. Lines wholly exterior can remain temporarily uncoloured: forbidding their anchor colours in this stage was never needed. Each private triple now has at least three non-anchor colours available. Its forbidden colours arise only on exterior lines through its three points, with at most three incidences per point.

The script `audit-f3-private-triples-at.py` constructs the private-triple conflict graph for each orbit and expands its graph-colouring polynomial with exact integer coefficients. All exponents at most two suffice on 7 of 8 orbits at `T=4`, 7 of 9 at `T=5`, and 6 of 7 at `T=6`. Each of the four exceptions has one four-clique, a Pasch configuration. A nonzero monomial exists in each exception when the exponent cap is raised from two to three on **any one** of the four triples in that Pasch. The same coefficient-to-list-colouring argument as in the main appendix therefore only needs one of those four lists to reach size four.

## One anchor-coloured exterior line when needed

If a chosen Pasch triple does not already have a four-colour list, its three points collectively see nine distinct non-anchor colours on exterior lines. In particular each point sees three distinct lines, one through each exterior point. Fix a point `v` of this triple. Each of its three exterior lines uses exactly one exterior point. At most one of these lines is a triple with the compatible intersection `j_i`, by pair uniqueness. At most one is a quadruple: the two Pasch triples through `v` spend four of the six cross-group private contacts, and each quadruple would spend two of the remaining contacts. Thus at least one exterior line at `v` is a pair, or is a triple with a private point in another group. The Pasch has exactly two points per private group: if three of its four triples concur, a fourth cannot meet them separately in only two other groups, and cannot concur with them by the three-incidence cap. Thus each triple uses its three distinct intersections and each of the four incidences in a given group is used in one of two intersection pairs. Between two groups the four Pasch triples use all four cross-pairs among their selected points. In the second case the other point is therefore outside these six points. Choose one such line and recolour it with an anchor colour it does not meet: an anchor different from the group of `v` for a pair, and the third group's anchor for a triple. A pair involving an intersection is impossible here because the line already has the exterior point and `v`. The freed non-anchor colour was blocked at exactly one of the nine incidences for the chosen private triple, so its list grows. No non-anchor list decreases. Colour all private triples by the verified polynomial certificate.

The lines confined to the exterior can now use distinct anchor colours. If there are at most two such lines, the two anchor colours not on the recoloured exterior line suffice. If there are three, they are exactly the three exterior pairs; use the recoloured line's anchor colour on the exterior pair opposite its centre and the other two colours on the other pairs. In all cases there is no conflict with interior lines or the recoloured line.

## Remaining interior pairs

When an anchor colour was used on the chosen exterior line, the one corresponding cross-group matching must omit edges incident to `v` and, for a triple, incident to its second private point. All other matchings work as before. No non-anchor list shrinks, and the universal residual graph includes all potential interior pairs before exterior deletions. In the exceptional orbit, we can label the Pasch as `(000),(011),(101),(110)`; its two private points in each group have labels 0 and 1. Matchings are checked for each allowed choice of the Pasch point and anchor, alone or with the unused private point of the other eligible group. For `T=4` the script checks 12 single-endpoint and 12 double-endpoint restrictions. For `T=5`, it checks all seven labelled compatible additions to the displayed Pasch, times the 24 restrictions. For `T=6`, it checks all twelve labelled compatible two-triple additions, times the 24 restrictions. Every residual graph has a greedy elimination. If no anchor was used on an exterior line touching the interior, the original 39-orbit certificate already applies. This proves the stated extension.

## Replay

```sh
sha256sum -c SHA256SUMS
python3 -I audit-f3-private-triples-at.py
python3 -I audit-f3-pasch-anchor.py
python3 -I audit-f3-pasch-t5-anchor.py
python3 -I audit-f3-pasch-t6-anchor.py
python3 -I f3_T0_T6_verify.py
```

The corrected audit proof and the second proof agree on every exterior count for `T<=6`. The coverage map in the audit proof combines this with the earlier public `T=7,8,9` ranges. Keep the recognition of those older computed bands separate from this new proof. In particular, this extension does not enumerate the exterior configurations for `T=7,8,9` or independently reproduce their colour witnesses.
