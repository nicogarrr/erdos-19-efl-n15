# h8/k3 r=2 audit kit

The candidate theorem and proof are `PROOF.md`. Includes all p+q=3 combinations and all AAW intersection types. The p=3 A certificate and q=3 W portfolios are byte-for-byte reused from h8/k2; do not count their palettes as new results. The 525 projection plans have windows [0,210), [210,420), [420,525), with 420 using one deferral. The 108 base controls and eight b=3 directed-reserve controls are literal geometries and colourings, not a geometry census.

```sh
sha256sum -c SHA256SUMS
python a3_domain_check.py
xz -dk a3-witnesses.bin.xz
c++ -O3 -std=c++17 a3_verify.cpp -o /tmp/h8k3-av
/tmp/h8k3-av a3-domain.txt a3-witnesses.bin
python w_palette.py
python w3.py
python planner.py > /tmp/h8k3-plans && cmp plans.jsonl /tmp/h8k3-plans
python verify.py --fixtures fixtures.jsonl --witnesses witnesses.jsonl
python verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl
python negatives.py
```

Use `planner.py --start I --stop J` and `verify.py --plans WINDOW --start I --stop J` for half-open windows. Rebuild static certificates only in a scratch copy; C++17 is needed for the A solver and PySAT 1.9.dev27 for the optional W3 and full-control producers. The checker for the full controls uses the standard library.
