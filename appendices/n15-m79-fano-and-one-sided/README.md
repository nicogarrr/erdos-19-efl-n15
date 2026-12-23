# Pure 79-line spaces: Fano and one-sided cut slices

Here a 15-point linear space has exactly 13 triples and no larger line, hence 79 lines. Every row below proves proper line colourability with at most 15 colours under its own hypothesis. The cuts need no assumption that a Fano plane exists or that it is absent. In a one-sided 7|8 cut A|W, each crossing triple has exactly one point in A. Write h for the number of crossing triples, h_a for the count at a point a of A, and t_A(a) for the number of triples entirely in A through a. The excess is the sum of max(0, h_a−1) over A.

| Hypothesis | Proof and replay |
|---|---|
| Seven of the triples form a Fano plane | [Fano subsystem, v2](fano/FANO_PROOF.md) |
| A one-sided cut, with at most one double row and all other rows singleton or empty | [At most one excess](at-most-one-repeat/ONE_SIDED_PROOF.md) |
| A one-sided cut, excess two and 6 ≤ h ≤ 8; if a row has three lifts, its point also lies on a pure A triple | [Two excess, h=6–8](two-repeat-h6-h8/TWO_REPEAT_PROOF.md) |
| The same excess-two hypothesis and pure-triple condition, with h=9 | [Two excess, h=9](two-repeat-h9/H9_PROOF.md) |
| A one-sided cut, excess three, h=8 or 9, and h_a ≤ 2 + t_A(a) at each A point | [Three excess, h=8–9](three-repeat-h8-h9/THREE_REPEAT_PROOF.md) |
| A one-sided cut, excess three, h=10, and the same local inequality | [Three excess, h=10](three-repeat-h10/THREE_REPEAT_H10_PROOF.md) |

The manifests in each directory cover the deposited files. The linked proof notes give verifier commands and distinguish literal colour checks of auxiliary orbit tables from the arguments that glue local colourings into a full space. The auxiliary counts are not censuses of full spaces. These results do not claim either whole m=79 key, unrestricted coverage of spaces without a Fano plane, or a solution to Erdős #19.
