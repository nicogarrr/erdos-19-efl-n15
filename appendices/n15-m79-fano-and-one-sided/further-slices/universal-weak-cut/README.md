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
| `z=0`, `d=3` | 1 | External [canonical census and literal cut check](../weak-cut-z0-d3/README.md): 17,512,121 classes, 64 shards, plus the [third execution and separate receipt comparison](../../../n15-independent-replay-follow-up/README.md). Exhaustiveness still relies on canonical generation by `genbg`. |

The [complete written analytic appendix](analytic-proof.md) gives the pencil coefficients, case inequalities and shadow-graph argument. Its SHA-256 is `d4560f0f280f42fc5ad12f30b2afdec5b07ba08c4b908230b5451b4532fc8ad2`.

The [Lean source and build notes](lean/checks/weak-cut.md) prove the weak bound in every band except `z=0,d=3`. The assembly theorem `weakUniversal_of_z_zero_d_three` takes that exact residual theorem as an explicit argument. It does not add an axiom for the external census. The combined proof uses the external census for the argument, so the universal statement is not presented as an unconditional Lean theorem here. The [build and axiom receipt](lean/AXIOMS.txt) lists only `propext`, `Classical.choice` and `Quot.sound` for the formalized theorems.

Separate stronger certificates include [SAT/RUP at z=0,d=7](../weak-cut/weak-cut-d7/README.md) and the [certifying-cut census at z=1,d=6](../z1-all-d6-certifying-cut/README.md), the latter covering 6,077,829 marked representatives. Neither is needed for the weak bound in those bands. The earlier [z=2,d=3 census](../weak-cut-z2-d3/README.md) is complementary evidence, not required by the analytic argument.

The analytic `z=2` Markdown has SHA-256 `fd1f7197d03f5ab17de3b5401e4b779bc0b767921ac94c6181d734690069da99`. The cumulative Lean source bundle has SHA-256 `6b81a81365e0cb53fd4e2134053ae9c1c5b1dd3e04862b35b54fd8bb2da13b34` and source commit `c142a4c265b5cff6681f7b04564a22bb035b5197`.
