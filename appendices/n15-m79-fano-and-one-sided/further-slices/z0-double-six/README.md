# Pure m79, z=0: two marked six-pencils and maximum triple degree six

Private candidate theorem, 23 December 2026. Every pair-linear family of thirteen triples on 15 support points, with maximum triple degree six attained at two or more points, defines a 15-line-colourable space by adding all genuine 2-lines. This is part of `079/00/13.0...`, not a whole-key result. The proof uses exhaustive literal normal forms and explicit colour witnesses. The counts are not counts of full isomorphism classes.

Choose two distinguished degree-six vertices a,b. We never require a canonical choice of roots: every eligible geometry admits such a choice, and repeats arising from a different choice of roots or template automorphisms are harmless.

## Exhaustive marked normal forms

If no triple contains both roots, their twelve triples correspond to two edge-disjoint matchings of size six (distinguish their colours) on the 13 other points. The union has 12 edges, degree at most two, and alternating paths/cycles, so the number of path components, counting isolated vertices as paths of order one, is 13−12=1. There are six edges of each colour; the unique path has equally many of both colours and therefore odd order. Its endpoints fix a first edge of red when the order exceeds one. All cycles have even order at least four. The possible odd path orders and partitions of the remainder into even cycle lengths produce exactly 11 templates. The one remaining triple avoids both roots, uses no already owned pair, and covers the isolated vertex if there is one; these constraints are sufficient to give full support.

If the roots share a triple, label its third point c. The other ten pencil triples correspond to two distinct edge-disjoint matchings each of size five on the 12 points outside `{a,b,c}`; no remaining pencil contains c by pair-linearity. Their ten edges give exactly two path components. Equal total colour counts force either two balanced odd-order paths, which may include an isolated vertex, or one even-order path with one extra red edge and another even-order path with one extra blue edge. The remaining components are even cycles of order at least four. Sorting the balanced path lengths and cycle lengths, or ordering the unbalanced paths by the colour of their excess, yields 23 templates. The other two triples avoid a,b, avoid every pair already occupied, share at most one point, and cover every isolated vertex in the path/cycle template. They can include c, which already belongs to the common triple. These conditions are necessary and sufficient. Vertices other than a,b have at most two original pencil incidences, then at most two extra incidences, so the stipulated maximum degree six is automatic for this normal form.

In each branch the coloured path and cycle types determine the paired matching graph up to a colour-preserving permutation of its points. Fix a consecutive label set for each chosen component. Transporting the remaining triple(s) yields a row of the finite template domain, since the generator tries each admissible literal triple or pair thereof on those labels. There are 1,371 marked literal forms in the disjoint branch and 284,544 in the shared branch. The independent checker rebuilds the template counts from both path length and colour edge totals, reconstructs the root lines using separate per-colour endpoint formulas, checks all literal additions, and rejects repeats within each template. Equality with the independent admissible-addition counts proves exhaustive coverage of the literal normal forms.

## Verified colouring

Each witness gives seven occupied colours on thirteen triples, six pairs of disjoint triples and one singleton. It inserts a disjoint matching of genuine pairs into each of those occupied colours, with no pair replay across colours. The independent checker reconstructs all 105 pairs, the thirteen triples and their occupied pairs, verifies line support, degrees and conflict rules, and computes the maximum degree in the uncoloured genuine-pair graph. Across the 285,915 literal forms, 281,069 leave Δ=6 and 4,846 leave Δ=7. Vizing supplies at most eight new colours, so the total is at most fifteen. Three malformed control records were rejected. The theorem does not depend on external archives, EFL(14), or the success of the witness constructor outside these checked rows.

## Replay

```sh
python3 domain.py > double6.tsv 2> domain.log
g++ -O3 -std=c++20 colour.cpp -o colour
./colour double6.tsv double6.cert
sha256sum -c GENERATED.SHA256
python3 verify.py double6.tsv double6.cert
```

The TSV contains meeting flag, template index, and thirteen integer masks (base triples then extra triples). The binary witness stream uses a record size byte, thirteen occupied-colour bytes, then seven matchings given by size and lexicographic pair indices. The 17 MB TSV and 14 MB certificate were independently verified locally; the attachment gives executable replay, receipt and hashes rather than embedding the raw streams. Nothing published. The unresolved z=0 pencil branches are unique degree six, and maximum at most five.
