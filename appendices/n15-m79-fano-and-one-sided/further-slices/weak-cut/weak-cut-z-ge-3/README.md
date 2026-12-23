# m79: a cut with at most one AAW when at least three points are isolated

## Statement and scope

Let H be a linear 3-uniform hypergraph with 15 vertices and 13 triples. Here linear means that each pair of points belongs to at most one triple. Let z be the number of vertices that lie in no triple. If z ≥ 3, there is a 7-element set A such that at most one triple meets A in exactly two points. Its complement W has size 8, so this is the weak bound #AAW ≤ 1. In particular the AAW triples are pairwise disjoint. Nothing here establishes a signed colouring predicate or covers z ≤ 2.

## Proof

The 13 triples use 39 distinct pairs of supported vertices. Since 9 vertices have only 36 pairs, at least 10 vertices are supported and z ≤ 5.

- **z = 5:** take the five isolated vertices and two supported vertices. Only the pair of supported vertices is eligible to give an AAW triple, and it belongs to at most one.
- **z = 4:** take the four isolated vertices and the three vertices of a triple. Every pair in A that lies in a triple is already owned by this triple, which is entirely in A. There are no AAW triples.
- **z = 3:** the support S has size 12. Define the shadow graph on S: two vertices are adjacent iff a triple contains both. Write r(v) for the number of triples through v. By linearity its shadow degree is 2r(v); hence 1 ≤ r(v) ≤ 5 and Σ r(v) = 39. It suffices to find a triple T and x ∈ S \ T with at most one neighbor in T, and then take A to be T, x and the three isolates. Every AAW triple then uses a pair {x,y} with y ∈ T, since no pair inside T can belong to a second triple. There is at most one such pair in the shadow, and it has at most one owner.

  First suppose some x has r = r(x) ≤ 2. Its shadow neighborhood N(x) has 2r points. Count the incidences of those points with all 13 triples. There are at most 10r incidences, since every neighbor has ternary degree at most 5. Exactly 2r of those incidences lie in triples through x: each such triple contributes its two other points. Therefore there are at most 8r incidences in the 13 − r triples not through x. For r = 1 or 2, 8r < 2(13 − r). Some triple T not through x thus contains at most one point of N(x), as desired.

  Otherwise all 12 supported vertices have r(v) ≥ 3. Let e(v) = r(v) − 3, so 0 ≤ e(v) ≤ 2 and Σ e(v) = 39 − 36 = 3. Consequently Σ e(v)² ≤ 5 (the maximal distribution is 2,1,0,...,0), and

  ```text
  Σ r(v)² = 12 × 9 + 6 × 3 + Σ e(v)² ≤ 131.
  ```

  Double counting incidences shows that the sum, over the 13 triples T, of Σ_{v∈T} r(v) is Σ r(v)². Some T therefore has Σ_{v∈T} r(v) ≤ 10: if all 13 sums were at least 11, the total would be at least 143. The shadow edges from T to the other 9 supported vertices number 2Σ_{v∈T} r(v) − 6 ≤ 14, since the 3 internal edges are counted twice in the degree sum. If each of those 9 vertices had at least two neighbors in T there would be at least 18 such edges. Some x has at most one neighbor, as desired.

This proves the stated weak-cut result in all possible cases with z ≥ 3. No computer enumeration or SAT proof is used.
