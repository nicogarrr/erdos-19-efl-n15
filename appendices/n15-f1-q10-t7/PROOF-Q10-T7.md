# F1: seven triples and ten quadruples

On 15 points, assume exactly one quintet, seven triples, ten quadruples, and no larger line. All such finite linear spaces have a proper 15-line-colouring. There are 548,812 isomorphism classes, all z=0, where z counts points on no long line. Each has 32 lines. There is one corresponding key in the supplied frozen-v31 crosswalk: `032/00/7.10.1.0.0.0.0.0.0.0.0.0.0`. This certificate is for precisely this profile.

The proof uses the independently certified 5,021 parent orbits of (t,q)=(0,10), including all parent z, in the high-q archive SHA-256 `1e1eff869515715d223f20a0ba0c8d7420e1b3ee5315015daadafa388346552a`. Verify the parent's completeness in that archive. On deleting the seven triples and restoring their pairs, the result lies in the parent census. Conversely any seven edge-disjoint triangles of the genuine-pair graph of a parent reconstruct a unique child on those labelled points. Coincidence on a point is allowed and coincidence on a pair is forbidden. An isomorphism between parents carries all eligible packs across, so exact coverage of all 5,021 parent representatives suffices. See `PROOF-Q10-DENSE.md` for the proof of the triangle branch and its safe parity cutoff, as well as why the set of canonical signatures is a complete orbit invariant. That separate proof covers t≥8, not t=7; its method is used again here.

The C++ producer (`produce_q10_fast.cpp`, optional) branches by an uncovered edge, while the standard Python replay branches by all pairs of other endpoints through one vertex. The latter independently checks that every generated child is present; the coverage union insists that every supplied row is reached. The separate literal replay checks the canonical signature, all 105 point pairs and all colour incidences in every row. Only the Python replay and the previously certified parent are needed for verification; no C++ tool, network service or colour solver is needed.

## Replay

Use Python 3.10+, Bash, GNU coreutils and xargs, with Python assertions enabled. From the extracted source directory, after placing the literal witness file beside the scripts, run:

```sh
sha256sum -c SHA256SUMS
bash replay-q10-t7.sh
```

The original TSV witness has SHA-256 `3ab62d952e63e7bdc4698038d3f5e66b838bb44d62b69091641e409e9f7a9811`. The replay checks 10 contiguous parent windows and 10 contiguous target windows and compares the two resulting aggregate receipts against the supplied copies. The computations found 618,531 labelled packs summed over the parent representatives, 548,812 canonical classes in their deduplicated union, 57,625,260 checked pair owners and 51,588,328 checked point-colour incidences. Receipt text by itself is not a proof.
