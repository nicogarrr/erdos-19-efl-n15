# Erdős #19: one quintet, two rows of five, one of four and one of two or three

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(5,5,4,Q,s)` with `Q` in `{2,3}` and `s` in `{0,1}`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction. No other profile is claimed here.

The [proof](f1_55Q4_proof.md) and [receipt](f1_55Q4_receipt.txt) cover 4,919 exterior cores, 961,314 initial pairs and 86,559 representatives at each `Q`, with zero failures. These are not counts of complete spaces. The audit's missing-supplement checks left 71 and 571 uncovered cases at `Q=2,3` without v2; 3,146 and 10,035 without v1; and 3,307 and 11,041 without either. These are uncovered replay cases, not counterexamples.

Run `bash rebuild-bank.sh` in the [preceding standalone replay](../n15-f1-heavy-5544/replay/README.md) to generate `bank-5544.txt`. Then run from this directory with assertions enabled:

```sh
sha256sum -c SHA256SUMS
python3 f1_verify_55Q4_extra_v1.py < ../n15-f1-heavy-5544/replay/bank-5544.txt > bank-55Q4-v1.txt
python3 f1_verify_55Q4_extra_v2.py < bank-55Q4-v1.txt > bank-55Q4-v2.txt
sha256sum bank-55Q4-v2.txt
g++ -O3 -Wall -Wextra -std=c++17 f1_55Q4.cpp -o f1-55Q4
./f1-55Q4 2 < bank-55Q4-v2.txt
./f1-55Q4 3 < bank-55Q4-v2.txt
```

The supplemental verifiers check 4,071 and 1,320 variants. The final bank has SHA-256 `dcbf2c63a8c23405714d7f0a3aa83d5ae334b6730c02076ee0b30f2b894acc5d`.
