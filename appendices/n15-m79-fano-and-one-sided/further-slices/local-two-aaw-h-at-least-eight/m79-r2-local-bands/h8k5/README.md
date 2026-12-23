# h8/k5 audit kit

Given-cut proof for profiles 3320000, 4220000 and 4310000. The 420 projection plans use windows [0,210), [210,315), [315,420); 50 reach 3211111. The 105 generated base colourings, 12 b=4 directed-low-reserve controls and four three-lift controls are examples, not a geometry census.

```sh
sha256sum -c SHA256SUMS
python a22_domain_check.py
xz -dk a22-witnesses.bin.xz
c++ -O3 -std=c++17 a22_verify.cpp -o /tmp/a22-verify
/tmp/a22-verify a22-domain.txt a22-witnesses.bin
python w_palette.py
python w_guard4.py
python w3.py
python planner.py > /tmp/h8k5-plans && cmp plans.jsonl /tmp/h8k5-plans
python verify.py --fixtures fixtures.jsonl --witnesses witnesses.jsonl
python verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl
python verify.py --fixtures hard-three-fixtures.jsonl --witnesses hard-three-witnesses.jsonl
python negatives.py
```

Optional rebuild uses C++17 for `a22_produce.cpp`, and PySAT 1.9.dev27 CaDiCaL195 for full fixture colours and W3 portfolio production. Rebuild in a scratch copy. Proof-level A 3211111 supplements from h9/k4 and h8/k4 are linked from the proof. No cut existence claim.
