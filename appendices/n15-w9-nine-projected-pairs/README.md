# W9 with nine projected pairs: minimum surplus zero or one

Let A be the unique sextet in a 15-point finite linear space, with all other lines of size at most four. Project lines meeting the nine-point exterior W in at least two points onto W. Write P for the number of pairs in this projected space and s(w) for the number of projected triples through w plus twice the number of projected quadruples through w.

For **P = 9**:

- Minimum s = 0 is [impossible](minimum-zero/proof.md), regardless of the lifts to A. This is an analytic exclusion, with an auxiliary replay and positive controls.
- Minimum s = 1 gives a [proper line colouring with at most 15 colours](minimum-one/proof.md), with no restriction on the number of anchor rows with at least two lifts. The finite step covers only projected pair sets and their decompositions: 2,925 cases, 415 with at least one decomposition and 1,080 decompositions total. The colour-extension argument is independent of a census of lift assignments or colourings of full spaces.

These statements do not settle P=9 with minimum s at least two, other values of P, or all W9 with at least two heavy rows.

```sh
(cd minimum-zero && sha256sum -c SHA256SUMS && python3 -I replay.py | diff -u replay-receipt.txt -)
(cd minimum-one && sha256sum -c SHA256SUMS && python3 -I replay.py | diff -u replay-receipt.txt -)
```

Original reviewed archive SHA-256 values: `9eb083ed3ac221268be82229b69df52209b4be50c11d83dd8fb10e8a8e08efbf` (minimum zero), `936f010b9c1863644ade8b40f995e3ff7718cf83cf7335779ce7e8cd8ab17df7` (minimum one).
