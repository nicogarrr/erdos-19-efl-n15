# Full h11/k6 local extension for two AAW

**Theorem.** Take thirteen pair-linear triples on fifteen points and put a genuine line on every uncovered pair. Suppose a given 7|8 cut has exactly eleven AWW, two AAW, and AWW excess k=6. Then the 79 lines admit a proper colouring with at most fifteen colours. There are no pure triples (p=q=0). This is independent of the number of vertices outside triple support and includes all geometrically admissible disjoint, A-common and W-common exceptions. It does not assert existence of such a cut, or closure of an arithmetic key or of Erdős #19.

There are h−k=5 positive rows of AWW and two empty rows. Each positive row has at most four marks, disjoint in W. The positive entries, unordered, partition eleven into five positive parts with max four: 44111, 43211, 42221, 33311, 33221, 32222. Thus the following dispatch exhausts the theorem:

| A profile | Scope | Proof |
|---|---|---|
| 4411100 | All | `PROOF.md`, two disjoint W matchings + 128 contact choices and A Hall |
| 4321100 | Triple row exceptional | `wide/TRANSFER.md`, one-plus-one |
| 4321100 | Triple row nonexceptional | `wide/TRANSFER.md`, one-plus-two, W6 preabsorption and two reserved endpoints |
| 4222100, 3322100, 3222200 | All | `wide/TRANSFER.md`, one-plus-one |
| 3331100 | At least one triple row exceptional | `wide/TRANSFER.md`, one-plus-one; the original 333 A-common three-heavy subcase is also proved in `PROOF.md` |
| 3331100 | No triple row exceptional, outside the common-W star | `RESIDUAL-333.md`, one-plus-two with W6/W7 Hall split |
| 3331100 | No triple row exceptional, common-W K4+star | `RESIDUAL-333.md`, 630 complete normalized cases, all literally certified in `star333/` |

The 630 star inputs are not necessarily pairwise nonisomorphic. The proof reduces to all of these labelled representatives; no SAT UNSAT claims or solver completeness are used. Each archived colouring is checked directly on all 79 lines. The 128 W441 cells and 601,114 W-guard cells are local auxiliary domains, not counts of complete packs.

## Replays

Run `sh replay.sh` from this root to verify the manifest and all frozen proof data. Run `sh replay.sh --fresh` to rebuild the compressed A witness table and to regenerate the 630 literal star colourings. Optional fresh production needs a C++17 compiler and the `python-sat` version in `requirements.txt`. The standard-library checks of frozen certificates do not need a solver.
