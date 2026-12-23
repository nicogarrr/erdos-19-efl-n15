# Two unsupported quadruple rows at r0, k6

**Theorem.** Fix a 7|8 cut of a 15-point linear space with 13 triples and all other lines pairs. Suppose r=0, there are two quadruple A rows, all other occupied rows are singletons, and neither quadruple lies on a pure A triple. If there are 1..5 singleton rows, its 79 lines are properly 15-colourable. These are the remaining 12 deficit subcells of the 44 family, split 3/3/3/2/1 at h9..13. With the separate supported-quad packet and h8/44, all r0/k6 cuts with two quadruple rows are covered. This is a given-cut result, not a cut-existence assertion.

## Eight ordinary colours

Defer two marks from each quadruple. For h≤12 these choices can be arbitrary. Keep both original quads as double rows, plus the unchanged singleton rows. The retained h'=h−4 marks have excess two; the A guard holds as all retained multiplicities are at most two. The count of pure A triples satisfies p≤2, because these pure triples lie on just the five points outside the two quads. Three pair-linear triples cannot fit on five points: the first two require at least five points and any third has at most one point in common with each.

At h=9 use the pinned [local h'=5 k2 A/W lemmas](https://github.com/nicogarrr/erdos-19-efl-n15/blob/eed82e896c2c0af818f87dad734a4380bf47cb6c/appendices/n15-m79-fano-and-one-sided/low-crossing-cuts/h3-h5-two/PROOF-H345-K2.md); their bound is satisfied since q+h'=9−p≥7. The five marks are rainbow and the four reserves have distinct colours and W endpoints with one mark-reserve fusion. At h=10,11,12 apply [the local h'=6..8 k2 lemmas](https://github.com/nicogarrr/erdos-19-efl-n15/blob/eed82e896c2c0af818f87dad734a4380bf47cb6c/appendices/n15-m79-fano-and-one-sided/two-repeat-h6-h8/TWO_REPEAT_PROOF.md) with q+h'≤13. There is one fusion of marks from distinct rows, and all reserve colours are outside the mark palette and distinct at distinct W endpoints. In each case, after aligning the A and W hues, colour all genuine pure lines, retained lifts and precisely one genuine crossing pair per vacancy. Temporary unmarked copies of deferred W pairs are discarded.

### h=13: choose the four deferrals with the W palette

Here p=q=0 and there are no vacancies. Do not import the nine-colour W conclusion of the h'=9 k2 pin as an eight-colour lemma. Instead use the bundled W table: for every ordered pair of edge-disjoint perfect matchings (the complete quadruples), and every five distinct singleton marks outside those matchings, it selects two marks to retain in each quad and provides a proper eight-colouring of K8. Its nine retained marks occupy exactly eight hues, with the only equal pair in distinct A rows. Now use just the [eight-colour A absence-slot lemma from h'=9](https://github.com/nicogarrr/erdos-19-efl-n15/blob/eed82e896c2c0af818f87dad734a4380bf47cb6c/appendices/n15-m79-fano-and-one-sided/two-repeat-h9/H9_PROOF.md), in its base slot pattern with two double rows. This gives the same eight ordinary hues as above.

The W table is indexed by the second perfect matching and the singleton-mark mask. By permuting W, the first perfect matching can be fixed to 01/23/45/67. Its stabilizer has size 384; all 60 second matchings avoiding its edges form two orbits. In each orbit, distinguish five singleton marks from the twenty edges outside the full quads, in unordered form. The independent checker validates 534 and 1,992 distinct singleton-set orbits; their orbit masses are 15,504 each, exactly the size of the respective labelled domains. For every representative it checks both retained submatchings, properness on all 28 W edges, exactly eight retained hues, and the one fusion in different A rows. The 2,526 literal strings, not the cyclic search, prove this local assertion.

## Four special matchings: a checked crossing lemma

Both original quadruples cover W, so the only crossing pairs lie in the five other A rows. Let s denote the number of singleton rows and v=5−s the number of vacancies. The crossing graph after ordinary reserves is K5,8 with the following deletions:

- in singleton row a, the two W endpoints of its mark;
- in vacant row a, its one reserve endpoint, different from all other reserve endpoints.

For hue i, where 0≤i<4 in the auxiliary indexing, its deferred lift bans its two W endpoints. It bans no active A row. The four W bans form two edge-disjoint matchings of two edges each. The abstract lemma checks every such pair, every set of s distinct singleton marks outside the four deferred marks, and every v-element set of reserve columns. It deliberately does **not** require the singleton marks and four deferred marks to be completable to the two full quadruples; it proves a superset of the crossing cases needed here. It also does not assume any choice or freedom in the W points supplied by the ordinary palette lemmas.

The h8 auxiliary König argument cannot be used unchanged: at h≥10 there are fewer than four reserve columns, so its four distinct omissions in the reserve set cannot even be designated; and the dummy-edge renaming does not impose either forbidden W neighbour of a singleton row. We instead certify the following schedule. For each active row and each of four hues a record gives a W endpoint, or no edge. Independent checks require:

1. each used edge belongs to the genuine unreserved graph, and avoids the two banned W points for its hue;
2. the chosen edges at each hue have distinct W endpoints, and no crossing edge occurs twice across hues;
3. each active A row has exactly three edges left, and each W point has at most three edges left.

These tests are precisely sufficient: each hue is a matching avoiding its deferred lift, and the remaining graph is bipartite of maximum degree three. Use hues 8..11 for the lift-plus-matching groups and 12..14 for the bipartite remainder. With the ordinary eight hues this proves the theorem.

### Exhaustion and replay of the crossing lemma

Order W edges lexicographically on points 0..7 for masks in the binary/table certificates. Normalize the first deferred two-edge matching to 01/23. Its W-permutation stabilizer has size 192. There are 181 second two-edge matchings disjoint from it as **edge sets**; they form seven orbits under that stabilizer. The logical rotation or permutation of a deferred hue simply relabels the corresponding column of the schedule. For each normalized type and s, select the unordered set of singleton marks in C(24,s) ways, and the reserve set in C(8,5−s) ways. Vacancy rows are identified by their reserved W endpoint (unique), and singleton rows by their marked pair (unique), so no information about the five actual A rows is lost. An arbitrary valid reindexing back to those actual rows preserves every checked edge condition.

The independent reader reconstructs all these orbits using the stabilizer of both deferred matchings. It checks the selected representatives and their orbit masses using the exact permutations, and checks that the mass in each of the 35 type/s bands is C(24,s)C(8,5−s). It then consumes exactly one literal schedule per representative, with no search calls and no trailing records. The result is 219,883 checked crossing schedules and total mass 1,409,240 in the normalized-type domains. These counts are abstract crossing data, not 15-point geometries.

The companion 12 literal 79-line colourings check transport to actual A=0..6 and W=7..14 labels, every ordinary reserve, the four special matchings and the final residue. They are controls, not the exhaustive evidence, which is the two checked finite domains plus the pinned local palettes stated above.
