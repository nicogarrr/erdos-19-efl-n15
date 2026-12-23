# Q=2, z=1, exactly two quintets: T=0..6 and T=16..17

For fifteen points, exactly two quintets, two quadrilaterals, one point outside the support of all long lines, and T total triples in the stated bands, the replay proves conditional 15-colourability in each anchor orientation. The nine frozen-v31 keys are in `coverage-v31.tsv`, extracted from the crosswalk with SHA-256 `474029958a3d27da130205e70ae53964593819a8a4113bc36609971db57d3800`. No claim is made for T=7..15, other Q or z, or nonlisted keys. Counts refer to normalized signatures, not isomorphism classes. No external solver is used.

## Bases and triples

In the secant orientation, use private sets A=0..3 and B=4..7, exterior U=8..12, crossing x=13, and unsupported y=14. A quadrilateral meets each quintet in at most one point: it is ABUU, a triple of U lifted at A/B/x, or a pure U4. Project both quadrilaterals to U. Projected pair traces are pair-disjoint. The two Python methods normalize the projections under the 120 permutations of U, normalize private labels by first use, check all pairs including lifts, and achieve the same 18 representative bases (5/9/4 with respectively 0/1/2 quadrilaterals of type ABUU). A pure U4 projection has no exterior pairs left in its complement except the edges of a star, so it cannot coexist with another projected triangle. Full stabilizer deduplication of lifts is not needed for exhaustive coverage.

In the disjoint orientation, use A=0..4, B=5..9, U=10..13 and y=14. Two ABUU quadrilaterals give two adjacent or two disjoint projected edges. A pure U4 leaves no projected edge for a second quadrilateral, and two triangles on four points share a pair. The only other option is one U3 lift at a private point and one ABUU. Choose the private point in A by swapping the anchors; the ABUU edge is a spoke of the complementary star and all spokes are equivalent. First-use normalization and pair collision checks give five bases (one with one ABUU, four with two).

For a base, enumerate every triple excluding y whose three pairs are not in the base. A pack of triples coexists if and only if their pair sets are disjoint, equivalently it is a clique of the compatibility graph. It fixes every remaining genuine pair. The paint traversal takes the least remaining candidate and recurses into the suffix intersected with its compatibility neighbourhood, so each pack appears once for that base. When targeting a high depth, a cardinality bound or a partition of the surviving graph into independent sets may prune a prefix; a clique has at most one member per independent set. This pruning cannot lose a target-depth pack.

For T=0..6, a separate count traversal splits triples into transversal (one from each of A, B and U) and nontransversal. It first picks all nontransversal triples using occupied pair tests, then all compatible transversals with the same test. For T=16..17 the second executable generates pairs and triples in reverse order, sorts eligible triples by conflict degree, and separately counts exact-size compatibility cliques with a greedy independent-set upper bound. Totals agree byte for byte per base, T and number of nontransversal triples, for both orientations. As a control, the high-T executable also agrees with the occupied-pair count at T=3 for both orientations.

## Colour verification

From scratch, verify that each of the 105 pairs belongs to exactly one line and each colour consists of mutually disjoint lines. On insertion of a compatible triple, remove the three genuine pairs it replaces. In a proper parent colouring each bit at a vertex has a unique source, so removing those three pair incidences leaves the exact used-colour masks. Insert the triple in a colour absent at its three vertices. If none is available, try a proper recolouring of one still-genuine pair ab: its old colour c must appear at exactly one of the three vertices of the new triple, and the new colour d must be absent at both endpoints of ab. The recolouring frees c for the triple; the code checks c is now free at all three vertices. If this local step fails, construct and fully check a fresh complete colouring. Any failure aborts, rather than skipping a signature. States are copied per child. Sparse full checks during traversal supplement the inductive verification; they are not what covers the domain.

## Reproduction

Use Python 3 and a C++17 compiler with unsigned 128-bit integer support. Keep assertions active: no Python `-O` or C++ `-DNDEBUG`. Receipt rows are ordered by base then T. Columns: T, base ID, u (number of ABUU quadrilaterals), total, then counts by number of nontransversal triples from 0 to 17. Paint stderr reports visited prefix states, not target pack counts. For faster replay, run disjoint base ID ranges in parallel and join stdout in increasing base order.

```sh
set -eu
sha256sum -c SHA256SUMS
python3 q2-z1-make-secant-bases.py 2 | cmp - q2-z1-secant-bases.tsv
python3 q2-z1-disjoint-bases.py | cmp - q2-z1-disjoint-bases.tsv
g++ -std=c++17 -O3 q2-z1-replay.cpp -o replay
g++ -std=c++17 -O3 q2-z1-ranked-count.cpp -o ranked
for o in secant disjoint; do
  n=5; [ "$o" != secant ] || n=18
  b=q2-z1-$o-bases.tsv
  low=receipts/$o-t0-6.tsv
  high=receipts/$o-t16-17.tsv
  ./replay "$b" 6 0 "$n" paint "$o" 0 | cmp - "$low"
  ./replay "$b" 17 0 "$n" paint "$o" 16 | cmp - "$high"
  for t in 0 1 2 3 4 5 6; do
    awk -v t="$t" '$1==t {sub(/^[^ ]+ /, ""); print}' "$low" > expected.txt
    ./replay "$b" "$t" 0 "$n" count "$o" 0 | cmp - expected.txt
  done
  for t in 16 17; do
    awk -v t="$t" '$1==t' "$high" > expected.txt
    ./ranked "$b" "$t" 0 "$n" "$o" | cmp - expected.txt
  done
done
rm expected.txt
```

| T | Secant | Disjoint |
|---:|---:|---:|
| 0 | 18 | 5 |
| 1 | 1705 | 439 |
| 2 | 68924 | 16315 |
| 3 | 1571086 | 338789 |
| 4 | 22494886 | 4373469 |
| 5 | 213458126 | 36968925 |
| 6 | 1381273872 | 210056817 |
| 16 | 36896960 | 67824 |
| 17 | 1021328 | 864 |
| Total | 1656786905 | 251823447 |
