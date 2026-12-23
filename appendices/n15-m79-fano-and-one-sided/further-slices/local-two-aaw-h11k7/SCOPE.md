# Two AAW, h=11, k=7: local 15-colouring for a given cut

Take fifteen vertices and thirteen pair-linear triples. Add as genuine two-point lines every pair not owned by a triple. This gives 79 lines. Fix a partition into A (seven vertices) and W (eight vertices). Assume exactly two triples of type AAW and eleven of type AWW; consequently there are no pure triples. For an A point let its row size count its AWW triples, and put k equal to the number of AWW triples minus the number of occupied A rows. If k=7, then four rows are occupied and three are empty. Every row has size at most four, so the only nonincreasing seven-entry profiles are 4421000, 4331000, 4322000 and 3332000. All four are covered here. The exceptions can be disjoint, share an A point, or share a W point. No further assumption on the given cut is used. Then the lines admit a proper colouring in at most 15 colours.

This is a conditional local statement. It does not assert existence of such a cut, cover other (h,k) pairs, or close the full fifteen-point problem. The arithmetic check in `verify_scope.py` checks the list of profiles, not existence of a cut or a colouring of each pack without the profile proofs below.

- [Composition and replay](COMPOSITION.md)
- [4421000](4421000/README.md)
- [4331000](4331000/README.md)
- [4322000](4322000/README.md)
- [3332000](3332000/README.md)
