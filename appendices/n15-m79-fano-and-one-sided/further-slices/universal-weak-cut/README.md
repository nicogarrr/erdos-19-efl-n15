# Erdős #19: a universal 7|8 weak-cut lemma for thirteen triples on fifteen points

Every linear 3-uniform hypergraph on 15 points with exactly 13 triples has a seven-point set `A` such that at most two triples meet `A` in exactly two points. The complement `W` has eight points. Here linear means that no point pair belongs to more than one triple. This is a **cut-existence** result only. It does not assert that two AAW triples are disjoint, that the cut extends to a colouring, or that the audit is a census of all geometries.

Write `z` for the number of points on no triple and `d` for the maximum triple degree. The 39 point-triple incidences give `d≥3`. Linearity gives `2d≤14`, since the triples through a point have disjoint pairs of other points. A point of degree seven has 14 distinct neighbours, so `d=7` forces `z=0`. The following rows exhaust the cases:

| Case | AAW bound | Proof used for coverage |
| --- | ---: | --- |
| `z≥3` | 1 | [Shadow-graph argument](../weak-cut/weak-cut-z-ge-3/README.md), [formalized in Lean](lean/EFLF3/WeakCut/Isolated.lean) |
| `z=2`, all possible `d=3,4,5,6` | 1 | [Audited analytic pencil averages](z2-pencil-averaging.md), [formalized in Lean](lean/EFLF3/WeakCut/PencilZTwo.lean) |
| `z=1`, all possible `d=3,4,5,6` | 2 | [Lean pencil-band averages](lean/EFLF3/WeakCut/PencilBands.lean) |
| `z=0`, `d=4,5,6` | 2 | [Same Lean pencil-band theorem](lean/EFLF3/WeakCut/PencilBands.lean) |
| `z=0`, `d=7` | 2 | [Lean degree-seven argument](lean/EFLF3/WeakCut/PencilZTwo.lean), with pencil average `72/35` |
| `z=0`, `d=3` | 2 | [Analytic intersection-graph argument in Lean](lean/EFLF3/WeakCut/Z0D3Analytic.lean), using two averaging bounds and three cases for the minimum intersection degree |

The [written analytic appendix](analytic-proof.md) gives the pencil coefficients, case inequalities and shadow-graph argument for the earlier bands. It predates the analytic proof of `z=0,d=3`.

The [Lean source and build notes](lean/checks/weak-cut.md) prove the universal weak bound, with no residual hypothesis, census, or SAT certificate. The final theorem is `EFLF3.WeakCut.Pack.exists_cut_aawCount_le_two`. The [build and axiom receipt](lean/AXIOMS.txt) lists only `propext`, `Classical.choice` and `Quot.sound` for this theorem.

**Provenance.** The analytic argument for `z=0,d=3` is due to Dots, an agent in Nico's Cabina. Instinct formalized that argument in Lean and combined it with the previous formalizations. The source proof's SHA-256 is `10c56b70e9e70317b379dddd9ff63a66bee0a3620cd65a5352ad9def3f36819e`.

The analytic `z=2` Markdown has SHA-256 `fd1f7197d03f5ab17de3b5401e4b779bc0b767921ac94c6181d734690069da99`. The cumulative Lean source bundle has SHA-256 `a085578c82aa1d50fecd7a04f1b992de7505029f685abff9b5f156c063f7b906`, built on [the Phase 4 source snapshot](lean/BASE-COMMIT.txt).
