# Verified partial research update — 23 December 2026

Nicolás Iglesias García. AI-assisted research, implementation and independent cross-checking. This is a dated, reproducible record of partial results on Erdős Problem #19 (15-point line colouring), not a claim to have resolved EFL, n=15, m=79, or any prize problem.

## F2, disjoint quintet root, 19 transversals, R = 0 or 1
Exactly two disjoint lines A,B of size five; W is the complementary five-point set. No other line has size at least five. There are exactly 19 transversal triples (one point in each of A,B,W). R counts genuinely two-point W-to-(A union B) lines, not the total number of lines. All remaining long lines have type (1,0,2)/(0,1,2), (1,0,3)/(0,1,3), (1,1,2), or lie entirely in W. Let s,t,q count the first three types respectively. Then R=12-2s-3t-4q. The included generator checks all eleven possible (s,t,q) solutions for R=0,1. It fixes a distinguished extra long line up to the root permutations, applies necessary capacity bounds, enumerates stabilized representatives, all compatible 19-cell partial Latin grids, and all compatible W torsos, and completes each with the uncovered pairs.

The finite replay has **4,080 completions checked, 4,080 proper colourings**, all by greedy construction; zero unresolved and zero negative cases. The literal-check variant independently checks colour ranges, incident colour uniqueness at every point, and ownership of all 105 pairs on every completion, with identical output. Two agent implementations cross-checked the finite enumeration and output: the Python verifier separately checks representative witnesses and grid/torso totals; it is not a second complete enumeration of all positive-capacity representatives. Counts are completion units under this normalized domain, not globally nonisomorphic linear spaces.

Reproduce from f2-r01:
```sh
g++ -O2 -std=c++17 muse-audit-f2-m19-r01.cpp -o original
./original > fresh.txt
cmp fresh.txt f2-r01-replay.txt
python3 muse-verifica-r01.py fresh.txt > fresh-check.txt
cmp fresh-check.txt f2-r01-check.log
g++ -O2 -std=c++17 dots-f2-r01-literal.cpp -o literal
./literal > fresh-literal.txt
cmp fresh-literal.txt f2-r01-replay.txt
```
The fixed distinct colours on the disjoint quintets are sufficient for positive witnesses; a negative under that restriction would not establish an EFL counterexample. R outside {0,1}, the secant root, and the general F2 family are not claimed here.

## B1, transition from one to exactly two AAW triples: verified finite replay only
A 13-triple pair-linear pack on 15 points, cut A|W of sizes 7|8, exactly one AAW triple. Here h counts AWW, p counts AAA, q counts WWW, so p+h+q=12. The four programs in b1/h7, h8, h9, h10-12 and their pinned output logs were independently rerun, with exact byte agreement. Profiles by h=7..12: 16,16,15,9,3,1. The terminal q=1/q=2 units are partial marksets before WWW choices, whereas q=0 units are complete marksets; they must not be added as a number of linear spaces. The terminal search uses exactly three exchanges for h7–10, no surviving large-h terminals for h11–12. The intended theorem relies on normalization and completeness of the profile/owner-filter enumeration. This update records finite replay evidence, not an unconditional formal proof of B1, not a proof of colourability of the resulting cut, and not a completed universal m79 argument.

Run each directory's `python3 verify.py > fresh.log` and compare against `replay.log`. h7 may require substantial runtime. All code is supplied, so the checks are reproducible.

## General-order bounded-use selection
See [the exact max-flow argument](detachment/EVEN-GALE.md). The theorem guarantees a selection of free colours with capacities and (when m,z are even and m≥2D+2L−2) even column usage. The extension implication is explicitly conditional on the pure-exterior detachment criterion. No claim for unrestricted exterior hyperedges, odd z, or a full EFL proof.

## R2 control
The included 79-line JSON fixture is a single explicit verified 15-colouring of a 13-triple pack with a cut of type h=0,r=2. It is not a census or a proof of the remaining R2 guard, bank or extension obligations.

## Integrity
`sha256sum -c SHA256SUMS` from this directory. The scope statements above take precedence over shorthand in replay files. The code names retain provenance of independent AI-assisted research lanes; the researcher and author responsible for this deposit is Nicolás Iglesias García, and no claim of external peer review or priority over unspecified independent work is made.

## Completion absorption: standalone Lean theorem
[CompletionAbsorb.lean](lean/CompletionAbsorb.lean) is the exact source of the theorem
`completion_union_pairs_eq_iff`. For a family of triples and a family of pairs, adjoining the pairs to the core does not alter its completion **if and only if** every pair avoids containment in a triple. The exact source was independently compiled in Lean 4.37.1 by the formalization lane, exit 0, with axioms `propext`, `Classical.choice`, and `Quot.sound`. Reproduce from lean/ using the pinned toolchain and mathlib revision: `lake update` then `lake env lean CompletionAbsorb.lean`. This is a standalone combinatorial lemma, not a proof of the R2 bank premises or the complete extension. In particular, ordinary properness on real lines alone says nothing about virtual marks.
