# EFL(15), max5/F3: complete seven-private core 2656529

Candidate for independent audit, 22 December 2026.

**Theorem.** Suppose the 15-point linear space has maximum line size five and exactly three quintets with three distinct pairwise intersections. In private coordinates 0,1,2 in each of the three anchors, suppose the private transversals are equivalent to the following pattern under permutations of the anchors and of the private points within each anchor:

    (0,0,0), (0,1,1), (0,2,2), (1,0,2), (1,2,0), (2,0,1), (2,1,0).

Then the space has a proper line colouring with 15 colours, for every allowable exterior family. This is only one of the four seven-private cores. It supplies in particular the five previously unaddressed bands e=7,8,9,10,11 for that core. The bit mask is 2656529 when (a,b,c) has index 9a+3b+c.

This is a standalone exact check of marked incidences and positive colourings. It uses neither an external catalogue nor a theorem for smaller order.

## 1. Interior and its symmetries

Let B_i consist of the three points private to anchor Q_i, and j_i be the intersection of the two anchors different from Q_i. Take B_i={3i,3i+1,3i+2}, j_i=9+i and E={12,13,14}. A non-anchor line can meet each anchor at most once. If it contains j_i and avoids E, it can have at most one further point, in B_i. It follows that the only long lines avoiding E are private transversals. They form a partial Latin square T of order three: a triple of private coordinates (a,b,c) means symbol c in cell (a,b); no cell holds two symbols, and a symbol appears at most once per row and column. There are at most nine private triples.

The permutations preserving the anchors setwise are arbitrary permutations of their three indices, independent bijections of the B_i onto the resulting blocks, the induced permutation of j_i, and an independent permutation of E. The verifier constructs the 11,776 labelled partial Latin squares and normalizes by the 1,296 interior actions. The present theorem fixes just the representative 2656529, whose stabilizer on all 15 points has order 72. The supplied check verifies that the given bit mask is a representative of size seven, and imposes no other classification input.

## 2. Three layers of exterior lines

Take all non-anchor long lines meeting E, and divide into the following categories, which the stabilizer of T preserves:

* M contains the exterior marks with at least two points of E. Each such line uses a different pair of E, so at most three members of M are possible. The verifier tries all mutually compatible sets of up to three such candidates and takes their least representatives under the stabilizer of T.
* P consists of the exterior marks with exactly one point of E and no j_i. A member contains two or three private points from distinct groups and uses at least one as yet unspent cross-private pair. For fixed M, try every compatible subset of these candidates, including empty, and keep the least representatives under the subgroup fixing M. Candidates were first filtered against the anchors and private triples; they are checked further against M and one another.
* J consists of the remaining exterior marks. Any such mark contains exactly one exterior point and one j_i, and can only be the triple {j_i,b,y}, b in B_i and y in E. Indeed j_i meets both other anchors, which excludes all private points outside B_i and all other j's; two points from B_i on the same mark would violate the anchor Q_i. For a fixed i, J is a partial matching between B_i and E: repeating either coordinate would repeat a pair containing j_i. Marks from different i can intersect only at a single exterior point, so the three matchings are independently chosen after excluding triples incompatible with M or P. Keep the least representatives of their union under the subgroup fixing both M and P.

Here compatibility means intersection in at most one point. The staged normalizations are exact: two normalized objects are equivalent only if first their M families are equal; an isomorphism then fixes M setwise. It must also preserve the type P; after this normalization it fixes P setwise as well. Finally the J stage takes precisely the orbits of that remaining subgroup. Conversely, bring the three layers of any input into representative form in succession. This proves coverage. Once the long lines are fixed, their unique completion takes each uncovered point pair as a genuine two-point line.

## 3. Positive colourings and literal checks

The checker gives the anchors colours 0,1,2. For each other line it uses the same direct rule throughout: choose an uncoloured line with the most different colours already present among intersecting lines; break ties by conflict-degree bucket, then deterministic generator rank, then index in the line list. Give it an available colour from 0 through 14. To handle a line with no colour, restart with the next ranks and choices. The generator is mt19937 using integer outputs and a seed depending on the M representative index. It is used to construct witnesses, not to certify anything probabilistically. Every success is checked again against the 105 point pairs, valid colour range, and distinct incidences at each point. Failure after 256 attempts is an error. Here the check covers 227 representatives of M, 30,411 representatives of (M,P), and 14,805,534 full profiles. Six attempts were discarded before success; no profile was left without a valid colouring.

| Exterior long lines e | Checked colourings |
|---:|---:|
| 0 | 1 |
| 1 | 13 |
| 2 | 153 |
| 3 | 2,093 |
| 4 | 20,990 |
| 5 | 139,357 |
| 6 | 595,772 |
| 7 | 1,668,112 |
| 8 | 3,095,146 |
| 9 | 3,814,834 |
| 10 | 3,107,537 |
| 11 | 1,653,158 |
| 12 | 567,095 |
| 13 | 123,273 |
| 14 | 16,654 |
| 15 | 1,300 |
| 16 | 46 |
| **Total** | **14,805,534** |

The sub-total for e=7 through 11 is 13,338,787. The full result is particular to this private pattern; it leaves the other seven-private cores outside its scope.

Compile with C++17 and assertions enabled:

```sh
c++ -std=c++17 -O3 erdos19-n15-F3-triangle-seven-2656529-control.cpp -o f3-seven-2656529
./f3-seven-2656529
```

One may also pass two integers delimiting a half-open interval of M indices. Replaying disjoint intervals and summing the rows gives the same colour counts and retry counts as the full replay: the seed of each M index is independent of where the interval starts. The companion receipt was assembled from [0,6), [6,20), [20,33), [33,45), [45,125), and [125,227). Use the actual full run for the final asserted PASS line if desired.
