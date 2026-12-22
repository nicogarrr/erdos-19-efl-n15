# EFL(15), max5/F3: distinct triangle with exactly four exterior long lines

Candidate for independent audit, 22 December 2026.

**Theorem.** Let a linear space have 15 points and exactly three lines of size five, with three distinct pairwise intersections, and no larger lines. If exactly four non-anchor lines of size three or four meet the complement of the anchors, then the space has a proper line colouring with 15 colours. The number of private transversals is unrestricted.

This is an exact computation on marked incidences. The companion verifier generates concrete positive colourings and checks them directly. It reads no prior catalogue, external solver result, or smaller-order theorem.

## 1. Marked geometry and private representatives

Call the anchors Q_i for i=0,1,2, the private points B_i, and the intersection of the two anchors other than Q_i by j_i. Let E be the three points outside their union. Label B_i by 3i,3i+1,3i+2, j_i by 9+i and E by 12,13,14. A non-anchor line meets any anchor in at most one point. If it contains j_i and avoids E, it can meet only B_i among the remaining points and can take at most one of them. Thus the only long lines avoiding E are private transversal triples. They form a partial Latin square of order three, via (a,b,c) in the private coordinates. At most one c appears in each cell (a,b), and a symbol cannot repeat in a row or column. The verifier generates the 11,776 labelled partial Latin squares by filling cells with a symbol or leaving them empty.

An anchor-preserving permutation consists of a permutation of the indices of the B_i, independent bijections of these blocks, the induced permutation of the j_i, and any permutation of E. These are all possibilities, since the blocks and the coupled singletons are determined by the anchors. The verifier takes the smallest bit mask in each orbit of the 1,296 interior actions. For a representative T, its stabilizer is the interior actions preserving T, times the six permutations of E. Exterior candidates are the three- and four-point sets meeting E, each anchor in at most one point, and each triple of T in at most one point. After the long lines are fixed, all uncovered pairs form genuine two-point lines.

## 2. Exact four-mark coverage

Fix T and its stabilizer H. Identify each exterior candidate by its numeric point bit mask. For each mark g let r(g) be the least member of its H-orbit. The verifier records an explicit transporter taking r(g) to g and its inverse. To enumerate a family of four exterior marks, put first a mark having the least one-mark orbit representative among the four, and transport it to that representative f. The other three marks are kept in ascending order. Normalize the sorted remainder by taking its least image under the subgroup fixing f, sorting the three entries after each image.

If any of the three remaining marks also belongs to the one-mark orbit of f, it could instead have been normalized first. For each such alternative, use its recorded inverse transporter to put it at f and normalize the images of the other three under the subgroup fixing f. The chosen remainder must be no larger than any of these up to three alternatives. The transporter choice does not matter because any two maps carrying a chosen mark to f differ only by an element fixing f. The retained families are therefore precisely the lexicographic representatives of the unordered four-mark orbits. The code also checks compatibility of every pair of marks. Repeated marks are automatically excluded.

## 3. Construction and direct check

For each representative, put colours 0,1,2 on the anchors respectively and construct all remaining lines, genuine pairs included. Repeatedly select an uncoloured line with the largest number of different colours already seen among lines meeting it, breaking ties by the documented degree bucket and a deterministic generator rank. Assign a colour not seen there. If the candidate set is empty, restart from the three anchors using the next generator outputs. The code does not presume this greedy rule always succeeds. It rejects the case after 256 attempts without success. In this exact run, all 11,328,629 cases succeed on their first attempt except 124, which succeed on their second. The generator has a fixed seed for each private core and uses the standard mt19937 integer engine directly. Its outputs do not supply evidence: on every successful construction, a separate loop checks each colour range, checks that incident colours never repeat at a point, and checks that exactly the 105 distinct point pairs are covered.

| Private triples | Checked colourings |
|---:|---:|
| 0 | 18,236 |
| 1 | 182,539 |
| 2 | 959,833 |
| 3 | 2,627,249 |
| 4 | 3,733,576 |
| 5 | 2,691,454 |
| 6 | 947,152 |
| 7 | 156,599 |
| 8 | 11,414 |
| 9 | 577 |
| Total | 11,328,629 |

Completeness of representative generation and the direct checks establish the theorem by transporting colours to the original space. The proof does not assert a result for five or more exterior long lines.

To reproduce, compile with assertions enabled and run without arguments:

```sh
c++ -std=c++17 -O3 erdos19-n15-F3-triangle-four-exterior-control.cpp -o f3-triangle-four-exterior
./f3-triangle-four-exterior
```

The optional two integers restrict the private representative indices to a half-open interval. The supplied receipt is in the order of the full replay; it was assembled from six disjoint intervals covering all 39 private representatives. There is a fixed generator seed for each representative, so an interval gives the same rows as the full replay. The degree bucket is the integer part of the line's conflict-graph degree divided by four; the low bits of an engine output rank remaining ties. If these scores tie exactly, the earlier line in the constructed list is used.
