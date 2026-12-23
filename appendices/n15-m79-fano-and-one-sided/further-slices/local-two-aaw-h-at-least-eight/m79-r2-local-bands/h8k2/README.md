# m79 r=2 h8/k2 local audit kit

`PROOF.md` gives the candidate theorem, the scope of the pinned prior A theorem, the new p=3 A certificate, the q=3 W portfolios, and the matching proof. No full key or unconditional cut existence is claimed. The planning stream has two 210-row windows, [0,210) and [210,420), A=0..6, W=7..14, with 105 one-deferral plans. The 72 base and six hard full-colouring controls are literal examples. In all six hard controls b=3 and the degree-six W demand after M8 has size five.

```sh
sha256sum -c SHA256SUMS
python a3_domain_check.py
xz -dk a3-witnesses.bin.xz  # or xz -dc > a scratch file
c++ -O3 -std=c++17 a3_verify.cpp -o /tmp/h8-a3-verify
/tmp/h8-a3-verify a3-domain.txt a3-witnesses.bin
python w3.py
python w_previous.py
python planner.py > /tmp/h8-plans-replay.jsonl && cmp plans.jsonl /tmp/h8-plans-replay.jsonl
python verify.py --fixtures fixtures.jsonl --witnesses witnesses.jsonl
python verify.py --fixtures hard-fixtures.jsonl --witnesses hard-witnesses.jsonl
python negatives.py
```

The A binary verifier is independent of the producer and uses no SAT. To rebuild that certificate: `python a3_domain.py; c++ -O3 -std=c++17 a3_produce.cpp -o /tmp/h8-a3-produce; /tmp/h8-a3-produce a3-domain.txt /tmp/h8-a3-replay.bin; cmp a3-witnesses.bin /tmp/h8-a3-replay.bin`. The W3 checker is standard-library only; to regenerate portfolios `python w3.py --produce` uses PySAT 1.9.dev27 with CaDiCaL195. That package also rebuilds literal controls via `python produce.py fixtures.jsonl` and `python hard_controls.py`. Perform any rebuilds in a scratch copy to preserve originals.
