# Q=3, z=1, T=0..15, exactly two quintets

Fifteen points, two quintets, three quadrilaterals, T triples and one point outside all long lines. This gives conditional 15-colourability for all sixteen frozen-v31 profiles with Q=3,z=1, for either anchor orientation. It says nothing about T>=16, other Q or other z. Counts refer to normalized signatures of this reduction, not isomorphism classes. No external solver is used.

## Exhaustive bases and triples

Anchors secant: private A=0..3, B=4..7, exterior U=8..12, crossing x=13, unsupported y=14. Quadrilaterals are ABUU, U3 lifted at A/B/x, or pure U4. Take mutually pair-disjoint projected traces, with the least representative of each orbit of all 120 relabellings of U; then normalize private labels by first use. All pair collisions are rejected, including across equal private labels or repeated A–B pair. The two previously verified Python base methods independently reproduce the same set of 38 bases (5/21/12 by number of ABUU quadrilaterals equal to 1/2/3). There are no bases with zero ABUU in this domain. Full stabilizer deduplication is unnecessary.

Anchors disjoint: A=0..4, B=5..9, U=10..13, y=14. Three ABUU traces yield all three-edge spanning subgraphs of K4 up to the permutations of U. With a non-ABUU quadrilateral, there can be only one and it must be U3 lifted onto a private point (by swapping anchors choose A), since U4 uses all six U pairs and two U3 lifts leave no pair for the third quadrilateral. The two ABUU traces are two edges of the complementary three-spoke star; up to symmetry these are fixed. Assigning first-use private labels and checking all pair collisions yields six bases.

Given any base, form all triples excluding y whose three pairs are unused; two triples can coexist exactly when they share no pair. `q3-z1-replay-repair.cpp` walks every clique of compatible triples of size 0..15 via monotonically increasing indices and suffix-neighbourhood intersections. This is one traverse, not a count of every prefix repeated per T. Every compatible pack of triples fixes the remaining genuine pairs. The candidate-triple graphs may exceed 64 vertices, so their candidate masks are 128-bit. An independent exact count, `q3-z1-polynomial-count.cpp`, partitions by transversality, enumerates each nontransversal family by occupied pairs, and counts its remaining transversal cliques by a memoized polynomial recurrence. For a candidate set S and its least vertex v, the polynomial is `f(S) = f(S-v) + X f((S-v) intersect N(v))`, because v is either absent or present. The recurrence is truncated after degree 15; higher degrees never contribute to lower ones. The two programs agree by base, T, and number of nontransversal triples.

## Colour verification by induction with an additional local repair

A base colouring is produced from scratch and verified by assigning every one of the 105 pairs to a unique line and checking that all colour classes consist of mutually disjoint point sets. At a child, remove the three genuine pairs now replaced by its inserted triple. Properness of the parent means each removed colour bit has exactly one incident source at that endpoint, so deleting that bit gives exactly the remaining incidence. If a colour is unused at all three vertices, insert the triple in that colour. If not, look for a colour c that occurs at exactly one of the triple's vertices, and there on a still-genuine pair ab rather than another long line. If a colour d is unused at both a and b, recolour ab from c to d. This is a proper recolouring, removes the only occurrence of c at the triple's vertices, and allows inserting the triple in c. The candidate triple does not cover the repair pair ab, and the code checks that the proposed insertion colour is absent at the three vertices. No other line or pair changes. If neither local move works, reconstruct a new complete colouring and check it fully; abort on failure. Each move works on a copy of the parent state, so sibling trajectories are independent. A sampled full verification (one in 65,536 per base/depth/nontransversal vector, also all first entries) is a check on implementation, not the logical coverage. The unoptimized Q4-style method, without the pair recolouring, also produced identical receipts for the whole disjoint band and secants T=0..6.

## Reproduction

Use Python 3 and GCC or Clang in C++17 mode with unsigned 128-bit integers; assertions must be active (no -O for Python, no -DNDEBUG for C++). Lines in the receipts are ordered by base ID, then T. Columns: T, base ID, u, total, then counts for each number of nontransversal triples, 0..15. Replays can be split by the supplied ranges, preserving order. The secant colour replay took a few minutes overall, less than 30s per individual range on the producer run.

```sh
set -e
sha256sum -c SHA256SUMS
python3 q3-z1-make-secant-bases.py 3 | cmp - q3-z1-secant-bases.tsv
python3 q3-z1-disjoint-bases.py | cmp - q3-z1-disjoint-bases.tsv
g++ -std=c++17 -O3 q3-z1-replay-repair.cpp -o colour
g++ -std=c++17 -O3 q3-z1-polynomial-count.cpp -o count
: > secant.txt
while read -r lo hi; do
  ./colour q3-z1-secant-bases.tsv 15 "$lo" "$hi" paint secant 0 >> secant.txt
done < secant-ranges.txt
cmp secant.txt receipts/secant.tsv
./count q3-z1-secant-bases.tsv secant 0 38 | cmp - receipts/secant.tsv
./colour q3-z1-disjoint-bases.tsv 15 0 6 paint disjoint 0 | cmp - receipts/disjoint.tsv
./count q3-z1-disjoint-bases.tsv disjoint 0 6 | cmp - receipts/disjoint.tsv
```

| T | secant | disjoint |
|---:|---:|---:|
| 0 | 38 | 6 |
| 1 | 2656 | 371 |
| 2 | 77500 | 9474 |
| 3 | 1246920 | 131751 |
| 4 | 12310466 | 1108169 |
| 5 | 78552536 | 5921145 |
| 6 | 332521405 | 20540265 |
| 7 | 943847629 | 46457991 |
| 8 | 1795602350 | 67841492 |
| 9 | 2266307977 | 62448164 |
| 10 | 1859967446 | 34775184 |
| 11 | 961876953 | 10961608 |
| 12 | 299375281 | 1753652 |
| 13 | 52468798 | 121480 |
| 14 | 4676752 | 3892 |
| 15 | 179980 | 128 |
| Total | 8609014687 | 252074772 |
