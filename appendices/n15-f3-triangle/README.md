# Erdős Problem #19: partial F3 triangle results

Author: **Nicolás Iglesias García** ([contact](mailto:nicoiglesiasgarcia10@gmail.com)).

The [proof](at-most-three-proof.md) covers every order-15 linear space with exactly three quintets whose pairwise intersections are three distinct points, no longer line, and at most three further triples or quadruples. It proves a proper line colouring with at most 15 colours. It does not cover four or more additional long lines, any sextet (V6), or Problem #19 as a whole. The [distinct-secant path](../n15-f3-path/README.md) is separate.

The finite check is part of the proof, not a sample. It enumerates all marked incidence profiles of the stated sizes and verifies a colouring for each via nine reflection templates. The counts by number of additional lines are 1, 11, 118 and 1,749, respectively. They count marked profiles, not unmarked spaces up to isomorphism. Run `sha256sum -c SHA256SUMS` and `python3 at-most-three-control.py` and compare with the [receipt](at-most-three-receipt.txt).

An [independent Burnside count](at-most-three-independent-burnside.py) checks the enumeration domain. It averages fixed compatible sets from 373 legal marked lines over the full 7,776-element stabilizer of the three quintets, without using the original canonical fingerprints or reflection templates. Its [receipt](at-most-three-independent-burnside-receipt.txt) agrees with every count and size subdivision. This checks the domain; the original control checks the individual colourings.
