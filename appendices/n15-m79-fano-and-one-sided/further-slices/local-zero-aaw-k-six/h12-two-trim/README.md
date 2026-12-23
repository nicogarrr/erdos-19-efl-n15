# h12/k6: two-trim, nine-colour W palette (v3)

A given-cut proof for 23 of the 32 feasible map deficit subcells at h12/k6. Version 2 corrected v1: the asserted all-eight reserve eligibility fails in retained shape 222211 with p=1,q=0. The proof now uses the bundled guarded W table and qualified A lemma in that case. Version 3 also absorbs original degree-one-mark endpoints of either deferred lift in hue 8, unless one of the vacancy reserves already hits them. See `PROOF.md` for both corrections.

```sh
sha256sum -c SHA256SUMS
bash replay.sh
```

The replay uses Python 3 without site packages and a C++17 compiler for the independent coverage check of the bundled W table. The representative window is [0,23); focused controls [0,2) exercise six low-mark W points and the singleton triangle exclusion. The literal controls use the unrepaired W palette, including the new guard when required. Labels are A=0..6 and W=7..14. PySAT is needed only for optional regeneration with `python produce.py fixtures.jsonl`. The `q0-guard/` component retains the independent auditor's original files and manifest; `guarded_q0.cpp` is an optional producer, not needed by the replay.
