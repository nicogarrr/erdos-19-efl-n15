# F1: six triples and ten quadruples

A finite linear space on 15 points with exactly one quintet, six triples, ten quadruples and no larger line has a proper 15-line-colouring. There are 34 lines, of which 17 are genuine pairs. The complete census has 2,120,029 canonical geometries: 2,120,028 at z=0 and one at z=1, where z counts points on no long line. There is one corresponding key in the supplied frozen-v31 crosswalk, `034/00/6.10.1.0.0.0.0.0.0.0.0.0.0`. The z=1 case is proved but not in that crosswalk. This certification does not cover any other profile.

## Proof method

Delete all six triples and restore their corresponding pair lines. This produces a member of the complete census at (t,q)=(0,10), with 5,021 parent orbits (5,012 at z=0 and 9 at z=1). Exact parent coverage is a dependency: the previously independently checked high-q archive SHA-256 `1e1eff869515715d223f20a0ba0c8d7420e1b3ee5315015daadafa388346552a` has the full augmentation ladder and the identical parent data. This uses all parent z; deletion need not preserve z.

Conversely, the parent graph of genuine pair lines supports exactly the restorations obtained by choosing six edge-disjoint triangles. Triangles may share a point, but cannot share a pair. An isomorphism of parents carries every eligible triangle pack to an eligible pack and produces an isomorphic child. See `PROOF-Q10-DENSE.md` for the vertex-star branching and safe parity cutoff of the standard Python enumerator. Its proof also applies to this k=6 extension. The C++ producer branches on eligible edges instead. The Python coverage test independently branches on all triangles through a vertex, generates the child canonical signatures and requires exact set equality, with no duplicate target signatures allowed. Ten contiguous windows cover all 5,021 parents and yield 2,359,788 packs before orbit deduplication (counts from different windows cannot be summed to get a number of orbits).

Separately, the Python literal verifier constructs every line of every witness geometry and checks all pairs have exactly one owner, the line colours are in the palette, and all colours at each point differ. It requires 222,603,045 pair-owner checks and 205,642,813 point-colour checks. Together with exact equality to the independently generated canonical coverage set, the two verifiers establish the claim. Producer and receipt files alone are not a proof.

## Fixed input and replay

Extract the tar and place the four numbered compressed witness parts beside the unpacked files. The parts are slices of one xz stream; concatenate in suffix order before decompressing. Use Python 3.10 or newer with assertions enabled (no third-party packages), Bash, GNU coreutils and xz.

```sh
sha256sum -c PACKED-SHA256SUMS-T6
cat r17-t6q10-witnesses.tsv.xz.part-{01,02,03,04} | xz -dc > r17-t6q10-witnesses.tsv
sha256sum -c SHA256SUMS
bash replay-q10-t6.sh
```

Complete compressed stream SHA-256 `45d8019b815ad7501bd7339ad2769b797f3ab7ce3e05397f4df0c3e05c4aa79a`; uncompressed TSV `f247b559dfe758e58a8be7fdad60ba62dd217407c94811c1a8d4024208376642`. The replay can run with two processes and writes transient intermediate data to scratch. No C++ compiler or colour search is needed to verify it.
