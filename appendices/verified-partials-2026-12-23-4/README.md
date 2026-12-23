# Verified partial research update 4 — 23 December 2026

Nicolás Iglesias García; AI-assisted research, implementation and independent checking. This deposit records separate verified partial results, not a resolution of m79, order 15, universal EFL or all of F2.

## All pure quadruple spaces on 15 points
[Proof and source](pure-quads/PROOF.md). Every space on 15 points with all long lines quadruples is 15-line-colourable. The Q=0 case is the cyclic midpoint colouring; Q≤15 follows from the point incidence bound four. The complete finite enumeration produces 47,761 representatives in Q=1..15, all with positive proper colourings. The independent literal checker verified 5,014,905 pair owners and point colour incidences. The canonicalization via type-aware refinement, individualization and twin pruning was independently audited; the overlap Q8 is checked as an exact set against the separate L8 enumeration (3,679 on each side, zero set differences). A fresh full replay reproduced both raw input and witness-stream SHA-256 digests exactly, as specified by REGENERATED-SHA256SUMS. Prior overlapping subfamily results are not additive new register credit.

## Exactly eight long lines, maximum four, six to eight quadruples
[Proof and source](l8-dense/PROOF.md). Exact scope: eight long lines, Q=6,7,8 quadruples and remaining triples, support 11..15. 312,237 representatives, 312,237 positive, 32,784,885 pair owners verified. Fresh full replay reproduced both stream digests exactly. No claim for lower Q or other mixed profiles. Support≤10 is covered separately by the known small-support theorem; the new finite computation does not count that range. Q8 overlaps the pure-quad result.

## Dense pure triples t=31, extending the previous t=32–35 result
[Proof](analytic-t31/PURE-DENSE-T31.md) and [independent audit](analytic-t31/PURE-DENSE-T31-AUDIT.md). This is a hybrid argument for every pair-linear 31-triple pack on 15 points completed by uncovered pairs. It uses the previously established dense matching lemmas, degree/list reductions and Alon's Combinatorial Nullstellensatz. The finite marked leave-core enumeration and exact signed polynomial coefficient verification cover 44 ordinary cores and 36 one-centre cores; all 44 and 34 respectively have nonzero coefficients; the other two one-centre cases have explicit geometric Hall arguments. A separate computation with a different variable order and memoized exponent-vector recursion reproduced all 78 nonzero signed coefficients. The deterministic verifier log was byte-identical on independent replay. This is not a full geometry census or a proof for t≤30, mixed spaces or general EFL.

## F2 disjoint root, 19 transversals, R=4–10: source and receipts
Exactly two disjoint quintets, no other line size≥5, 19 transversal triples, R genuine exterior-to-anchor pairs. Source and logs are packaged in f2-r4-r10/; each ZIP contains its own manifest. The computations use a literal 105-pair/range/incidence checker for every positive completion and independent grid/torso count algorithms. The results are:

| R | positive completions checked | enumeration unit |
|---:|---:|---|
| 4 | 52,385,040 | original normalized grids and torsos |
| 5 | 15,970,176 | original normalized grids and torsos |
| 6 | 7,217,604 | lex-condition reduced grids and torsos |
| 7 | 434,797 | lex-condition reduced grids and torsos |
| 8 | 34,739,759 | lex-condition reduced grids and torsos |
| 9 | 1,618,168 | lex-condition reduced grids and torsos |
| 10 | 73,174,992 | lex-condition reduced grids and torsos |

All are positive, with zero unresolved or negative cases. For R6–R10 the subgroup exchanges points with identical incidence in every individual elevated line. The proof in the combined ZIP shows each orbit has a representative meeting the lex conditions; all such selected geometries and compatible torsos have been coloured. The much larger raw denominators are separately recorded, **not** counted as individually checked colourings. Neither the reduced nor the raw units are counts of globally nonisomorphic linear spaces. Independent row-count verification agrees on all 48 outer representatives in R6–R10. R4/R5 independent row-count checks also reproduce the positive grid/torso counts. Further independent review of the reduction and combined scope is ongoing; no claim to have resolved all disjoint m19, secant F2, or EFL is made here.

## Integrity
`sha256sum -c SHA256SUMS` from this directory. Individual package manifests and regeneration instructions are provided. Raw witness streams are regenerated from source rather than duplicated on GitHub. All scope statements govern interpretation of the results and their priority record; there is no assertion of external peer review or priority over unspecified independent research.
