# Erdős #19: one quintet, three rows of five, one of four and one of two or three

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(5,5,5,4,2)` or `(5,5,5,4,3)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction. This does not cover profiles with both smaller rows below four.

The [proof](f1_555Q4_proof.md) uses the same witness variant for all five heavy rows and checks a joint assignment for the genuine pairs of the smaller rows. The [receipt](f1_555Q4_receipt.txt) covers 4,919 exterior cores with zero failures at each `Q`. At `Q=2` there are 961,293 initial pairs and 86,552 representatives; at `Q=3` there are 961,148 and 86,468. These are not counts of complete spaces.

Generate `h44-v2.txt` by following the [preceding replay](../n15-f1-heavy-55544/README.md), then run from this directory with assertions enabled:

```sh
sha256sum -c SHA256SUMS
python3 f1_verify_555Q4_extra_v1.py < ../n15-f1-heavy-55544/h44-v2.txt > hQ4-v1.txt
python3 f1_verify_555Q4_extra_v2.py < hQ4-v1.txt > hQ4-v2.txt
sha256sum hQ4-v2.txt
g++ -O3 -std=c++17 f1_555Q4.cpp -o f1_555Q4
./f1_555Q4 2 < hQ4-v2.txt
./f1_555Q4 3 < hQ4-v2.txt
```

The supplements verify 3,729 and 32 variants. `hQ4-v2.txt` has SHA-256 `7947d313ba2f0adc8ebbd70e3ac56c9fce614827eb8589d5e637aa55296a7baa`. The second supplement repairs one uncovered case in core 212 at `Q=3`; the uncovered case is not a counterexample.
