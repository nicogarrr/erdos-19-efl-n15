# Verified partial research update 2 — 23 December 2026

Nicolás Iglesias García; AI-assisted research, implementation and independent cross-checking. Continuation of the earlier dated [partial update](../verified-partials-2026-12-23/README.md). These are scoped partial results concerning 15-point linear spaces; no claim that m79, order 15, EFL or the prize question has been fully resolved.

## At most six long lines — a finite theorem extending beyond pure triple packs

**Statement:** every linear space on 15 points whose lines of length at least three number at most six is properly line-colourable with 15 colours. Sizes of long lines are unrestricted. A complete linear space has exactly one line owning each pair.

A geometry is determined up to isomorphism by the incidence sets of its points shared by at least two long lines and its vector of private-point counts. Distinct shared-point incidence sets intersect in at most one line-index; the sum of shared and private point counts is at most 15, the remaining points being isolated in the long-line family. The included generator exhausts the possible incidence sets and private counts modulo the permutations of line indices. A distinct implementation verifies the denominator using adjacent-transposition orbit BFS and Burnside counting.

Results by number L of long lines:

| L | patterns | symmetric certificates | explicit colourings |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 |
| 1 | 13 | 13 | 0 |
| 2 | 66 | 66 | 0 |
| 3 | 282 | 282 | 0 |
| 4 | 1,425 | 1,424 | 1 |
| 5 | 10,244 | 10,238 | 6 |
| 6 | 103,093 | 103,073 | 20 |
| Total | 115,124 | 115,097 | 27 |

The symmetric construction labels points injectively in the cyclic group of order 15; each long line is invariant under reflection in its assigned centre, intersecting long lines have different centres, and uncovered pairs receive their midpoint. Properness follows from invertibility of 2 and reflection invariance. The embedded C solver searches for certificates; the Python code independently verifies every returned certificate, or verifies an explicit proper colouring of all lines with exactly 105 pair owners. Thus no UNSAT claim is required for the theorem. All 115,124 patterns were positively verified in the initial run and a fresh independent replay. The distinct denominator program returned 115,124 again. The successful replay also verifies the three fixed-colouring obstruction controls and the Fano example; these controls are not counterexamples to EFL.

Reproduce in `reduction-l6/` (Python 3 and a C compiler):
```sh
python3 reductiontopack-l5-l6.py > fresh.log
# compare all output except nondeterministic elapsed runtime
diff <(sed '/^elapsed /d' reductiontopack-l5-l6-replay.log) <(sed '/^elapsed /d' fresh.log)
python3 verify-reduction-l6-denominator.py > denominator-fresh.log
cmp reduction-l6-denominator.log denominator-fresh.log
```
For the remaining ReductionToPack goal, cases with seven or more long lines are **not** eliminated by this theorem.

## W-bank G0 for q=5–8: all labelled eight-point pure triple packs

The generator exhausts all increasing-index subsets of the 56 triples with disjoint pair masks. Each selected triple pack is completed by uncovered pairs; a separate literal check verifies that all 28 pairs are owned exactly once, all colours are in 0..7, and all incident lines have different colours.

| q triples | labelled packs | S8 orbits | maximum number of colours used in greedy witnesses |
|---:|---:|---:|---:|
| 5 | 84,000 | 7 | 8 |
| 6 | 70,560 | 6 | 7 |
| 7 | 22,080 | 4 | 7 |
| 8 | 840 | 1 | 4 |
| Total | 177,480 | 18 | |

Every one of 177,480 geometries passed, with deterministic witness-stream hashes; a fresh replay was byte-identical. An additional compact representative bank gives 18 literal packs, completions and colourings, with BFS orbit coverage using the adjacent transpositions. The separate analytical proof for q=7/8 uses the leave graph and elementary Hall conditions. This certifies the ordinary G0 bank, not additional rainbow/cyclic mark guards or a Lean compiler integration. An eight-point EFL result was already known; this is a reproducible finite bank for the present reduction, not a novelty claim for EFL(8).

Reproduce in `w-g0/` with Node.js 18+:
```sh
node verify-w-g0-q5-q8.js > fresh.log
cmp fresh.log w-g0-q5-q8.log
node verify-w-g0-orbits.js
```

## H0 cross stage: five literal normalized witnesses

The cut sizes are 7 and 8, exactly two AAW exceptions and zero AWW. Name the exceptions (X0,w0),(X1,w1); the cross graph omits their four edges. Normalize a matching of seven reserve edges to (i,i), with w0=7. With exactly one common A point the second contact is at 1 or 3 modulo the stabilizer; with a common W contact there is one normal form; with disjoint exceptions the second contact is at 0 or 4 modulo stabilizer. The five included literal tables exhaust these normal forms. For each, the two special matchings avoid the respective exception, and five 7-edge matchings exactly partition the 35 remaining cross edges. The verifier checks 5/5 tables, all 52 genuine cross edges, disjointness and endpoints. This finite transport evidence does not instantiate the A/W bank hypotheses in Lean or assert closure of general R2.

Run `python3 verify-r2-h0-cross-tables.py` from h0-cross.

## Integrity
Run `sha256sum -c SHA256SUMS`. The current theorem and check descriptions take precedence over shorthand in source comments. All files here are intended as research artefacts; respective algorithms were developed and independently checked using AI assistance. No external referee acceptance or priority over unspecified independent research is claimed.
