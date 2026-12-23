# Seven long lines, exactly two quintets
Exact scope: linear spaces on 15 points whose lines of length >=3 number exactly seven, exactly two quintets, and all other long lines are triples or quadruples, long-line support 11..15. Support <=10 is a separate known Hindman theorem. No claim of novelty across earlier overlapping subfamilies or of global EFL.

The exact shared-point collection augmentation and private-vector orbit enumeration in companion L7-MAX4-MIXED apply without change. Restrict size range to 3..5 and require exactly two of size 5. All 240337 compatible geometry patterns arise exactly once modulo permutations of line indices. A private-vector Burnside computation on the same exact C-representatives provides a separate count. Counts by number of quadruples among the five smaller long lines are 20720, 71413, 87737, 47622, 11733, 1112 respectively. Orientation breakdown: 199599 intersecting quintets, 40738 disjoint. Of the latter 413 satisfy the previously handled no-elevated-lines transversal+torso condition, and 40325 contain at least one elevated nontransversal; other prior overlaps may occur. These are geometric pattern counts, not counts of new register keys.

All 240337 patterns admit explicit 15-line-colour witnesses using the same greedy solver, all first deterministic seed, zero failures. The independent Python verifier checks each full witness, all 105 pair owners, range 0..14 and point hue incidences. No continuation of the solver after a negative/timeout would count as success.

## Reproduce
Python 3 and C++17; raw colour stream approximately 40 MB.
```sh
python3 efl7_f2_count.py efl7f2.in > efl7f2count.log
g++ -O3 -std=c++17 efl7greedy.cpp -o efl7greedy
./efl7greedy 8 < efl7f2.in > efl7f2.out 2> efl7f2.log
python3 verify_efl7_f2_literal.py efl7f2.in efl7f2.out > efl7f2verify.log
python3 efl7_f2_burnside.py > efl7f2burnside.log
```

## Mixed L7 union (conditional on prior published manuscript results)
For exactly seven long lines and at least one length >=4, split by maximum length. A line of length >=7 is covered by v0.27 Theorem thm:arbitrary-long(4). Max size6: at least two sextets by thm:two-sextets; sextet+quintet by the first headline theorem (including the disjoint and secant two-anchor cases and multiple anchors); unique sextet and no quintet by subsection "One sextet and at most seven smaller long lines". Max size5: at least three quintets by the third headline theorem; exactly one quintet already by v0.27 sec:v019-f1, its explicit first bullet "At most seven long lines, counting the quintet"; exactly two by this finite proof for support 11..15, Hindman for smaller support. Max size4 with at least one quadruple by companion L7-MAX4-MIXED finite proof for support 11..15, Hindman for smaller support. Hence the union covers all mixed L7 under the cited prior theorems. Pure seven triples are not included and remain a separate lane.

This statement requires acceptance of those exact prior results and the two new finite computations. No claim of an independently repeated shared-collection generation, Lean compilation, external peer review or whole EFL closure.
