# EFL(15), max5/F3: seven private triples and specified exterior bands

Candidate for independent audit, 22 December 2026.

**Theorem.** Let a linear space have 15 points and exactly three lines of size five, with three distinct pairwise intersections, and no larger lines. Write E for the points outside the anchors. Suppose exactly seven non-anchor long lines avoid E, and the number e of non-anchor long lines meeting E is 5, 6, or at least 12. Here long means size three or four. Then the space has a proper line colouring with 15 colours.

This is an exact marked incidence computation with direct verification of all witness colourings. The companion code is standalone and does not read an external catalogue.

## 1. Interior and its symmetries

Let B_i consist of the three points private to anchor Q_i, and j_i be the intersection of the two anchors different from Q_i. Take B_i={3i,3i+1,3i+2}, j_i=9+i and E={12,13,14}. A non-anchor line can meet each anchor at most once. If it contains j_i and avoids E, it can have at most one further point, in B_i. It follows that the only long lines avoiding E are private transversals. They form a partial Latin square T of order three: a triple of private coordinates (a,b,c) means symbol c in cell (a,b); no cell holds two symbols, and a symbol appears at most once per row and column. There are at most nine private triples.

The permutations preserving the anchors setwise are arbitrary permutations of their three indices, independent bijections of the B_i onto the resulting blocks, the induced permutation of j_i, and an independent permutation of E. The verifier constructs the 11,776 labelled partial Latin squares and normalizes by the 1,296 interior actions. There are four representatives of size seven. Their private masks are 305418, 2656417, 2656529 and 2664705 in ascending order, with full stabilizers of sizes 24, 72, 72 and 36. No property besides the explicit markings is needed from those representatives.

## 2. Three layers of exterior lines

Take all non-anchor long lines meeting E, and divide into the following categories, which the stabilizer of T preserves:

* M contains the exterior marks with at least two points of E. Each such line uses a different pair of E, so at most three members of M are possible. The verifier tries all mutually compatible sets of up to three such candidates and takes their least representatives under the stabilizer of T.
* P consists of the exterior marks with exactly one point of E and no j_i. A member contains two or three private points from distinct groups and uses at least one as yet unspent cross-private pair. For fixed M, try every compatible subset of these candidates, including empty, and keep the least representatives under the subgroup fixing M. Candidates were first filtered against the anchors and private triples; they are checked further against M and one another.
* J consists of the remaining exterior marks. Any such mark contains exactly one exterior point and one j_i, and can only be the triple {j_i,b,y}, b in B_i and y in E. Indeed j_i meets both other anchors, which excludes all private points outside B_i and all other j's; two points from B_i on the same mark would violate the anchor Q_i. For a fixed i, J is a partial matching between B_i and E: repeating either coordinate would repeat a pair containing j_i. Marks from different i can intersect only at a single exterior point, so the three matchings are independently chosen after excluding triples incompatible with M or P. Keep the least representatives of their union under the subgroup fixing both M and P.

Here compatibility means intersection in at most one point. The staged normalizations are exact: two normalized objects are equivalent only if first their M families are equal; an isomorphism then fixes M setwise. It must also preserve the type P; after this normalization it fixes P setwise as well. Finally the J stage takes precisely the orbits of that remaining subgroup. Conversely, bring the three layers of any input into representative form in succession. This proves coverage. Once the long lines are fixed, their unique completion takes each uncovered point pair as a genuine two-point line.

The restriction to e=5, 6, or e≥12 is applied to the combined size of the three layers, which is invariant under all these permutations. It therefore simply restricts the exact representative set.

## 3. Positive colourings and literal checks

The checker gives the anchors colours 0,1,2. For each other line it uses the same direct rule throughout: choose an uncoloured line with the most different colours already present among intersecting lines; break ties by conflict-degree bucket, then deterministic generator rank, then index in the line list. Give it an available colour from 0 through 14. To handle a line with no colour, restart with the next ranks and choices. The generator is mt19937 using integer outputs and a seed depending on the M representative index. It is used to construct witnesses, not to certify anything probabilistically. Every success is checked again against the 105 point pairs, valid colour range, and distinct incidences at each point. Failure after 256 attempts is an error. Across the four private representatives, exactly 9,418,506 colourings pass the literal check. There are 16 discarded attempts before success, and no representative without a positive outcome.

| Exterior long lines | Checked colourings |
|---:|---:|
| 5 | 1,041,774 |
| 6 | 4,400,741 |
| 12 | 3,224,257 |
| 13 | 661,162 |
| 14 | 84,067 |
| 15 | 6,263 |
| 16 | 237 |
| 17 | 4 |
| 18 | 1 |
| **Total** | **9,418,506** |

This cut does not address e=7 through 11. It does not assume a colouring result for those bands or for other private sizes.

Replay in C++17 with assertions enabled; the argument 0 through 3 selects a private representative in the order shown above:

```sh
c++ -std=c++17 -O3 erdos19-n15-F3-triangle-seven-private-bands-control.cpp -o f3-seven-bands
for i in 0 1 2 3; do ./f3-seven-bands "$i" || exit; done
```
