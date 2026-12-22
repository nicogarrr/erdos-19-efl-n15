# EFL(15), max5/F3: distinct triangle with eight or nine private triples

Candidate for independent audit, 22 December 2026.

**Theorem.** Let a linear space have 15 points and exactly three lines of size five, with three distinct pairwise intersections, and no larger lines. Write E for the points outside the anchors. If there are at least eight non-anchor lines of size three avoiding E, then the space has a proper line colouring with 15 colours. There is no restriction on the number of exterior long lines.

This is an exact case check, based on three ordered layers of marked incidences and direct verification of a constructed colouring per case. It does not assume a catalogue of spaces, external solver result, or theorem for smaller order.

## 1. Interior and its symmetries

Let B_i consist of the three points private to anchor Q_i, and j_i be the intersection of the two anchors different from Q_i. Take B_i={3i,3i+1,3i+2}, j_i=9+i and E={12,13,14}. A non-anchor line can meet each anchor at most once. If it contains j_i and avoids E, it can have at most one further point, in B_i. It follows that the only long lines avoiding E are private transversals. They form a partial Latin square T of order three: a triple of private coordinates (a,b,c) means symbol c in cell (a,b); no cell holds two symbols, and a symbol appears at most once per row and column. There are at most nine private triples.

The permutations preserving the anchors setwise are arbitrary permutations of their three indices, independent bijections of the B_i onto the resulting blocks, the induced permutation of j_i, and an independent permutation of E. The verifier constructs the 11,776 labelled partial Latin squares and normalizes by the 1,296 interior actions. There is one representative of size eight and one of size nine. Their stabilizers on all 15 points, including the exterior permutations, have sizes 72 and 648 respectively. No property besides the explicit markings is needed from those representatives.

## 2. Three layers of exterior lines

Take all non-anchor long lines meeting E, and divide into the following categories, which the stabilizer of T preserves:

* M contains the exterior marks with at least two points of E. Each such line uses a different pair of E, so at most three members of M are possible. The verifier tries all mutually compatible sets of up to three such candidates and takes their least representatives under the stabilizer of T.
* P consists of the exterior marks with exactly one point of E and no j_i. A member contains two or three private points from distinct groups and uses at least one as yet unspent cross-private pair. For fixed M, try every compatible subset of these candidates, including empty, and keep the least representatives under the subgroup fixing M. Candidates were first filtered against the anchors and private triples; they are checked further against M and one another.
* J consists of the remaining exterior marks. Any such mark contains exactly one exterior point and one j_i, and can only be the triple {j_i,b,y}, b in B_i and y in E. Indeed j_i meets both other anchors, which excludes all private points outside B_i and all other j's; two points from B_i on the same mark would violate the anchor Q_i. For a fixed i, J is a partial matching between B_i and E: repeating either coordinate would repeat a pair containing j_i. Marks from different i can intersect only at a single exterior point, so the three matchings are independently chosen after excluding triples incompatible with M or P. Keep the least representatives of their union under the subgroup fixing both M and P.

Here compatibility means intersection in at most one point. The staged normalizations are exact: two normalized objects are equivalent only if first their M families are equal; an isomorphism then fixes M setwise. It must also preserve the type P; after this normalization it fixes P setwise as well. Finally the J stage takes precisely the orbits of that remaining subgroup. Conversely, bring the three layers of any input into representative form in succession. This proves coverage. Once the long lines are fixed, their unique completion takes each uncovered point pair as a genuine two-point line.

## 3. Positive colourings and literal checks

The checker gives the anchors colours 0,1,2. For each other line it uses the same direct rule throughout: choose an uncoloured line with the most different colours already present among intersecting lines; break ties by conflict-degree bucket, then deterministic generator rank, then index in the line list. Give it an available colour from 0 through 14. To handle a line with no colour, restart with the next ranks and choices. The generator is mt19937 using integer outputs and a seed depending on the M representative index. It is used to construct witnesses, not to certify anything probabilistically. Every success is checked again against the 105 point pairs, valid colour range, and distinct incidences at each point. Failure after 256 attempts is an error. In the full replay there is one failed first attempt (at eight private and five exterior lines), followed immediately by success.

| Exterior long lines | Eight private | Nine private |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | 14 | 7 |
| 2 | 146 | 27 |
| 3 | 1,479 | 142 |
| 4 | 11,414 | 577 |
| 5 | 58,226 | 1,943 |
| 6 | 187,340 | 4,343 |
| 7 | 380,371 | 5,949 |
| 8 | 491,630 | 5,032 |
| 9 | 404,607 | 2,589 |
| 10 | 212,098 | 810 |
| 11 | 70,379 | 142 |
| 12 | 14,592 | 16 |
| 13 | 1,847 | 0 |
| 14 | 138 | 0 |
| 15 | 6 | 0 |
| **Total** | **1,834,288** | **21,578** |

All cases in scope thus have a colour witness. No case with seven or fewer private triples is included.

Compile with assertions enabled and replay each private core:

```sh
c++ -std=c++17 -O3 erdos19-n15-F3-triangle-eight-nine-private-control.cpp -o f3-triangle-eight-nine
./f3-triangle-eight-nine 8
./f3-triangle-eight-nine 9
```
