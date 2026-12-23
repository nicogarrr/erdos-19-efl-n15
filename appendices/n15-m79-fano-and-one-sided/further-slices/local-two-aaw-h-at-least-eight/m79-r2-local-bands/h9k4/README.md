# h9/k4 m79 r=2 kit

`PROOF.md` covers a given cut, all p+q=2 distributions and all three AAW intersection types. The 735 labelled A plan rows use windows [0,210), [210,420), [420,630), [630,735). Exactly 40 use one deferral. The 108 literal base controls and six directed-reserve controls are not a census. Both the exact W four-comparison guard and the p=2 3211111 A-side supplement are included.

```sh
sha256sum -c SHA256SUMS
python a2_domain_check.py
xz -dk a2-witnesses.bin.xz
c++ -O3 -std=c++17 a2_verify.cpp -o /tmp/h9-k4-av
/tmp/h9-k4-av a2-domain.txt a2-witnesses.bin
python w_palette.py
python w_guard4.py
python planner.py > /tmp/h9-k4-plans && cmp plans.jsonl /tmp/h9-k4-plans
python verify.py --fixtures fixtures.jsonl --witnesses witnesses.jsonl
python verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl
python negatives.py
```

`planner.py --start I --stop J` makes half-open windows; use the same flags in `verify.py --plans WINDOW`. The A certificate can be regenerated via `python a2_domain.py`, C++17 `a2_produce.cpp` and its arguments `a2-domain.txt OUTPUT`. Optional literal fixture producers use PySAT 1.9.dev27. Rebuild in a scratch directory to preserve the original inputs and receipts.
