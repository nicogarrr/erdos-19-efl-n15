# r0/k6, two-trim subfamily at h9..11

This package is partial at k=6. It covers exactly the 150 baseline subcells satisfying the two-trim and retained-profile conditions of `PROOF.md`, not the other 59 at these h, and not h12 or h13. The numbers by h are 57, 45 and 48.

```sh
sha256sum -c SHA256SUMS
python -S verify.py
```

The verifier checks the cut, retained guard and profile, genuine reserves, both shores of Hall, and all 79 colours. `python produce.py fixtures.jsonl` optionally reproduces the literal examples with PySAT 1.9.dev27. Example windows are half-open [0,150), with A=0..6 and W=7..14. The exact boundaries of the pinned local palette lemmas are stated in the proof; the examples are not a census.
