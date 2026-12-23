# Two complete given-cut bands for the pure 79-line case

Let X be a 15-point finite linear space with exactly thirteen triple lines and all other lines pairs. Suppose X has a specified cut A|W with |A|=7 and |W|=8. Let h be the number of triples with one point of A and two of W, r the number with two points of A and one of W, and k the number of AWW occurrences beyond the first in each A row. If r=0 or r=1, and h=9 or h=10, then X admits a proper 15-colouring. This supplement covers every arithmetic profile in those bands and every compatible arrangement of the pure triples and possible AAW. It does not assert existence of any such cut, cover other h, or settle either whole 79-line case.

| Cut | Included slice | Profiles | Original reviewed ZIP SHA-256 |
|---|---|---:|---|
| h=9, r=0 or 1 | k=2,3,4; p+q=4−r | 9 | `511a76172bd2a0ddb2426502ad7f9b12d6279492a5b562059cd4bf19775c4ac5` |
| h=9, r=0 or 1 | k=5,6; p+q=4−r | 7 | `d57a7f2b1dd9d66a445e13b371b13093f96cebbfe4db4674dc2a9fc98241f83d` |
| h=10, r=0 or 1 | k=3,4,5; p+q=3−r | 12 | `9f8003e2a04ebb30b902090f3787249cc24c113af61e61aaf611862bb910fd87` |
| h=10, r=0 or 1 | k=6,7; p+q=3−r | 7 | `0d91b6d7ffc3475070b006d1acc12a00e0529b464201bb758b350e291201833c` |

The band directories reproduce the payloads of those four ZIPs without edits. Each contains its own theorem statement, exact profiles, proof composition and replay. Each A row has at most four marks, since its W pairs are disjoint. The arithmetic minimum and maximum k are therefore 2 and 6 for h=9, and 3 and 7 for h=10. `profiles.py` independently checks the profile lists. A profile count is an arithmetic count, not a census of complete linear spaces.

The `prerequisites` directories contain the three earlier public deposits, at immutable revision `eed82e896c2c0af818f87dad734a4380bf47cb6c` of https://github.com/nicogarrr/erdos-19-efl-n15, with the original source, tables and checks. The new arguments use their stated W palette lemmas, not their A terms. No private audit report or tool-output material is required. The new A tables, W441, W44x and W433 checks and proof compositions are in `bands`. Individual replay counts describe their auxiliary domains; shared modules are not counted as independent results.

## Offline replay

Use a POSIX shell, Python 3 (standard library, without `-O`), a C++17 compiler and `sha256sum`. `sh replay.sh` checks the package manifest, replays the four band packages with fresh generation where provided, and verifies the three earlier W prerequisites against their literal tables. No external network, solver, login or repository checkout is required. By request, `sh replay.sh --local` regenerates and verifies all new band materials but checks the prior W prerequisite tables by hash only. A full replay may take several minutes depending on hardware. Use `python3 profiles.py` to check the arithmetic scope separately.
