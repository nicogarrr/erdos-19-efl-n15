# All pure-quadruple linear spaces on 15 points
**Theorem (finite computational proof):** Let a complete linear space on 15 points have all lines of size at most four, with every non-pair line (if any) a quadruple. Then its lines admit a proper colouring with 15 colours. All support sizes are included, no smaller-order assumption. If Q=0, use cyclic midpoint in Z15 on K15. At a point each quadruple uses three distinct other points, so at most floor(14/3)=4 quadruples are incident. Summing gives 4Q<=60, hence Q<=15.

## Complete geometry enumeration
Represent each shared point by the set S of long-line indices through it; C is the collection of S of cardinal >=2. Distinct S intersect in at most one index, precisely pair-linearity. Each line i has d_i shared points so its private-point count is fixed 4-d_i. The total support is 4Q - sum_{S in C}(|S|-1), and the rest of the 15 points lie on no quad. Complete by all uncovered pairs.

Start with Q=0, C empty. For a new line choose mutually disjoint existing shared-point subsets S on which to insert the new index; then choose any subset of the remaining eligible old rows with d_i<4, adding a shared pair {i,Q} for each. The new row has at most four shared points. The resulting union increases by 4 minus the number of selected old points; discard it iff new support>15. Because all quads have fixed size four, this union test is hereditary under deletion of a line. Conversely, delete the new index from any legal collection, dropping resulting subsets of size<2. Every old extension point was either a shared point or a private point of one old row, and their row subsets were disjoint because each old line meets the new one at most once. The construction recovers every possibility. Thus induction from one representative per predecessor orbit is exhaustive, independently of any colouring or solver result.

## Exact canonicalization with bipartite graph individualization/refinement
The shared-point collection is incidence bipartite graph of line indices and shared points, with the two shores distinguished. All line vertices are initially one colour class and all shared-point vertices one class on their own shore. Repeatedly replace a colour by (old colour, sorted multiset of neighbouring colours on opposite shore), then compress signatures lexicographically on each shore. Partitions only refine, and every isomorphism preserves all classes and their numeric order. After stable refinement, if all line classes are singleton, map line labels to their ordered colour indices, sort the resulting incidence masks, giving a terminal encoding. Otherwise choose a minimum-size non-singleton line class (ties by its ordered colour ID), individualize each possible vertex into a fresh colour, refine recursively, and take the lexicographically smallest terminal encoding. Vertices in the same class having exactly the same neighbour set are twins: their transposition is an actual automorphism preserving the current partition, so branching once per such twin class is sound. Every branch family is mapped bijectively under any isomorphism, and equal terminal encodings imply isomorphism. Consequently the minimum over branches is a complete invariant. This is separate code from the earlier factorial signature quotient. Counts Q7 and Q8 agree exactly with independent earlier all-quad subdomains (842 and 3679).

Exact counts Q=1..15: 1, 2, 5, 15, 47, 181, 842, 3679, 10990, 16522, 11301, 3549, 581, 42, 4. Total 47761 (plus Q0 one geometry). Counts include all possible supports and no arithmetic-profile novelty is inferred without crosswalk. Prior scoped pure-quad results may overlap.

## Literal witness verification
Every Q>=1 class received a proper 15-colour witness using greedy DSATUR with a bounded deterministic restart seed sequence. First seed succeeded on 47760, one required seed5, zero unresolved or negative cases. A separate Python checker reconstructs each full linear space from its literal C,a, verifies colour range 0..14, unique incident hue at each point, and every one of 105 pairs per witness exactly once. It checks all 5,014,905 pair owners and 47761 witnesses, without relying on search internals. No UNSAT claim is required. This is exact finite family proof, not a solution to general order 15 or EFL; an independently rebuilt full Q1..15 orbit generator and external audit are separate.

## Reproduce
```sh
g++ -O3 -std=c++17 efl_pure4_count.cpp -o efl_pure4_count
./efl_pure4_count 15 emit > pure4.in 2> pure4count.log
g++ -O3 -std=c++17 eflpure4greedy.cpp -o eflpure4greedy
./eflpure4greedy 8 < pure4.in > pure4.out 2> pure4.log
python3 verify_pure4_literal.py pure4.in pure4.out > pure4verify.log
```
