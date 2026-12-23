# Q=5, z=1, exactly two disjoint quintets

T=0..10 are 15-colourable. T>=11 is impossible in this orientation by the pair budget (see the disjoint argument in f2-secant-q5-z1-t11-readme.md, excluding all T>=11 by the same capacity bound). No secant claims or additional whole v31 keys are made here.

Run `python3 check-disjoint-q5-z1.py` (without -O, with the unchanged constructor alongside it) and compare stdout against replay-q5-disjoint.txt. The verifier uses nine normalised assignments of private points to the five quadrilaterals. It includes the optional lifted triple on the sole free exterior pair.
