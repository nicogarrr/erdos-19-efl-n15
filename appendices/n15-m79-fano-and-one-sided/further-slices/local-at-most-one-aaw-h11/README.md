# Complete h=11 given-cut band for the pure 79-line case

Let X be a 15-point finite linear space with exactly thirteen triple lines and all other lines pairs. Suppose X has a specified cut A|W with |A|=7 and |W|=8. Let h be the number of triples with one point of A and two of W, r the number with two points of A and one of W, and k the number of AWW occurrences beyond the first in each A row. If h=11 and r=0 or 1, then X admits a proper 15-colouring. This supplement covers every arithmetic profile and every compatible arrangement of the pure triples and possible AAW; the pure counts obey p+q=2−r. It does not assert existence of any such cut or any whole-line-case classification.

| Included slice | Profiles | Original reviewed ZIP SHA-256 |
|---|---:|---|
| k=4 and 5 | 9 | `e433991ea41cea42e1249c423c7b1aeac92088b249e04b3c46a0fca78a9f3dd2` |
| k=6 | 6 | `3d976e51cd7e47104cd3c2a3a42bb6cebcd6d13cc9de6da0f6845ffb3948ddd8` |
| k=7, 4421000 | 1 | `eec878cd5ccfeefe6d319baf0c61b04f5dc5d30fffc221e825a5d2a30e865c8f` |
| k=7, 4331000 and 4322000 | 2 | `207106c0986b584c580764091912d1c6565c28032061dd1a35c64c224db14ce3` |
| k=7, 3332000 | 1 | `af5dc13105666862f7c010665e06883204f8d135a62bb7b3beba18c4718396a6` |
| k=8, 4430000 | 1 | `a0391e7a86103b3e259505a1ff369ad14a41575d40a301bd8354bbe88d8f92fa` |

The six `bands` directories reproduce all files of those ZIPs without edits. Each contains its own scope, proof and replay. Each A row has at most four marks because those W pairs are disjoint. The number of occupied rows is therefore between three and seven, so 4≤k≤8. `profiles.py` independently checks all twenty profiles. These are counts of row profiles, not a census of complete finite linear spaces.

The prerequisite directories contain the three earlier public deposits at immutable revision `eed82e896c2c0af818f87dad734a4380bf47cb6c` of https://github.com/nicogarrr/erdos-19-efl-n15, with the original source, tables and verifiers. The h=11 proofs use the stated W2 and W3 palette lemmas, not the A terms of those deposits. W1 is bundled as in the h=9–10 supplement. The h=11 modules supply the A checks they depend on, the specialized W tables, and the full 15-colour witnesses for the exceptional 3332 branch and for 443. The individual replay counts refer to auxiliary domains and cannot be added as counts of complete spaces. No private audit report is required.

## Offline replay

Use a POSIX shell, Python 3 (standard library, without `-O`), a C++17 compiler, sort and sha256sum. `sh replay.sh` checks the package manifest, runs fresh generation and verification of all six band bundles, and verifies the three earlier W prerequisite deposits against their literal tables. No network, external solver, login or checkout is required. `sh replay.sh --local` runs the same fresh checks for the h=11 bundles but checks the previously deposited tables by hash only. A full replay may take several minutes. `python3 profiles.py` checks the arithmetic scope separately.
