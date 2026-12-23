# m79 weak-cut results: two certified slices

Let m79 mean the 15-point system with 13 ternary lines, no larger lines, and 66 genuine pairs. Let z count the points in no ternary line and d be maximum ternary degree. These folders establish the existence of a 7|8 cut with at most one AAW ternary line in two domains:

| Domain | Proof | Replay |
| --- | --- | --- |
| d = 7, necessarily z = 0 | Unsatisfiability of the adversarial weak-cut formula, with pencil and lex normalization | [CNF, RUP certificate and generator](weak-cut-d7/README.md) |
| z ≥ 3, necessarily z ∈ {3,4,5} | Shadow graph degree counting | [Analytic proof](weak-cut-z-ge-3/README.md) |

The d = 7 CNF was separately reconstructed clause by clause and checked against an independently verified proof trace. This is independent reconstruction of the same CNF, not two different SAT encodings. For both rows the conclusion implies that the AAW lines are pairwise disjoint. It does **not** establish the union of signed colouring predicates, the existence of a signed certified cut, or a result for any domain outside these two rows. Other work on the remaining domains is not assessed by this package.
