# EFL(15), max5/F3: distinct triangle with exactly four additional long lines

Candidate for independent audit, 22 December 2026.

**Theorem.** Let a linear space have 15 points and exactly three lines of size five, with three distinct pairwise intersections, and no larger lines. If exactly four other lines have size three or four, then it has a proper line colouring with 15 colours. This is a standalone proof of the four-mark slice. It uses a reflection construction and a bounded, exact check of marked incidence patterns, not an external census, a smaller-order EFL theorem, or a colouring solver.

## 1. Reflection certificate

Suppose the points have distinct labels in Z/15. Give each long line (a line of size at least three) a colour c in Z/15 so that the map r_c(x)=2c−x preserves that line. Require that long lines with a common point have distinct colours. For a genuine pair {u,v}, give it the colour (u+v)/2 in Z/15, where 2 is invertible. At a fixed point u the different genuine pairs have different colours. If a genuine pair {u,v} met a long line of colour c at u and had colour c, then v=r_c(u) would be in that same long line. This contradicts uniqueness of the line through u and v. This completes the colouring.

For example, the fixed point of r_c is c, so a three-point invariant set consists of c and a reflected pair. A four-point invariant set consists of two reflected pairs. For the check it is enough to use the defining condition directly.

## 2. Complete marked incidence profile

Call the anchors Q_0,Q_1,Q_2. Write j_i for the intersection of the two anchors different from Q_i, and B_i for the three points private to Q_i. The remaining set E has size three. These seven blocks partition the 15 points: B_0,B_1,B_2,E and the three singletons j_i. In this notation Q_i=B_i union {j_l : l≠i}. A long additional line is a 3- or 4-subset meeting each Q_i in at most one point; two additional lines meet in at most one point. Conversely, every such family of marked lines together with the anchors completes uniquely by making every uncovered pair a genuine pair. This gives exactly the profiles of interest.

For an ordered sequence F_0,…,F_{k−1} of additional lines, the mask of a point records the set of indices of the F_i containing that point. For each block B_i take the sorted multiset of its three masks and pair it with the mask of j_i. Sort the three resulting pairs. Independently sort the three masks in E. Take the lexicographically least result among permutations of the k indices. This is a complete invariant: equality explicitly matches the three pairs (B_i,j_i), then matches points with equal masks within each private block and within E. After reordering the indices, this is a bijection respecting all marked lines and anchors. The converse is immediate. In particular no permutation of the three j_i independent of the assignment of the B_i is allowed.

The verifier fixes a canonical labelled anchor triangle. Starting with the empty marking, it stores one representative of each profile. At the next depth it adds each legal 3- or 4-subset that meets every previous mark in at most one point, then keeps one representative per profile. This inductively reaches every profile: remove one mark, transport the others to their representative, and transport the removed mark by the same bijection. The check stops at depth four.

## 3. Fixed certificates and exact coverage

The companion verifier contains 37 fixed triples of anchor subsets of Z/15. The first colour is 0 and the other two are written in each row of the list. In 36 rows they are 1 and 2. The additional row has colours 1 and 3, on the layout

    Q_0={0,1,2,13,14}, Q_1={1,7,8,9,10}, Q_2={0,3,6,9,12}.

A marked certificate in this layout uses (10,0,5), (8,0,4), (8,5,11), (7,0,11), with colours 10,4,8,11 respectively. This includes a profile absent from the first 36 layouts. The proof does not require minimality of the list.

The verifier directly checks the anchor sizes, three distinct intersections, and anchor reflection identities. For each layout it takes all legal symmetric marked sets with centres outside the three anchor colours. It takes every combination of four such marks respecting linearity and allowing equal colours only on disjoint marks. It records the resulting invariant. It removes the invariant from the expected set only upon a match, and on its first match checks the full literal colouring, including pair uniqueness, distinct incident colours, and coverage of all 105 pairs. There is no template search beyond testing this fixed list of anchor layouts with the reflection rule.

The decoded invariant stores the same sorted blocks as Section 2: a mask fits four bits, a private block twelve, and a coupled private/singleton block sixteen. Three coupled blocks and the exterior block fit in 60 bits. Taking the minimum over all 24 index permutations implements the stated canonical rule without any lossy hash. The verifier stores the packed integers as exact keys in its dictionaries.

| Number of quadruples among the four marks | Profiles |
|---:|---:|
| 0 | 5,760 |
| 1 | 12,322 |
| 2 | 8,520 |
| 3 | 2,336 |
| 4 | 218 |
| Total | 29,156 |

At the end no expected invariant remains. Exact profile matching transports the literal colourings, proving the theorem. The theorem does not address five or more additional long lines or any other anchor geometry.

Replay with assertions enabled (do not pass `-DNDEBUG`):

```sh
c++ -std=c++17 -O3 erdos19-n15-F3-triangle-four-control.cpp -o f3-triangle-four
./f3-triangle-four
```
