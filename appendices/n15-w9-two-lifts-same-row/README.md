# A unique sextet with two lifts in one row

Let the space have 15 points, one sextet A, and all other lines of size at most four. A lift is a line of size at least three meeting A and its nine-point complement; its row is the point where it meets A.

| Hypothesis | Result | Evidence |
| --- | --- | --- |
| Exactly two lifts, both in the same row | Proper line colouring with at most 15 colours, with no restriction on the exterior torso | [Analytic proof](base/PROOF.md) |
| One row with exactly two lifts and r other rows with one lift each, all remaining rows empty | The same conclusion if r ≤ 2, or if r ≤ 5 and t + 2q ≥ 7, where t and q count triples and quadruples in the projected exterior torso | [Extension r1](extension/EXTENSION.md) |

The first result is contained in the second at r = 0 and is given separately because its proof does not use a smaller-order EFL result. The extension uses the known order-nine result in its dense band. The extension does not cover r ≥ 3 with t + 2q ≤ 6, two rows with two or more lifts each, or a row with three or more lifts. This appendix does not claim the case with two lifts in distinct rows or award arithmetic-key credit to a geometric predicate by itself.

The scripts check numerical inequalities only. They do not enumerate geometries or prove realization. From this directory:

```sh
(cd base && sha256sum -c SHA256SUMS && python3 -I check-arithmetic.py | diff -u receipt.txt -)
(cd extension && sha256sum -c SHA256SUMS && python3 -I check.py | diff -u receipt.txt -)
```

Original reviewed archive SHA-256 values:

- Base: `b830d6d5e5020f2ff0955214281662be2fee186a782173e84fd069416a61ef95`
- Extension r1: `1e0415c27afb9c4f2d6f91186556490904170b6c96e9be989761eedae1e095d1`
