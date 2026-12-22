# EFL(15), max5/F3: triangle with at most one exterior line outside the J triples

Candidate for independent audit, 22 December 2026.

**Theorem.** Let a linear space have 15 points and exactly three lines of size five, with three distinct pairwise intersections, and no larger lines. Label the anchors Q_0,Q_1,Q_2. Write j_i for the intersection of the two anchors different from Q_i, B_i for the three points private to Q_i, and E for the points outside the anchors. Call a triple of the form {j_i,b,y}, b in B_i and y in E, a J triple. If at most one long line meeting E is not a J triple, then all lines have a proper 15-colouring. Long means size three or four outside the anchors. No bound is imposed on the total count of long lines.

This is an exact finite marked-profile and direct colour check, not a claim based on a random sample or on an external catalogue.

## 1. Marked geometry

Use B_i={3i,3i+1,3i+2}, j_i=9+i, and E={12,13,14}. A non-anchor line meets any anchor in at most one point. The only long lines outside E are private transversal triples: a long line through j_i would need two other points outside the other anchors, both in B_i, which is impossible. The private transversals thus form a partial Latin square on three symbols, with a private triple (a,b,c) represented by symbol c in cell (a,b). There are 11,776 labelled families, and the checker enumerates them by offering each cell no symbol or one not already used in its row or column.

The permutations preserving the anchors are a permutation of the three indices, independent bijections of each private block onto its designated block, the induced permutation of j_i, and an independent permutation of E. The program first takes the least bit mask in each orbit of the 1,296 interior actions, yielding 39 prescribed private representatives T. It uses the full group preserving T, including all six exterior permutations, thereafter.

A long exterior line is a J triple if and only if it has exactly one point of E and contains an intersection point j_i. In that situation all further points must be in B_i and there is exactly one such point. The complement consists of marks containing at least two exterior points, or exactly one exterior point and no j_i. For every private representative consider no exceptional mark or one legal mark of these two kinds up to its stabilizer. Filter any mark meeting an anchor or a private triple more than once.

## 2. The three independent matchings

With the exceptional mark fixed, if any, J triples for a fixed i are exactly a partial matching between the three B_i points and the three E points. Repeating the private or exterior coordinate would repeat a pair containing j_i; conversely any matching avoids this. A J triple has at most one common point with any private transversal. Check explicitly that a J triple is also compatible with the exceptional mark. J triples from different i can share only the exterior point, so the three matchings are independent once the exceptional mark is fixed.

The program generates each partial matching by considering consecutively its three private points, and giving each either no edge or an edge to an unused exterior point if that edge is compatible with the possible exception. Take the union of three such matchings. Keep the least sorted list of marks under the subgroup preserving the private representative and the possible exceptional mark. The exceptional mark, if present, is geometrically distinguished from the J triples, so the staged normalization gives exactly the orbits of exterior families in scope. Conversely, normalize T, then the possible exception, then the union of matchings, to get every configuration. Supply each pair not already covered by a long line as a genuine two-point line.

## 3. Direct positive colour checks

For each representative, colour the three anchors 0,1,2 first. Choose the next uncoloured line by the number of different colours already seen among its intersecting lines, then by its conflict-degree bucket and deterministic tie rank. Assign a currently free colour in {0,…,14}. If a construction gets stuck, restart with the next generator outputs, and fail after 256 attempts. The generator is mt19937 using fixed seeds from the core and exceptional mark, and does not enter the proof of validity. A separate loop for each successful construction checks colour range, distinct colours on incident lines and each of the 105 distinct point pairs. Thus the computation requires no external colouring solver or smaller-order theorem.

| Private triples | No exceptional mark | One exceptional mark |
|---:|---:|---:|
| 0 | 36 | 1,592 |
| 1 | 259 | 21,292 |
| 2 | 1,716 | 155,104 |
| 3 | 7,068 | 600,171 |
| 4 | 16,512 | 1,217,494 |
| 5 | 20,517 | 1,271,619 |
| 6 | 13,000 | 664,827 |
| 7 | 4,324 | 170,161 |
| 8 | 659 | 19,951 |
| 9 | 110 | 1,783 |
| **Total** | **64,201** | **4,123,994** |

All 4,188,195 representatives have a checked colouring; 54 attempts in total were rejected before finding positive colourings. The result covers no family with two or more exterior marks outside J by itself.

With C++17 and assertions enabled:

```sh
c++ -std=c++17 -O3 erdos19-n15-F3-triangle-at-most-one-non-J-control.cpp -o f3-at-most-one-non-J
./f3-at-most-one-non-J
```

Optional two integers select a half-open interval of the 39 private representative indices. The stored receipt assembles the per-index rows in the full order from two disjoint intervals. The seeds and rows are independent of interval choice. The code's degree bucket is the floor of the conflict-graph degree divided by four, and ties after generator rank keep the earlier index.
