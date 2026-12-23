# A certified 7|8 cut for the pure m79 unique-six-pencil slice, z=1 and u=2 or 3

Consider a 15-point finite linear space with 13 triples and no longer line. Suppose one point lies on no triple, exactly one point has triple degree six, and the only support point outside that point's pencil has triple degree two or three. Every class in this slice contains a 7|8 cut satisfying a certified unilateral or one-AAW predicate. The result is an existence statement for cuts, not a new colourability claim or a count of all qualifying cuts.

The [geometry census](https://raw.githubusercontent.com/nicogarrr/erdos-19-efl-n15/ea646d5186a9c2ab811a62d50a0a7d24a104f46c/appendices/n15-m79-fano-and-one-sided/further-slices/z1-unmatched-2-3/README.md) enumerates eight disjoint types with 3,988,185 classes in total. Its two traversals compare identical sets of orbits, using different constructions within the nauty/Traces package. The [cut proof and replay](signed-replay/README.md) use that geometry census and check one explicit seven-point shore for every row. [Two diagnostic controls](controls/README.md) check all 6,435 candidate shores each and illustrate the extra eight-colour transfer. The controls do not extend the census claim.

```sh
cd signed-replay
sha256sum -c SHA256SUMS
NAUTY_ROOT=/path/to/extracted/libnauty2-dev sh replay.sh
```

The supplied signed replay verifies the exact checksums of all eight regenerated geometry streams and compares the cut-checker receipts. The two diagnostic controls can be replayed separately with Python assertions enabled. This certificate does not cover multiple six-pencils, other unmatched degrees, other maximum degrees, or the rest of m79.
