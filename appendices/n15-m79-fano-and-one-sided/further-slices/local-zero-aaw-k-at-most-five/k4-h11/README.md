# r0/h11/k4: auxiliary A-pair transfer

The proof covers 3221111, 3311111 and 4211111 in their entirety. The existing pin supplies 2222111. Combined with the r0 h6..10 bridge, this completes the given-cut k=4 band. There is no claim about existence of the cut.

```sh
sha256sum -c SHA256SUMS
python planner.py > /tmp/h11k4-plans.jsonl && cmp plans.jsonl /tmp/h11k4-plans.jsonl
python w_palette.py
python verify.py
python verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl --expected 6
```

The full window of A-side plans is [0,1263), ordered by row profile and p. A chosen window [I,J) uses `python planner.py --start I --stop J > window.jsonl`, then `python verify.py --plans window.jsonl --start I --stop J --plans-only`. Data use A=0..6 and W=7..14. `verify.py` is solver-free. Optional witness regeneration uses `python produce.py fixtures.jsonl` with PySAT 1.9.dev27. The pinned A projection lemmas are dependencies for the proof, not assumptions that the two helper pairs are AAW. Both remain genuine A lines in the verified result.

The final `A plan PASS 6` line of `replay.txt` is a separate half-open window smoke test for [421,427); it is not a second count for the full domain.
