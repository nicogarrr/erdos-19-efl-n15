# Erdős Problem #19: Partial Results on 15-Point Line Colouring

Author and contact: **Nicolás Iglesias García** ([nicoiglesiasgarcia10@gmail.com](mailto:nicoiglesiasgarcia10@gmail.com)). See the [authorship manifest](AUTHORSHIP.json).

## Paper and related work

- [Version 0.29 on Zenodo](https://zenodo.org/records/25584985) · DOI `10.5281/zenodo.25584985`. The deposit contains the manuscript, its source and the analytic B0 supplement. The B0 result is a cut transition, not a full colouring theorem.

- [Version 0.29 reproducibility packages](https://github.com/nicogarrr/erdos-19-efl-n15/releases) (`repro-v0.29`, MIT): **q7** checks in Lean a 15-colouring given the specified exact-two W-common cut with `(p,r,h,q)=(4,2,0,7)`; it does not prove that the cut exists. **F2** independently replays the order-15 case of two intersecting quintets, maximum line size five, with all sixteen opposite-side pairs on exact three-point ABW lines. Neither package settles the full 15-point case or Problem #19.

- [Version 0.18: LaTeX source](releases/v0.18/README.md) · [Zenodo PDF and DOI](https://zenodo.org/records/25547335).

- [Version 0.15: manuscript, source, evidence and scope](releases/v0.15/RELEASE-NOTES.md) · [PDF](releases/v0.15/Erdos-Problem-19-v0.15.pdf) · [SHA-256 manifest](releases/v0.15/MANIFEST.json). This is a partial-results release, not a solution of Problem #19.

- [Recorded version 0.11 on Zenodo](https://zenodo.org/records/25528456) · [version DOI](https://doi.org/10.5281/zenodo.25528456) · [all versions](https://doi.org/10.5281/zenodo.25513084).
- [Erdős Problems: #19](https://www.erdosproblems.com/19) · [Erdős Problem a Day: #19](https://erdosproblemaday.com/problem/19).
- The [earlier combined report](https://doi.org/10.5281/zenodo.25511479) also discussed #64. The separate [#64 reproducibility repository](https://github.com/nicogarrr/erdos-64-gyarfas) concerns a different problem.

- [Version 0.13 manuscript source and exact evidence appendix](appendices/n15-v013/README.md). The 15-point case remains open.

## Statements

A **linear space** here is a finite point set with lines of size at least two, such that each distinct pair of points lies on exactly one line. A line colouring assigns distinct colours to any two intersecting lines. Call a line **large** if it contains at least three points.

Let S be a linear space on 15 points.

1. If S contains a line L of size 7 that meets no other large line, S admits a line colouring with 15 colours.
2. If S contains two disjoint lines A and B of size 6, S admits a line colouring with 15 colours. If the three points outside A ∪ B lie on one line, 14 colours suffice. That line may also contain a point of A, a point of B, or both.

There is no extra rank or critical-core hypothesis. The same upper bounds hold for linear hypergraphs with these line configurations (with lines of size at least two): add a 2-line for each uncovered pair, apply the statement, and restrict the colouring. Pair completion adds only 2-lines and therefore preserves both hypotheses. These are partial results for the Erdős–Faber–Lovász conjecture, not a proof for every 15-point space.

## 1. An isolated line of size 7

Put Q = V(S) ∖ L. Pair coverage and isolation imply each line meeting both sides is a pair {a,q}, with a in L and q in Q. Hence the crossing pairs form K(7,8), and the lines entirely in Q form a linear space on 8 points. Let z count the points of Q on no large Q-line. A point counted by z is on exactly seven Q-lines, all pairs. Any other q is on at most six Q-lines: the Q-lines through q partition the other seven points by their non-q parts, and one part has size at least two.

**Case z ≤ 2.** By the established 8-point EFL case, colour the lines of Q using a palette of 8 colours contained in the final palette of 15. For z = 2, give L the colour on the free Q-pair joining the two points counted by z. For z = 1, use the colour of any Q-pair through that point; for z = 0, use any colour. L is disjoint from all lines in Q, so this is proper. For every crossing pair {a,q}, discard the colour of L and the colours already at q. When q is counted by z, the colour of L is already used at q and at most seven colours are discarded. Otherwise, at most six Q colours and the colour of L are discarded. Each list therefore has size at least 8, the maximum degree of K(7,8), so Galvin's bipartite list-edge-colouring theorem finishes the colouring.

**Case z ≥ 3.** The union of the large Q-lines has at most 8 − z ≤ 5 points. Three large lines would have union size at least 3 + 3 + 3 − 3 = 6 since each pair of lines intersects in at most one point. Thus Q has at most two large lines. Along with isolated L, the intersection graph of the large lines is a disjoint union of paths, including isolated vertices. The following elementary interval construction applies.

For a linear space on n points whose large-line intersection graph is a union of paths, label the points by the residues 0 through n − 1 so that each large line is a consecutive interval, consecutive large lines along a path share their endpoint, and different paths use disjoint intervals. To do this, list each path's large lines in order and put their shared point between successive intervals. A middle line's two shared endpoints are distinct: otherwise the two nonconsecutive neighbouring lines would meet. Nonconsecutive lines do not meet, so this places exactly one label per point of each component. Append the other points. Colour a pair {i,j} by i + j modulo n, and a large interval starting at s with r points by 2s + r − 1 modulo n. If a pair at i has that interval's colour, its other endpoint is the reflection 2s + r − 1 − i in the same interval, hence the pair cannot exist as a 2-line. Pairs through one point have distinct colours. Two meeting intervals of lengths r and r′ have colour difference r + r′ − 2 modulo n, which is strictly between 0 and n because their union has r + r′ − 1 points. This proves the interval colouring and completes the isolated-line proof. This branch does not use any large census or the preprint's support bound.

## 2. Two disjoint lines of size 6

Write I = A ∪ B and Z = V(S) ∖ I, with |Z| = 3. Apart from A and B, each line has at most one point of A and at most one point of B. Give A and B two distinct reserved colours and let P be the other 13 colours.

**First stage.** Precolour the lines containing at least two points of Z. There is one if all three points of Z are on a common line; otherwise there are three, one for each pair of Z. In the latter case those three lines intersect pairwise. Give these lines different colours, prioritizing the reserved colours for lines wholly in Z: use up to two reserved colours on those lines, with any third needing an ordinary colour. Give every preline meeting I a distinct ordinary colour. This is a proper partial colouring.

**Three stars.** Process the points z of Z in any order. The z-star consists of the as-yet uncoloured lines through z, each of which meets I in one or two points and contains no other point of Z. Write s for the number of points of I used by prelines through z and t for the number of ordinary colours on those prelines. The star has at most 12 − s lines, since two lines through z have disjoint non-z supports. Delete those t colours from P to obtain P_z. Since the prelines through z have disjoint non-z supports and at most one pure outside preline uses an ordinary colour, s ≥ t − 1. Thus |P_z| = 13 − t ≥ 12 − s. Also t ≤ 2, so |P_z| ≥ 11.

For each line of the z-star, further forbid the colours of earlier coloured lines that meet it. This costs at most four colours of P_z: at each of the line's at most two points in I, each of the other two outside points belongs to a unique line through that inner point. Lines A and B use reserved colours, and prelines through z were already handled. Conversely, a given colour of P_z is forbidden on at most six z-star lines. It appears on at most one line of each earlier star and at most one preline in total. Each of those at most three lines can meet at most two of the current star lines, via its at most two inner points. Consequently any nonempty subset of up to seven star lines sees at least seven allowed colours, and any subset of at least eight star lines sees all of P_z. In both cases the union of allowed lists is at least as large as the subset. Hall's marriage theorem supplies a distinct allowed colour for every line of the star. The colouring stays proper as each star is added.

**Remaining pairs.** The only uncoloured lines are pairs across A and B. They form a bipartite graph of maximum degree at most six. At an endpoint, at most three already-coloured lines meet Z, one per outside point at most, so the lists of ordinary colours on remaining pairs have size at least 13 − 6 = 7. Galvin's theorem finishes.

**14 colours when Z lies on one line.** Use 12 ordinary and two reserved colours. If the sole preline is wholly in Z, use a reserved colour on it, so every star has at most 12 lines and starts with a 12-colour palette. If it meets I, colour it with an ordinary colour, so every star starts with 11 colours and has at most 11 lines. In either case each list still has at least seven colours before Hall, and the bound of six forbidden star lines per colour remains valid. The final lists have at least 12 − 6 = 6 colours, so Galvin again finishes. The proof permits the preline to meet either or both of A and B.

## Sources, credit and scope

- [Erdős Problem #19](https://www.erdosproblems.com/19), for the full statement. [Kang, Kelly, Kühn, Methuku and Osthus, *A proof of the Erdős–Faber–Lovász conjecture*](https://annals.math.princeton.edu/2023/198-2/p02), for all sufficiently large orders, not a numerical cutoff.
- [Kirchweger, Peitl and Szeider, SAT 2023](https://drops.dagstuhl.de/storage/00lipics/lipics-vol271-sat2023/LIPIcs.SAT.2023.13/LIPIcs.SAT.2023.13.pdf), Theorems 5 and 14, for the established EFL(8) case and context on small orders. No census from this paper is needed by the second proof.
- [Galvin, *The List Chromatic Index of a Bipartite Multigraph*, Theorem 4.1](https://kostochk.web.illinois.edu/math581/galvin.pdf). [Borodin, Kostochka and Woodall, Theorem 3](https://doi.org/10.1006/jctb.1997.1780) gives the stronger endpoint-dependent form, not needed here.
- [Araujo-Pardo and Vázquez-Ávila, *A note on the Erdős–Faber–Lovász Conjecture*](https://arxiv.org/html/1605.03374), for the prior arithmetic sum-colouring mechanism used in the interval argument. We make no priority claim for the structural cases.
- [Varadarajan, Zenodo v2, Theorems 3.6–3.8 and 4.1](https://zenodo.org/records/24989186), for the anchored list-colouring approach and the separate claim for 15-point spaces with a line of length at least 8. The proofs here do not use that preprint's large computations or its separate support bound.

## Check the examples

From the root of this repository run `python3 verify_examples.py`. It checks all 105 point pairs, line uniqueness through a pair, colour ranges, no repeated colour at a point, and the stated structural hypothesis for each of five JSON examples. The examples cover both branches of the isolated-7 proof, the 15-colour disjoint-sixes case, and both pure and mixed 14-colour cases. They are not a census or the basis of either proof.

AI tools assisted research, exposition and checking; the arguments were independently cross-checked. No prize claim is made. The two structural proofs above are not claimed as proof-assistant certified; the separate q7 Lean result has the scope stated under Paper and related work.

## Computational appendix on 13 points

[The eight complement profiles with 53 lines](appendices/n13-m53/README.md) give a separate computational replication, with 385,435 checked colourings. The structural proofs above concern 15 points. The majority profile on 13 points is outside this appendix, so this is not a proof of the full 53-line case.

## A 15-point precolouring test

[The 82-line star-recolouring fixture](appendices/n15-star-recolouring/README.md) separates local Hall tests from global extension of a fixed precolouring. It gives an exact six-line repair for one fixture, not a new general structural case.

## New verified order-15 partial results

The following packages contain separate claims, proof notes, checks, and manifests. A scoped exclusion or case does not close the problem.

- [Intersecting sextet and quintet](appendices/n15-w5-secant/README.md) ([reproduction package](appendices/n15-w5-secant/reproduction.zip)).
- [Exactly three concurrent quintets](appendices/n15-f3-concurrent/README.md) ([reproduction package](appendices/n15-f3-concurrent/reproduction.zip)).
- [Three quintets forming a path: complete distinct-secant F3 root](appendices/n15-f3-path/README.md) ([reproduction package](appendices/n15-f3-path/reproduction.zip)).
- [Unique sextet with at most six other long lines](appendices/n15-w9-at-most-six/README.md) ([reproduction package](appendices/n15-w9-at-most-six/reproduction.zip)).
- [Unique sextet with exactly seven smaller long lines, at least four quadruples](appendices/n15-w9-seven-qge4/README.md) ([reproduction package](appendices/n15-w9-seven-qge4/reproduction.zip)).
- [Refinement of the F3 path signature (0,0,2)](appendices/n15-f3-path-refinement/README.md) ([reproduction package](appendices/n15-f3-path-refinement/reproduction.zip)).
- [W9: complete check through seven smaller long lines](appendices/n15-w9-at-most-seven/README.md).
- [F3 path: complete signature (0,0,2)](appendices/n15-f3-path-002-complete/README.md).
- [F3 path: complete signature (0,0,1), including (3,3)](appendices/n15-f3-path-001-cuts/README.md).
- [F3 path: complete signature (0,0,0)](appendices/n15-f3-path-000-cuts/README.md).
- [Two quintets, dense quadruple bands: Q ≥ 9 v31 crosswalk, proofs and replay controls](appendices/n15-f2-dense-q9-plus/README.md).
- [F2: two disjoint quintets and 0–15 transversal triples as the only exterior long lines](appendices/n15-f2-disjoint-m00-m15/README.md), with arbitrary torso and both private-defect bands audited.
- [F2: exactly two disjoint quintets and 16 transversal triples, with every private point on at least two transversals](appendices/n15-f2-disjoint-m16-defect-le3/README.md).
- F2: exactly two disjoint quintets and 17 transversal triples as the only exterior long lines, with arbitrary torso. The [private defect at most three](appendices/n15-f2-disjoint-m17-defect-le3/README.md) and [some private defect four or five](appendices/n15-f2-disjoint-m17-defect-high/README.md) proofs are complementary.
- [F2: exactly two disjoint quintets and 18 transversal triples as the only exterior long lines, with the defect-two-centre amendment](appendices/n15-f2-disjoint-m18/README.md).
- [F2: exactly two disjoint quintets and 19 transversal triples as the only exterior long lines, with the Hall amendment](appendices/n15-f2-disjoint-m19/README.md).
- [F2: exactly two disjoint quintets and 20 transversal triples as the only exterior long lines](appendices/n15-f2-disjoint-m20/README.md).
- [F2: exactly two disjoint quintets and 21 transversal triples as the only exterior long lines](appendices/n15-f2-disjoint-m21/README.md). The [Erdős Problem a Day review update of 22 December 2026](https://erdosproblemaday.com/submission/x4pka7) reports verification of this exact case by the written argument and by the reviewer's separate exhaustive check of 268,956 configurations. The overall submission remains PARTIAL; the update does not link the reviewer's code or receipts.
- [Full distinct-intersection three-quintet triangle: union proof and 39-core proof without an exterior census](appendices/n15-f3-triangle-interior-39/README.md).
- [F3 triangle: exterior and private-core cuts, including seven private triples with five, six or at least twelve exterior long lines](appendices/n15-f3-triangle/README.md).

## Fixed v31 order-15 register

[Canonical files and exclusion checks](appendices/n15-register-v31/README.md): 2,167 input keys, 76 audited promotions, 76 separate impossibility exclusions, and 2,015 residual arithmetic keys.

[Additional analytic F2 bands](appendices/n15-f2-disjoint-analytic/README.md): the high-defect m=16 no-lift case and the separate one-lift m=18–23 case.

## Verified partial update — 23 December 2026

[Reproduction archive, scoped statements and checksums](appendices/verified-partials-2026-12-23/README.md): disjoint F2 with 19 transversals and R=0/1 (4,080 checked completions), B1 h7–12 finite replay evidence, even-parity free-colour selection, an explicit R2 control and the standalone Lean completion-absorption lemma. These are partial results, not a proof of m79, n=15 or general EFL.

[Second verified partial update, 23 December 2026](appendices/verified-partials-2026-12-23-2/README.md): all 115,124 patterns with at most six long lines positively checked (independent denominator and replay); ordinary W bank q=5–8, 177,480 labelled completions; and five normalized h0 cross-stage witnesses. Neither the general n=15 theorem nor m79 is claimed.

[Third verified partial update, 23 December 2026](appendices/verified-partials-2026-12-23-3/README.md): fixed-core all-parity detachment selection bound, analytic dense pure triples t=32–35, two exact mixed L7 families (191,363 + 240,337 positive representatives with reproducible witness digests), ordinary W bank q=0–8 and h1 cross stage. The mixed-L7 union depends on prior theorems; no general EFL or m79 claim.

[Fourth verified partial update, 23 December 2026](appendices/verified-partials-2026-12-23-4/README.md): all pure quadruple spaces on 15 points (47,761 representatives), dense mixed L8 Q6–8 (312,237), pure t31 hybrid proof, and exact F2 disjoint m19 R4–10 scoped computation packages. Count units distinguish literal checks from symmetry coverage; no general EFL or all-F2 claim.
