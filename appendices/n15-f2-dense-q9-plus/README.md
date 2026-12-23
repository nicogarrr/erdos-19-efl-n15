# Two quintets: dense quadruple bands at order 15

Let the finite linear space have 15 points, exactly two quintets (five-point lines), and no larger line. Write `Q` for the number of quadruples, `T` for the total number of triples, and `z` for the number of points on no line of size at least three. Both disjoint and intersecting quintets are allowed unless a note says otherwise.

| Hypothesis | Result | Proof |
| --- | --- | --- |
| `Q = 9, T <= 8` | 15 colours | [Both orientations](q9-full.md) |
| `Q = 10, T <= 6` | 15 colours | [T <= 5](q10-zero-five.md), [T = 6 and the disjoint reduction](q10-six-triples.md), [ordinary secant branch](q10-ordinary.md), [common BKW inequality](proof.md) |
| `Q = 11 or 12` | 15 colours; disjoint anchors cannot occur | [Dense proof](proof.md) |
| `Q >= 9, z >= 1`, or `Q >= 13` | No such space | [Incidence exclusions](exclusions.md) |

For secant anchors and `Q = 11, T <= 4`, the three alternate branches by `u`, the number of ABWW quadruples, are [u = 9](q11-u9.md), [u = 10](q11-u10.md), and [u = 11](q11-u11.md). The six exterior points give the bound `u + 3(11-u) <= 15`, so these branches exhaust that alternate argument. They add no new keys. The common list-edge-colouring result is Theorem 4 of [Borodin, Kostochka and Woodall](https://kostochk.web.illinois.edu/docs/old/jctb97bw.pdf).

The [frozen v31 crosswalk](v31-delta.tsv) lists 30 keys with `Q >= 9`: 24 are colourable if realizable, and six are impossible. This is not a census of spaces and says nothing about realization except for the separate witnesses. The result here does not assert `Q = 9, T >= 9`, `Q <= 8`, or all spaces with two quintets. The v31 register is unchanged.

## Reproduce the crosswalk

From this directory in the repository, run Python with assertions enabled:

```sh
sha256sum -c SHA256SUMS
python3 -I verify_v31_delta.py ../n15-register-v31
python3 -I verify_v31_delta.py ../n15-register-v31 --tsv | diff -u v31-delta.tsv -
```

The crosswalk checks the public arithmetic inputs, uniqueness and the proof bands. It does not check the mathematical proofs or prove realization. [Source provenance](REVIEWED-SOURCES.tsv) records the original reviewed note digests; `SHA256SUMS` covers the files as deposited here.

## Replay the separate controls

The [Q = 9](controls/control_q9.py) and [Q = 10](controls/control_q10.py) controls sample secant geometries and check complete colourings, including every pair owner and every point-colour incidence. Their pinned [Q = 9 output](controls/receipt_q9.txt) has 38,375 sampled geometries and 1,564,670 directed residual list checks; the [Q = 10 output](controls/receipt_q10.txt) has 38,051 and 1,214,954. These controls do not exhaust the full geometries, check the disjoint proofs, or replace the written arguments. Labelled exterior shape counts printed by the scripts refer to their small projected search, not to spaces.

The [Q = 12 program](controls/check-f2-secant-q12-realizability.py) produces [eight explicit colourings](controls/witnesses_q12.json) with 0, 1, 2 or 3 triples. The first three triple counts realize three of the frozen v31 keys; the three-triple example is outside that frozen cut. These are witnesses, not a census or a claim that the other keys are realized.

```sh
(cd controls && PYTHONHASHSEED=0 python3 -B control_q9.py) | diff -u controls/receipt_q9.txt -
(cd controls && PYTHONHASHSEED=0 python3 -B control_q10.py) | diff -u controls/receipt_q10.txt -
python3 -I controls/check-f2-secant-q12-realizability.py | diff -u controls/witnesses_q12.json -
```
