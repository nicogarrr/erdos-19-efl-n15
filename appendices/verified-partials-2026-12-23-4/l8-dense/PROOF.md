# Exactly eight long lines, maximum size four, at least six quadruples
Exact scope: linear spaces on 15 points whose lines of length >=3 number exactly eight, every such line has size 3 or 4, Q=6,7,8 of them are quadruples and the remaining 8-Q are triples. Long-line support 11..15. Support <=10 covered by known Hindman theorem and is not included in this count. No claim for q<6 or any unrestricted EFL theorem.

## Finite coverage
Same exact shared-point encoding and canonical augmentation as companion L7-MAX4-MIXED. C++ source here independently implements the elementary augmentation: to introduce line n, choose mutually disjoint existing shared-point subsets on which to insert the new index; then add pairs between new index and any subset of the remaining eligible old rows. Shared degree cannot exceed four, so forbid adding a new pair to an old row already degree four, and forbid more than four selected new-line shared points. These are necessary hereditary conditions and delete nothing in the intended family. Canonicalization uses the multiset of sizes of incident shared-point sets as a line signature, maps signature groups to sorted positions, and exhausts permutations within each group. Every actual collection has a predecessor (delete last line index and drop resulting singletons) and is produced by some augmentation after permuting old indices. Equal canonical masks imply isomorphism; every isomorphism preserves all signatures. The retained quotient is exact.

C++ pruned collection orbit counts n1..8: 1,2,5,16,72,520,6840,168489; n8 augmented candidates=1690279. For each representative C, a size-vector mask b specifies which lines are quads, the others triples. If shared degree d_i=4, row i must be quad. The private counts are a_i=size_i-d_i, and total support=|C|+sum a_i. Retain support11..15 and at least six quads. Canonicalize b under the full stabilizer of C, by minimum transformed mask. Every stabilizer permutation preserves signatures, and every signature-preserving permutation is explicitly checked. These are all private vectors exactly once modulo that stabilizer. Independent implementation crosscheck of n7 max4 (all nonzero quad counts) gives 191363, identical to companion Python enumeration and Burnside count. No separately generated full n8 canonical set is claimed.

Totals Q6=260133, Q7=48425, Q8=3679, together 312237. The complete unfiltered mixed L8 max4 domain with support11..15 contains 3671096 representatives (only Q6..8 solved here; Q1..3 overlaps other high-line-count results). Counts are normalized geometric representatives, not new global register keys, and earlier scoped overlap may occur.

## Positive witnesses
All 312237 have literal proper 15-colour witnesses, 312236 on deterministic greedy DSATUR seed0, one on the second attempt; no unresolved or negative cases. Separate Python checker verifies exactly 105 pairs once per geometry = 32,784,885 pair owners, full 15-colour range and point hue incidences. No negative solver result is used.

## Reproduce
Python 3, C++17 compiler; sufficient free space for raw output in the tens of MB.
```sh
g++ -O3 -std=c++17 efl8qcount.cpp -o efl8qcount
./efl8qcount 8 6 > efl8q6plus.in 2> efl8q6pluscount.log
g++ -O3 -std=c++17 efl8greedy.cpp -o efl8greedy
./efl8greedy 8 < efl8q6plus.in > efl8q6plus.out 2> efl8q6plus.log
python3 verify_efl8_dense_literal.py efl8q6plus.in efl8q6plus.out > efl8q6plusverify.log
```
For the full mixed denominator only, run efl8count.cpp compiled and invoked with N=8 without emit argument. The same program with N=7 gives the independent denominator crosscheck from earlier theorem. See efl8count.log and efl8verify7.log.
