# Three-quintet triangle: full proof and private-core certificates

## Full triangle result

Every 15-point finite linear space with exactly three quintets, no larger line and three distinct pairwise quintet intersections admits a proper 15-line colouring. This is the distinct-intersection triangle root only, not the general 15-point problem.

* **Proof without an exterior census.** Combine the [reserved-colour proof for T ≤ 6](f3_T0_T6_proof-es.md), the [T = 7, 8, 9 addendum](f3_T7_T9_addendum.md), and the [elementary list-colouring lemmas](f3_multipartite_elementary.md). The last note replaces the appeals to Ohba and Kierstead in the addendum. Hall, the Combinatorial Nullstellensatz and finite checks on the 39 private-core orbits suffice. Both notes passed a separate line-by-line review. The [combined verifier](f3_all_T_verify.py) checks the private-core reductions and the interior; the [independent control](audit-f3-high-private-independent.py) reproduces the six high-T orbits and their finite reductions. Neither is an exterior-profile census.
* **Proof by union.** The two reviewed preparations for T ≤ 6 combine with the [pinned T = 7, 8, 9 bands](https://github.com/nicogarrr/erdos-19-efl-n15/blob/2bd3b2daecd94c48e8cfc5a68ade39a990bd42b3/appendices/n15-f3-triangle/README.md). This route uses the earlier exterior-profile computations. It shares ingredients with the proof without an exterior census.
* **Regression, not proof.** The [constructive stress test](f3_constructive_stress.py) checks 3,900 full colourings, 100 generated instances per private-core orbit, including one forced three-exterior quadruple per orbit. The samples do not establish coverage and are not needed for either proof.

```sh
python3 -I f3_all_T_verify.py
python3 -I audit-f3-high-private-independent.py
PYTHONDONTWRITEBYTECODE=1 python3 f3_constructive_stress.py
```

Use normal Python with assertions enabled (no `-O`). The stress script imports its sibling verifier.

## Earlier bands: statement and limits

Let a 15-point finite linear space have exactly three quintets (five-point lines), no longer line, and three distinct pairwise intersections among those quintets. Let `T` count the private transversal triples, with one private point from each quintet. Let `e` count the triples and quadruples that meet the three points outside the union of the quintets, including lines wholly outside and the triples through an intersection and a compatible private point. In either of the bands `T <= 3` with any admissible `e`, or `e = 0` with any admissible `T`, the space admits a proper line colouring with at most 15 colours.

The proof below chooses a precolouring. The independent finite check certifies the **interior** once its precolouring hypothesis holds. The numbers 11,776 and 39 count private systems and their orbits, not exterior configurations or unmarked linear spaces. This earlier two-band proof alone does not settle the whole triangle root or Erdős Problem #19. This argument does not credit `T >= 4, e >= 1`; any previously proved slices there keep their separate scopes. Overlap with earlier slices is not added to their counts.

## Geometry

Write the three quintets as `A_i = B_i union {j_h : h != i}`, with three private points in each `B_i`, three distinct intersections `j_i`, and a set `E` of three exterior points. The 12 points in the union are interior. Every non-anchor line meets each quintet in at most one point. Away from `E` the only non-anchor long lines are private triples, and the only possible non-anchor pairs are between distinct private groups and between `j_i` and `B_i`. Let `t_v` count the private triples through `v`; it is at most three by pair uniqueness. The three anchor colours are distinct. Write `N` for the other 12 colours.

## Choose the precolouring for the two bands

For `T <= 3`, colour the lines confined to `E` with distinct anchor colours; there are at most three such lines and none meets an anchor. Next colour the remaining exterior triples and quadruples in `N`: lines with at least two exterior points first, then quadruples with one exterior point, then triples with one exterior point. The first class has at most three lines, since each owns an exterior pair. At the centre of a one-exterior quadruple there are at most five earlier long neighbours, since each uses at least two contacts other than the three on the current line. At each of its three interior points there are at most two other exterior lines. This makes at most eleven earlier neighbours. For a one-exterior triple the corresponding counts are at most six at the centre and at most two at each interior point. Greedy colouring works in all cases.

Complete the uncoloured exterior-interior pairs in `N`, one exterior point at a time. At a centre let `g` be its already coloured long lines meeting the interior and `K` the number of interior points they cover. There are `D = 12 - K` pairs in this row and `12 - g` colours available at the centre. We have `K >= g`. A pending leaf forbids at most two of those colours, arising from lines through the other two exterior points. If `K - g >= 2`, each list has at least `D` colours, so Hall's condition follows. If `K - g <= 1`, at most two of the `g` long lines can cover only one interior point, since each such line spends another exterior point; all remaining long lines cover at least two. Thus `g <= 3`, and lists of size at least `10 - g` handle subsets of at most six leaves. In a subset of at least seven leaves, no colour available at the centre can be blocked at every leaf: that colour can occur on at most two already coloured lines through the other exterior points, each covering at most three interior points. The union is therefore all `12 - g` available colours, at least `D`. Hall gives the row. Now every private triple forbids at most nine colours of `N` from exterior lines, at most three at each point. When `T <= 3`, lists of size at least three suffice to colour all private triples greedily.

For `e = 0` and any `T`, first give the private triples distinct colours in `N`. There are at most nine, by the number of pairs between `B_0` and `B_1`. The bipartite graph of allowed point-colour incidences between the 12 interior points and `N` has minimum degree at least nine on both sides: a point lies on at most three private triples, and a used colour occurs on just one triple. Remove three successive perfect matchings; at the last step the residual minimum degree is at least seven. A balanced bipartite graph on two 12-point sides with minimum degree at least six has a perfect matching: a subset of at most six left vertices has enough neighbours by its minimum degree, and a larger subset must meet the neighbourhood of every right vertex. Use one matching for each exterior star. The exterior-exterior pairs can take distinct anchor colours. This again satisfies the interior precolouring hypothesis.

## Conditional interior certificate

At this stage assume the anchors are coloured distinctly and all private triples and lines touching an exterior point are coloured properly, with no anchor colour on any of these lines that touches the interior. For each pair of distinct private groups use a matching in their complete bipartite pair graph and give its genuine pairs the colour of the third anchor. Truncate this matching where a triple or exterior line owns a pair. Distinct anchor colours keep the three preparations compatible; each pair in a matching avoids the corresponding anchor. Because the remaining lists use only `N`, the preparation does not shorten them.

Each private endpoint `v` has used at most `3+t_v` colours in `N`; an intersection has used at most three. Thus the residual cross-group pair `uv` has a list of size at least `6-t_u-t_v`; the residual `j_i v` pair a list of size at least `6-t_v`. The verifier keeps all nine possible `j_i v` pairs in its universal graph. Genuine pairs consumed by exterior lines may be deleted from this graph without harming the list-colouring conclusion, since the lists of remaining edges retain their lower bounds.

There are 11,776 labelled pair-simple private systems, or 39 orbits under permutations of the private groups and of the points within them. The orbit counts for `T=0,...,9` are `1,1,2,5,8,9,7,4,1,1`. For each nonempty orbit the certificate checks that some choice of the three matchings allows greedy elimination in the line graph: remove an edge when its list size exceeds its number of neighbours still present, then colour in reverse order. The empty core uses the product, over vertices, of the Vandermonde factors on the incident edge variables. The verified exponent vector has total degree equal to the degree of that polynomial, its monomial coefficient is `+3` over the rationals, and every exponent is below its edge list size. [Alon's Combinatorial Nullstellensatz](https://doi.org/10.1017/S0963548398003411) gives values from the lists at which the polynomial does not vanish, a proper edge colouring. Assign distinct rational values to the colours when applying the theorem.

## Replay

```sh
sha256sum -c SHA256SUMS
python3 -I f3_interior_39_verify.py
python3 -I audit-f3-interior-39.py
python3 -I check_late_star_counterexample.py
```

The producer enumerates compatible triples by masks and uses a recursive exact coefficient calculation. The independent check enumerates partial Latin grids, removes all eligible line-graph vertices in each round, and computes the coefficient by a fixed-order frontier computation. Both must return 39 orbits, 38 greedy cases and coefficient `+3`. Neither script checks the written precolouring argument above or enumerates exterior cases.

The last script is a separate warning: even at `T=e=0`, a legal choice of lines coloured before the last exterior star can leave nine private leaves with only five colours in their union. It verifies the displayed partial colouring and that cut, not failure of the theorem. The chosen precolourings above avoid requiring extension of an arbitrary late-star preparation.

The [extended proof and certificates](EXTENSION-T4-T6.md) also cover `T=4,5,6` for every `e`. The separate second reviewer confirmed the corrected first route and supplied a second choice of exterior precolouring for all `T<=6`. The [late-star capsule](late-star-capsule-es.md) records a different proof route and is not required by these bands.
