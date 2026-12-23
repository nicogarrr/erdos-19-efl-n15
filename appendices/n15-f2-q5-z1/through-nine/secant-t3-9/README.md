# Q=5, z=1, exactly two secant quintets, T=3..9

Seven v31 profiles listed in `coverage-v31.tsv`, each 15-colourable conditional on realizability. This package is private for audit. Disjoint anchors are already covered by the signed Q5/z1 disjoint package. T=0..2 have their own exact witness package; their counts are included here only as cross-checks, not additional claims. T=10 and T=11 are outside this package.

## Exact domain

Label the shared point x=13, the sole point outside all long lines y=14, four private points on each anchor A=0..3 and B=4..7, and the active exterior U=8..12. Each quadrilateral is ABUU, three U lifted to a private point or x, or pure U4. Choose mutually pair-disjoint traces and retain the least projected data under the 120 permutations of U. For each side, give private points labels in first-use order and require that no pair repeats among the long lines. Different full geometries can still be present due to stabilizers; this only gives excess coverage. The base exporter compares the entire domain produced by the two earlier verified Python generators. Their first-use labels are logical encodings rather than a requirement on the original geometry. There are precisely 248 resulting bases (11/119/118 by number of ABUU quadrilaterals). `q5-z1-bases.tsv` gives base ID, number of ABUU quadrilaterals, then five point masks in base order.

Any triple must be a three-element subset of the 14 points other than y, with all three pairs free after the two anchors and five quadrilaterals. Two candidate triples can be simultaneously used exactly when their pair sets are disjoint. In `paint` mode the C++ program lists every T-clique of this compatibility graph by taking the least remaining candidate and intersecting the suffix with its neighbourhood. All unoccupied pairs then become genuine two-point lines. Every computed colouring is checked locally: at most 15 colours, disjoint point sets within each colour, and exactly one covering line for each of the 105 pairs. If the constructor or any check fails, execution fails. No standard graph library or external solver is needed.

As an independent traversal of each supplied base, mode `count` partitions the candidates by transversality and enumerates first the nontransversal family, then compatible transversals, by testing occupied pairs directly. Its counts match `paint` byte for byte for all bases, tabulated also by number of nontransversal triples. This matches counts from the two C++ traversals, not a bytewise set comparison between two stored censuses. Full traversal and per-witness validity apply regardless of the count cross-check. Witnesses for T=3..9 are reconstructed and verified in memory during `paint`; the package contains replay receipts, not the huge list of colourings.

## Replay

Use Python 3 and a C++17 compiler supporting unsigned 128-bit integers (GCC or Clang). Do not disable assertions. From this directory:

```sh
set -e
sha256sum -c SHA256SUMS
python3 q5-z1-make-bases.py > bases-local.tsv
cmp bases-local.tsv q5-z1-bases.tsv
g++ -std=c++17 -O3 q5-z1-replay.cpp -o q5-mid
for t in 3 4 5 6 7 8 9; do
  ./q5-mid q5-z1-bases.tsv "$t" 0 248 count > count.txt
  ./q5-mid q5-z1-bases.tsv "$t" 0 248 paint > paint.txt
  cmp paint.txt count.txt
  cmp paint.txt "receipts/t$t.txt"
done
```

`0 248` may be partitioned into contiguous ranges over base IDs (inclusive start, exclusive end); concatenate results by ascending base ID. To avoid a combined time limit, replay each T separately. The output columns are base ID, u, total, then counts for 0 through 9 nontransversal triples. The separate receipts for T=0..2 match the previously delivered constructive Python witness totals.

| T | u=3 | u=4 | u=5 | sum |
|---:|---:|---:|---:|---:|
| 3 | 19044 | 275981 | 297106 | 592131 |
| 4 | 66162 | 1041031 | 1130150 | 2237343 |
| 5 | 140540 | 2412219 | 2600364 | 5153123 |
| 6 | 182806 | 3481600 | 3651652 | 7316058 |
| 7 | 142020 | 3105151 | 3077228 | 6324399 |
| 8 | 62593 | 1666702 | 1489222 | 3218517 |
| 9 | 14415 | 514385 | 383760 | 912560 |

Total new signatures in this package: 25,754,131. Counts are reduced signatures, not isomorphism classes.
