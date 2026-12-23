# Scope and replay: the local 79-line h11/k4 result

Given a 7|8 cut in a 15-point linear space with exactly 13 triples and all other lines pairs, suppose that eleven triples are AWW and two are AAW. Suppose the AWW row excess is four, so all seven A rows are hit. Then the 79 lines admit a proper colouring with at most 15 colours. The two AAW triples may be disjoint or meet in one point on either side of the cut. There are no pure triples in either part.

This result concerns **a cut already satisfying those hypotheses**. It neither forces such a cut to exist nor closes either whole 79-line class. The 735 planning rows are labelled A-side projection inputs, not a census of 15-point spaces. The twelve base witnesses and four matching controls are literal checks of examples, not the proof of coverage.

## Proof dependency

`README.md` proves the new deferral, W factorization and matching steps. It uses only the already audited A-side extension for ordinary profiles 2211111 and 3111111 (nine slots), and 3211111 (ten slots). Both possible patterns of the two exceptional A projections, disjoint or adjacent, are needed. The [pinned h9/h10 appendix](https://github.com/nicogarrr/erdos-19-efl-n15/blob/9d079f24ac0c95125a421580156dd3fd6919fef4/appendices/n15-m79-fano-and-one-sided/further-slices/local-two-intersecting-aaw-h9h10/README.md) identifies the checked A tables and the disjoint supplement. The three ordinary profiles used here require no four-singleton hue guard.

## Reproduction

Run from this directory, with Python assertions enabled:

```sh
sha256sum -c SHA256SUMS
python planning.py > planning-replay.jsonl
cmp plans.jsonl planning-replay.jsonl
python verify.py fixtures.jsonl witnesses.jsonl
(cd matching-controls && python check.py)
```

Expected: 735 plans in four windows (210, 210, 210, 105), twelve valid 79-line colourings, and four additional matching controls. The joint control has W7={14} and a W6 endpoint {7} of the second special lift, both covered by the same first matching. The four-row Hall argument is proved in `README.md`; it is not asserted on the basis of a fixture.

The checks above need only the Python standard library. Optionally, with PySAT 1.9.dev27, `python produce.py fixtures.jsonl > witness-replay.jsonl` regenerates the twelve witnesses. Verify that file with `python verify.py fixtures.jsonl witness-replay.jsonl`. W hues are chosen by enumerating the relabelings of the explicit XOR factorization, without a solver. PySAT is used for the A-side and final bipartite colouring of the examples only.
