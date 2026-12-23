# Pure m79: at most one AAW triple for z=1 and maximum triple degree 3

Let a 15-point finite linear space have 13 triples and no larger line. If exactly one point lies on no triple (`z=1`) and the maximum triple degree is 3, there is a 7|8 cut `A|W` such that at most one triple has two points in `A` and one in `W`.

Remove the isolated point. The supported points have degrees from one to three, and the 13 triple vertices have degree exactly three. The incidence graph has 14 point vertices and 13 triple vertices, with 39 edges. The absence of a 4-cycle expresses linearity, so `genbg` with the two roles distinguished enumerates exactly the required incidence classes. Restore the isolated point and put a two-point line on each pair not owned by a triple. This recovers the original spaces up to isomorphism. No connectedness hypothesis is imposed.

The checker validates the incidence data and tests seven-subsets of the 15 points, stopping early only when it finds the global minimum zero. It independently recounts AAW triples in the reported shore. The included TSV covers **729,322 classes**: 729,249 with minimum zero, and 73 with minimum one. A second complete `genbg` traversal with the triple vertices first, in 24 shards, yields the same class set. After swapping roles back and using fixed-role canonical labelling, the sorted graph6 stream is byte-identical to the canonical form of the bundled domain and contains no duplicates. This is a different orientation of the same generator, not a different library.

```sh
sha256sum -c SHA256SUMS
bash replay-z1.sh
```

Use nauty 2.7r3 (Ubuntu Jammy package version `2.7r3+ds-1`), C++17, Bash, Python 3 and gzip. Set `GENBG` and `LABELG` if the tools have different names. `bash replay-z1.sh --fixed` runs the literal and canonical checks on the included domain without regenerating it. The full reverse enumeration can take substantially longer. The exact ordered canonical stream has SHA-256 `b3b40a56aaacb636f644f9a2958bd8f61de066be2960dc92556b826e64e80972`.

This appendix covers only `z=1,d=3`, not any other support/degree pair, signed colouring predicates, or a line-colourability theorem.
