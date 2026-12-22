# EFL(15), max5/F3: distinct triangle with at most three additional long lines

Candidate for independent audit, 22 December 2026. A proper line colouring assigns different colours to any two lines with a common point.

**Theorem.** Let a linear space have 15 points and exactly three lines of size five, with three distinct pairwise intersections, and no larger lines. If at most three other lines have size three or four, then it has a proper line colouring with 15 colours.

The proof uses a reflection construction and a bounded, exact check of marked incidence patterns. The checker below the proof does not call a colouring solver, read a space catalogue, rely on a smaller-order EFL theorem, or import any previous cut. The check is part of this proof, not a sampling experiment. No assertion is made for four or more additional long lines.

## 1. Reflection certificate

Suppose the points have distinct labels in Z/15. Give each long line (a line of size at least three) a colour c in Z/15 so that the map r_c(x)=2c−x preserves that line. Require that long lines with a common point have distinct colours. For a genuine pair {u,v}, give it the colour (u+v)/2 in Z/15, where 2 is invertible. At a fixed point u the different genuine pairs have different colours. If a genuine pair {u,v} met a long line of colour c at u and had colour c, then v=r_c(u) would be in that same long line. This contradicts uniqueness of the line through u and v. This completes the colouring.

For example, the fixed point of r_c is c, so a three-point invariant set consists of c and a reflected pair. A four-point invariant set consists of two reflected pairs. For the check it is enough to use the defining condition directly.

## 2. Complete marked incidence profile

Call the anchors Q_0,Q_1,Q_2. Write j_i for the intersection of the two anchors different from Q_i, and B_i for the three points private to Q_i. The remaining set E has size three. These seven blocks partition the 15 points: B_0,B_1,B_2,E and the three singletons j_i. In this notation Q_i=B_i union {j_l : l≠i}. A long additional line is a 3- or 4-subset meeting each Q_i in at most one point; two additional lines meet in at most one point. Conversely, every such family of marked lines together with the anchors completes uniquely by making every uncovered pair a genuine pair. This gives exactly the profiles of interest.

For an ordered sequence F_0,…,F_{k−1} of additional lines, the mask of a point records the set of indices of the F_i containing that point. For each block B_i take the sorted multiset of its three masks and pair it with the mask of j_i. Sort the three resulting pairs. Independently sort the three masks in E. Take the lexicographically least result among permutations of the k indices. This is a complete invariant: equality explicitly matches the three pairs (B_i,j_i), then matches points with equal masks within each private block and within E. After reordering the indices, this is a bijection respecting all marked lines and anchors. The converse is immediate. In particular no permutation of the three j_i independent of the assignment of the B_i is allowed.

The verifier fixes a canonical labelled anchor triangle. Starting with the empty marking, it stores one representative of each profile. At the next depth it adds each legal 3- or 4-subset that meets every previous mark in at most one point, then keeps one representative per profile. This inductively reaches every profile: remove one mark, transport the others to their representative, and transport the removed mark by the same bijection. The check stops at depth three.

## 3. Nine fixed reflection layouts

The attached verifier contains nine sets of three anchor subsets of Z/15. In each layout their chosen colours are 0,1,2, respectively. The verifier tests these actual reflection identities and the distinct singleton intersections. For each layout, try each pair (F,c) where F is a legal 3- or 4-subset and c is in {3,…,14} with r_c(F)=F. Take up to three such marks, allowing a repeated colour only on disjoint marks, and reject any member pair sharing more than one point. Determine the profile of the resulting marked lines. This is a direct test of a fixed list of templates, not regeneration of the search that originally found that list.

The verifier asserts exact equality between the profile set at each depth from Section 2 and the profiles witnessed by these nine fixed layouts. The result is:

| Additional lines | Number of profiles | Counts by cardinalities of marked lines |
|---:|---:|:---|
| 0 | 1 | 1 empty |
| 1 | 11 | 6 triple, 5 quadruple |
| 2 | 118 | 48 of (3,3), 54 of (3,4), 16 of (4,4) |
| 3 | 1,749 | 496 of (3,3,3), 800 of (3,3,4), 381 of (3,4,4), 72 of (4,4,4) |

The comparison checks the actual sets, not just equal counts. The verifier also applies the precise midpoint rule to all genuine pairs for the first witness of each profile, checks that each point receives different incident colours, and covers all 105 distinct point pairs. Profile equivalence then transports that colouring to the original space. Hence the theorem.

Replay: Python 3, `python erdos19-n15-F3-triangle-at-most-three-control.py`. The verifier needs only the standard library. Its nine fixed layouts are part of the proof certificate; the saved terminal output is the companion receipt.
