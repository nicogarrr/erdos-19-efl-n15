# Order-15 register: frozen v31 cut

This cut starts with [2,167 arithmetic keys](base-2167.tsv) in the base disposition "Needs completion or external evidence". A key records the number of all lines, points off the long-line support, and the counts of long lines by size from 3 through 15. The [76 audited promotions](overlay-76-F3-W9.tsv) contain 30 F3 keys and 46 W9 keys. The separate geometric F3 and bounded unique-sextet predicates close those keys, not their entire families. The other 2,091 keys remain in the post-overlay arithmetic list before the necessary tests below.

Two elementary obstructions exclude 76 different keys, none among the promotions:

- **51** have a sextet and four quintets. The five lines have 26 point occurrences and at most ten pair intersections of size one. Their union therefore contains at least 16 points, impossible at order 15.
- **25** fail parity on the long-line support. Write h=15-z for its size, M for the number of remaining pairs within it, and E for the total incidence on even lines of size at least four. At an in-support point, the leave degree has parity h−1 minus the number of incident even long lines. If h is even, at least h−E points have odd leave degree, so 2M≥h−E. The excluded keys violate the bound.

This leaves **2,015 arithmetic candidate keys** in this frozen cut. Passing the tests does not show that a key is realizable, nor does eliminating a key constitute a colouring. These counts estimate neither the number of spaces nor a percentage of the conjecture proved. The exclusions do not change the underlying v31 workbook.

Verify the files with `sha256sum -c SHA256SUMS` and reproduce the counts, disjointness and pair arithmetic with `python3 verify.py`. This script verifies registry arithmetic and evidence labels, not the separate F3 and W9 colouring proofs.
