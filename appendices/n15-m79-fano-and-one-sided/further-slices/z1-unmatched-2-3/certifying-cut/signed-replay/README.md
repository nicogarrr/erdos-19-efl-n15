# Pure m79: a certifying cut for every unique six-pencil with z=1 and unmatched degree 2 or 3

Each 15-point geometry consists of thirteen pair-linear triples and the 66 otherwise unowned pairs. The six-pencil centre is 0, the six pairs (1,2), ..., (11,12) are its neighbours, 13 is the unmatched supported point, and 14 is off support. There is precisely one centre of triple degree six. The unmatched degree u is 2 or 3.

The complete set of geometry classes in this domain is the eight-stream census from `appendices/n15-m79-fano-and-one-sided/further-slices/z1-unmatched-2-3` in repository `https://github.com/nicogarrr/erdos-19-efl-n15`, git commit `ea646d5186a9c2ab811a62d50a0a7d24a104f46c`. The proof of geometry exhaustion and the independent alternative canonical traversal are in that appendix. This package reuses the pinned geometry streams, not their prior colouring conclusion. `pilot.cpp` is the published primary geometry enumerator, with its original input convention: leaves 0..11, unmatched 12, off-support 13, centre 14. The geometry file encodes only the seven non-pencil triples as bit masks on 0..12. The cut checker adds one to each non-pencil vertex label and prepends the pencil triples through 0 to use the label convention in this package. `geometry-source.SHA256` is the unchanged list of geometry TSV hashes from the upstream `GENERATED.SHA256`.

| u | Topology | Classes with a witness cut |
| --- | --- | ---: |
| 2 | C2 | 68,841 |
| 2 | P1P1 | 1,585,326 |
| 2 | P2 | 1,072,253 |
| 3 | C2P1 | 89,684 |
| 3 | C3 | 20,721 |
| 3 | P1P1P1 | 112,306 |
| 3 | P1P2 | 685,621 |
| 3 | P3 | 353,433 |
| | Total | 3,988,185 |

Each `wit-TOPOLOGY.txt` gives the decimal bit mask of one explicit seven-vertex A shore per geometry in pinned order. `verify_census.cpp` is independently written, derives all local data from literal triples by vertex, and does not use the search procedure. It checks mask size, vertex degree, all 39 distinct pair ownerships, stream lengths, sorted unique geometry records, and one accepted predicate per geometry. The result is existential for every row: checking a positive witness suffices and the checker is not a count of all qualifying cuts. For an alleged negative geometry the separate controls package `m79-z1-d6-cut-union-controls-r1.zip` instead checks all 6,435 cuts. No sample represents a larger class here.

Categories 1–4 in the verifier are published unilateral slices (base, two excess, three excess, four excess). Categories 5–8 are the published direct one-AAW low-crossing, h=8, h=9 and h=10 slices respectively. Category 9 is the published virtual eight-colour bridge table. Category 10 is the extra composition from the already-certified eight-colour local phases: h=6..8/k=2 and h=7..9/k=3, exactly one AAW, both endpoints touched, and T. See the transfer argument in `controls-and-transfers.md`. The census verifier always requires T for unilateral h=6..7/k=4. It does not rely on the optimistically relaxed interpretation or on a first stage using nine colours.

## Replay

Verify the archive manifest with `sha256sum -c SHA256SUMS`. Then run `NAUTY_ROOT=/path/to/extracted/libnauty2-dev sh replay.sh` (omit NAUTY_ROOT for a system installation). The published replay pins the Ubuntu Jammy amd64 `libnauty2-dev` version `2.7r3+ds-1`, SHA-256 `02148e8778906391e71c002c06525f6abfb7e96c0e624ee403180ce780dcd453`; matching alternatives can be judged by the pinned stream hashes. The replay compiles both programs, regenerates all geometry streams, compares checker receipts, then checks the upstream geometry hashes. The geometry files take about 130 MB and are not included. The literal witness files are included. `cuts.cpp` and `search.cpp` are provided for provenance and are never called by the verifier. To rebuild their witness streams, compile `cuts.cpp` in C++17 mode and run it with the geometry stream, desired witness path, and hole path. The verifier need not reproduce the producer search order to check the included witnesses.

No statement here covers z=1,d<=5, a unique pencil with u outside 2 or 3, or geometries with multiple six-pencils. This is a cut-specific result, not a claim of new colourability for a domain already coloured in the appendix, nor a whole m79 or Erdős #19 result.
