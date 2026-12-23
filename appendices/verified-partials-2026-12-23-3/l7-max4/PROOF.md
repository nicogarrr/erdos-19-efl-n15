# Seven long lines, maximum length four, at least one quadruple
Exact scope: linear spaces on 15 points whose lines of length >=3 number exactly seven, of sizes 3 or 4, with at least one quadruple, and whose long-line support has 11..15 points. Support <=10 is a separate known Hindman theorem, not counted here. No claim for max sizes 5/6 or other long-line counts, or general EFL.

## Completeness of finite enumeration by canonical augmentation
Index the seven long lines. A space is encoded by a collection C of subsets of line indices of cardinal >=2 recording shared points, and a vector a of private-point counts. Distinct members of C intersect in at most one index; this is exactly pair-linearity for the shared points. Add a_i private points of line i and 15-|C|-sum(a_i) points on no long line. Every pair not owned by a long line is a two-point line. This gives the full geometry, and the representation is complete up to permutations of the long-line indices.

Given C for n old line indices, all extensions to n+1 are obtained as follows. Choose a set of mutually disjoint members S of C whose points also belong to the new line. Insert the new index into those S. Then choose an arbitrary subset of the remaining old indices (not occupied by any selected S), adding one pair {i,n} for each selected old index. This operation preserves pair-linearity. Conversely, delete the new index from any pair-linear collection on n+1, dropping subsets of cardinal <2. The points containing the new index either reduce to a member of C or to a singleton, and the old index sets of these points are disjoint by pair-linearity. Thus every extension arises. Starting at the empty collection, the process is exhaustive by induction even after orbit reduction, since deleting a new index and then renaming the old indices commutes with extension.

For canonicalization use signatures of each index, the sorted multiset of cardinalities of incident shared-point subsets. Every isomorphism preserves all signatures. The canonical image is the lexicographically least sorted sequence of bit masks among permutations which put signatures in ascending order. Conversely equal canonical images give an isomorphism; hence retaining a single representative is exact. Counts n=1..7 of shared-collection orbits: 1,2,5,16,72,592,10808; n7 has 114642 augmented candidate collections. The n<=6 counts agree with the prior independent L<=6 denominator.

For a fixed C, deg_i is the number of its shared points incident on row i. Enumerate private counts a_i>=max(0,3-deg_i) with sum a_i<=15-|C| and deg_i+a_i<=4. Retain at least one line of size4 and total support 11..15. Normalize private vectors under the full stabilizer of C, by choosing the lexicographically smallest vector across its orbit. Every stabilizer permutation preserves signatures, and every signature-preserving permutation is explicitly checked for fixing C. Thus one representative per geometry orbit is counted, with complete coverage. This gives 191363 normalized geometries in the stated scope. Private-vector orbit counts are independently checked using Burnside's lemma on the shared-collection stabilizers: along each permutation cycle the line sizes (and private counts) must be equal, so count all admissible cycle assignments and divide the sum of fixed-vector counts by the stabilizer order.

## Positive witness solver and checks
The C++ solver fills every geometry using greedy DSATUR on the line intersection conflict graph: pick an uncoloured line maximizing the number of blocked hues, then degree and deterministic tie-break. Try the smallest available hue first; if that run fails try a deterministic pseudorandom order. A failure is not counted as a proof. All 191363 patterns were positive: 191288 on seed0, 75 on seed1. Each full witness is separately checked by rebuilding the 105 owned pairs, palettes 0..14 and point incidences from the literal line set. The Python verifier is a separate implementation and checks every literal emitted colour sequence against its geometry and all 105 pairs. Counts are isomorphism classes in the defined domain, not the entire n15 problem.

## Reproduce
All scripts use Python 3 and a C++17 compiler; sufficient free space for about 37 MB of raw output. Run in directory containing sources:
```sh
python3 efl7count.py efl7max4.in > efl7count.log
g++ -O3 -std=c++17 efl7greedy.cpp -o efl7greedy
./efl7greedy 8 < efl7max4.in > efl7max4.out 2> efl7max4.log
python3 verify_efl7_literal.py efl7max4.in efl7max4.out > efl7verify.log
python3 efl7burnside.py > efl7burnside.log
```
No claim of a Lean proof, independently repeated orbit generation, or peer-review certification.
