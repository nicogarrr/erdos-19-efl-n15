# h8/k4 m79 r=2, three empty rows

Candidate given-cut theorem in `PROOF.md`, all four pure distributions and all three AAW intersection types. The A nine-slot p=3 replay and the restricted A ten-slot p=2 replay are exact dependencies from the h8/k2 and h9/k4 companion appendices pinned in the proof; the new A p=3 ten-slot certificate is included. W3 portfolio checks cover the additional combined triple and double guard. 735 projection plans, with 40 one-deferral plans. Windows [0,210), [210,420), [420,630), [630,735). The 144 base colourings and 8 controls with two directed reserve targets are literal examples, not a census.

```sh
sha256sum -c SHA256SUMS
python a3_ten_domain_check.py
xz -dk a3-ten-witnesses.bin.xz
c++ -O3 -std=c++17 a3_ten_verify.cpp -o /tmp/h8k4-av
/tmp/h8k4-av a3-ten-domain.txt a3-ten-witnesses.bin
python w_palette.py
python w_guard4.py
python w3.py
python planner.py > /tmp/h8k4-plans && cmp plans.jsonl /tmp/h8k4-plans
python verify.py --fixtures fixtures.jsonl --witnesses witnesses.jsonl
python verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl
python negatives.py
```

Rebuild the A witness with `a3_ten_produce.cpp` (C++17, input `a3-ten-domain.txt`, output raw binary), and W3 portfolios/fixtures with PySAT 1.9.dev27. For a plan window use the same `--start I --stop J` with `planner.py` and `verify.py --plans WINDOW`. Work in a scratch copy to preserve originals.
