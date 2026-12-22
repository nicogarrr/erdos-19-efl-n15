# EFL(15), max5/F3: distinct triangle with exactly three exterior long lines

Candidate for independent audit, 22 December 2026.

**Theorem.** Let a linear space have 15 points and exactly three lines of size five, with three distinct pairwise intersections, and no larger lines. If exactly three non-anchor lines of size three or four meet the complement of the anchors, then the space has a proper line colouring with 15 colours. The number of private transversals is unrestricted.

This is an exact computation on marked incidences. The companion verifier generates concrete positive colourings and checks them directly. It reads no prior catalogue, external solver result, or smaller-order theorem.

## 1. Marked geometry and private representatives

Call the anchors Q_i for i=0,1,2, the private points B_i, and the intersection of the two anchors other than Q_i by j_i. Let E be the three points outside their union. Label B_i by 3i,3i+1,3i+2, j_i by 9+i and E by 12,13,14. A non-anchor line meets any anchor in at most one point. If it contains j_i and avoids E, it can meet only B_i among the remaining points and can take at most one of them. Thus the only long lines avoiding E are private transversal triples. They form a partial Latin square of order three, via (a,b,c) in the private coordinates. At most one c appears in each cell (a,b), and a symbol cannot repeat in a row or column. The verifier generates the 11,776 labelled partial Latin squares by filling cells with a symbol or leaving them empty.

An anchor-preserving permutation consists of a permutation of the indices of the B_i, independent bijections of these blocks, the induced permutation of the j_i, and any permutation of E. These are all possibilities, since the blocks and the coupled singletons are determined by the anchors. The verifier takes the smallest bit mask in each orbit of the 1,296 interior actions. For a representative T, its stabilizer is the interior actions preserving T, times the six permutations of E. Exterior candidates are the three- and four-point sets meeting E, each anchor in at most one point, and each triple of T in at most one point. After the long lines are fixed, all uncovered pairs form genuine two-point lines.

## 2. Exact three-mark coverage

Fix T and its stabilizer H. Identify each exterior candidate by its numeric point bit mask. For each mark g let r(g) be the least member of its H-orbit. The verifier records a transporter taking r(g) to g and its inverse. To enumerate a triple of marks, put first a mark having the least one-mark orbit representative among the three, and transport it to that representative f. The remaining two marks are kept in ascending order (g,h). They can still be changed by the subgroup fixing f; normalize by taking the least sorted pair of their images under that subgroup.

If g or h also belongs to the one-mark orbit of f, that alternative mark could be normalized first. For each such alternative, take its stored inverse transporter to put it at f and normalize the two other images under the subgroup fixing f. The chosen sorted pair must be no larger than either alternative. This tests all possible choices of a mark from the least one-mark orbit. The outcome is independent of the transporter, because two ways to map a chosen first mark to f differ only by an element fixing f. Thus the retained triples are precisely the distinct lexicographic representatives. The code also tests that the three marks meet each other in at most one point, which along with the candidate filter ensures linearity. A repeated mark is excluded by this condition.

## 3. Construction and direct check

For each representative, put colours 0,1,2 on the anchors respectively and construct all remaining lines, genuine pairs included. Repeatedly select an uncoloured line with the largest number of different colours already seen among lines meeting it, breaking ties by the documented degree bucket and a deterministic generator rank. Assign a colour not seen there. If the candidate set is empty, restart from the three anchors using the next generator outputs. The code does not presume this greedy rule always succeeds. It rejects the case after 256 attempts without success. In this exact run, all 684,481 cases succeed on their first attempt except 26, which succeed on their second. The generator has a fixed seed for each private core and uses the standard mt19937 integer engine directly. Its outputs do not supply evidence: on every successful construction, a separate loop checks each colour range, checks that incident colours never repeat at a point, and checks that exactly the 105 distinct point pairs are covered.

| Private triples | Checked colourings |
|---:|---:|
| 0 | 1,315 |
| 1 | 9,084 |
| 2 | 46,443 |
| 3 | 136,219 |
| 4 | 218,421 |
| 5 | 181,439 |
| 6 | 74,772 |
| 7 | 15,167 |
| 8 | 1,479 |
| 9 | 142 |
| Total | 684,481 |

Completeness of representative generation and the direct checks establish the theorem by transporting colours to the original space. The proof does not assert a result for four or more exterior long lines.

To reproduce, compile with assertions enabled and run without arguments:

```sh
c++ -std=c++17 -O3 erdos19-n15-F3-triangle-three-exterior-control.cpp -o f3-triangle-three-exterior
./f3-triangle-three-exterior
```

The optional two integers restrict the private representative indices to a half-open interval for independent checks. They are not needed in the full replay. The degree bucket is the integer part of the line's conflict-graph degree divided by four; the low bits of an engine output rank remaining ties. If these scores tie exactly, the earlier line in the constructed list is used.
