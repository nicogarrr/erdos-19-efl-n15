# Pure m79: at most one AAW triple for z=2 and maximum triple degree 3

Let a 15-point finite linear space have 13 triples and no larger line. Suppose exactly two points lie on no triple (`z=2`) and the maximum triple degree is 3. Then there is a 7|8 cut `A|W` for which at most one triple has two points in `A` and one in `W`.

The degree sum on the 13 supported points is 39, so every supported point has degree three. After removing the two isolated points, the incidence graph has 13 points and 13 triple vertices, all of degree three. Linearity is equivalent to any two triple vertices having at most one common neighbour. The graph is simple and bipartite with the vertex roles distinguished, so these incidences recover the triple system exactly. Completing each unowned pair to a two-point line gives the original linear space. No connectedness hypothesis is imposed.

`genbg` enumerates these bicoloured incidence graphs up to role-preserving isomorphism. The checker validates sizes, incidence degrees and linearity on every row, restores the two isolated points, and searches all seven-subsets until it finds an AAW count of zero or exhausts the possible cuts. It then checks the witness count again by a separate vertex loop. It found **2,036 classes**: 2,034 with minimum zero and two with minimum one. The included TSV gives one seven-point shore and the exact minimum for each row.

For the reversed orientation, regenerate with the triple vertices first and the points second. Since both parts have size 13 and degree 3, both invocations have the same parameters; reversing the role assignments transposes the incidence matrix. Linearity is equivalent to the absence of a 4-cycle, which is symmetric between roles. After swapping the reversed result back, fixed-role canonical labelling gives exactly the same set of 2,036 distinct classes. This is a second orientation of `genbg`, not a different library.

## Replay

Use nauty 2.7r3 (`2.7r3+ds-1` in Ubuntu Jammy), C++17, Bash, Python 3 and gzip. Defaults are `nauty-genbg` and `nauty-labelg`; set `GENBG` and `LABELG` for other executable names. Run with assertions enabled:

```sh
sha256sum -c SHA256SUMS
bash replay-z2.sh
```

The ordered, fixed-role canonical graph6 set has SHA-256 `5de32850fe8dd09be47b7be9cc3aa1e63c869b058f9bc470e9f519a001e19f86`. No other `z` or maximum degree is claimed here. The bound is on the number of AAW triples, not a signed colouring predicate or a new line-colourability result.
