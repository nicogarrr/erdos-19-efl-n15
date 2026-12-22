# EFL(15), max5/F3: distinct triangle with at most two exterior long lines

Candidate for independent audit, 22 December 2026.

**Theorem.** Let a linear space have 15 points and exactly three lines of size five, with three distinct pairwise intersections, and no larger lines. Let E consist of the points outside the three quintets. If at most two lines of size three or four meet E, then the space has a proper line colouring with 15 colours. There is no bound on the number of additional long lines disjoint from E other than what linearity and the three anchors imply.

The proof uses a bounded classification of marked incidences and explicit positive colour certificates. Its verifier needs neither an external catalogue nor a colouring solver. The table is part of the proof: the verifier checks both that the table contains the required cases and that every listed colouring works.

## 1. Triangular geometry

Name the quintets Q_0,Q_1,Q_2. Write j_i for the intersection of the two quintets different from Q_i and B_i for the three private points in Q_i. Then Q_i is B_i together with the two j's different from j_i. There are three exterior points. Take B_i={3i,3i+1,3i+2}, j_i=9+i and E={12,13,14}.

A line other than the anchors meets each anchor in at most one point. A line through j_i disjoint from E can contain at most one further point: its only possible further points are in B_i, and those lie on one anchor. Therefore every non-anchor long line avoiding E is a transversal of B_0,B_1,B_2, of size three. Write T for its family. Viewed as triples (a,b,c) of local indices in {0,1,2}, T is a partial 3 by 3 Latin square: represent (a,b,c) by symbol c in cell (a,b). Linearity permits at most one symbol per cell and no repeats of a symbol in a row or a column. Those conditions are also sufficient. For the other long lines, choose 3- or 4-subsets meeting E and each anchor in at most one point. They must meet each other and each member of T in at most one point. After all long lines are specified, every point pair they do not cover forms its own genuine line. In particular the marking uniquely determines the whole space.

## 2. Private core and its exact stabilizer

An anchor-preserving permutation, allowing permutations of the anchors, is precisely a permutation of the three indices, independently a permutation of each private block onto its designated new block, and independently a permutation of E. The index permutation sends j_i to j at the new index of B_i. This rule follows from the defining intersections and is enough to preserve the anchors. Thus the group on the 12 interior points has size 6^4=1,296; the independent exterior factor has order 6.

Generate the 11,776 labelled partial Latin squares by filling the nine cells with either no symbol or a symbol permitted by the row and column restrictions. Encode each family by the bit set of its triples in lexicographic order. Pick the least integer of each orbit under the 1,296 private actions. There are 39 private representatives. For each representative T, retain exactly the actions that preserve T and multiply by all permutations of E. This is the entire stabilizer of T, and there is no canonical-label assumption or graph-isomorphism solver involved.

## 3. Zero, one and two exterior marks

Fix a private representative T. Filter exterior candidates for compatibility with T. The zero-mark case is one orbit. For one mark, find its orbits under the stabilizer of T and take the least lexicographically ordered point tuple of each. Track for every candidate g its one-mark representative r(g) and a transporter p satisfying p(r(g))=g.

For two distinct compatible marks as an unordered pair, place a mark whose one-mark representative is smaller first. Normalize it to that representative f. With f fixed, normalize the second mark g to its least image under the subgroup fixing f. These give canonical representatives unless r(g)=f; in that case swapping the two marks can give a smaller second coordinate with the same first coordinate. To test this, use the inverse of a transporter with p(f)=g, apply it to the old f, and take the least resulting image under the subgroup fixing f. Keep (f,g) exactly when this swapped second coordinate is not smaller than g. The transporter choice does not matter: two maps carrying g to f differ by an element fixing f. This produces exactly one representative of each unordered pair orbit; equality in the tie case is already the same normalized pair. All transformations preserve pairwise compatibility by construction.

## 4. Direct certificate check

For a row of the companion TSV, reconstruct the long lines from the three anchors, the indexed private triple bit set and the zero, one or two exterior point masks. Then take the remaining genuine pairs. The colour string, in that line order, uses symbols 0 through 9 and a through e. The verifier consumes exactly one row for every expected representative, rejects unexpected or duplicate rows, and checks that every colour is valid, every point has different colours on all incident lines, and all 105 point pairs are covered precisely once. Transporting the resulting colouring by the anchor-preserving permutation proves the theorem for any configuration in scope.

| Private triples | No exterior long line | One exterior long line | Two exterior long lines |
|---:|---:|---:|---:|
| 0 | 1 | 10 | 99 |
| 1 | 1 | 17 | 372 |
| 2 | 2 | 57 | 1,677 |
| 3 | 5 | 151 | 4,878 |
| 4 | 8 | 275 | 8,664 |
| 5 | 9 | 302 | 8,247 |
| 6 | 7 | 187 | 4,051 |
| 7 | 4 | 70 | 1,029 |
| 8 | 1 | 14 | 146 |
| 9 | 1 | 7 | 27 |
| Total | 39 | 1,090 | 29,190 |

Replay in Python 3 with assertions enabled: place the companion TSV beside the verifier and run `python erdos19-n15-F3-triangle-at-most-two-exterior-control.py`. The receipt reports 30,319 direct colour checks. This theorem covers only the distinct intersection triangle and at most two long lines meeting E. It does not imply a result for all cases with three or more such exterior lines or a closure of the F3 triangle.
