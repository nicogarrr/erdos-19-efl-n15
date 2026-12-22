# Erdős #19: three quintets forming a path
At order 15 with exactly three quintets, maximum line size five and two distinct secancies, let the three entries of a signature count triples meeting all three private parts, according to the three private points of the central quintet. Their sum is τ.

**Complete: distinct-secant F3 path.** Every order-15 finite linear space with maximum line size five, exactly three quintets, and those quintets meeting along a path at two distinct intersections has a proper line colouring with at most 15 colours. This does not cover the triangle of three quintets at three distinct intersections or settle Problem #19.

| Signature | Proof coverage |
| --- | --- |
| τ ≥ 3 | The base path proof and controls in this directory. |
| τ = 2, (0,1,1) | The complete (0,1,1) construction in this directory. |
| τ = 2, (0,0,2) | [Complete two-triple active-row appendix](../n15-f3-path-002-complete/README.md). |
| τ = 1, (0,0,1) | [Complete one-triple appendix, including (3,3)](../n15-f3-path-001-cuts/README.md). |
| τ = 0, (0,0,0) | [Complete zero-triple appendix](../n15-f3-path-000-cuts/README.md): structural cuts for one or more one-exterior central quadruples; with none, precolouring cases or the same-wing crossed block, mixed-wing clique or shared one-diagonal diamond. The independent local classifier counts patterns, not complete spaces. |

Check `SHA256SUMS`. Extract `producer-replay.zip`; run a specific `*-control.py` with Python 3 from the extracted directory containing `erdos19-n15-F3-disjoint-control.py` and compare with the paired receipt. Copy files from `extensions/` alongside that helper before running extension controls. Their expected totals, in order (0,1,1) final, (0,0,2) one-per-wing and (0,0,2) late double-wing and factor witness, are 2,191, 2,506, 2,276 and 2,097. Executable controls accompany the mathematical proofs and are not exhaustive colour tables. The consolidated archive also preserves the separate corrected single-secant proof; it is not part of the path argument.
