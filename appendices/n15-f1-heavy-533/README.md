# Erdős #19: one quintet with heavy rows (5,3,3)

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the five counts, in some order, are `(5,3,3,a,b)`, with `a` and `b` independently 0 or 1, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet have no further restriction. No other profile is claimed.

The [proof](f1_533_proof.md) and [receipt](f1_533_receipt.txt) cover 4,919 exterior cores, 54,428 initial groups of five marks and 28,389 representatives, with zero failures. `PAIRS` counts those initial groups, not pairs or complete spaces. The independent audit reproduced the five aggregate receipt lines. With the 668 new witnesses removed, the negative control on `[821,822)` finds one uncovered case. That case is not a counterexample.

## Replay

First build `bank-5533.txt` using the [5533 appendix](../n15-f1-heavy-5533/README.md). Then run this from the 533 directory in a clean checkout, keeping Python assertions enabled:

```sh
sha256sum -c SHA256SUMS
bash ../n15-f1-heavy-544-534-524/replay.sh ../n15-f1-heavy-5533/bank-5533.txt bank-524.txt
python3 f1_verify_533_extra_v1.py < bank-524.txt > bank-533.txt
sha256sum bank-533.txt
g++ -O3 -Wall -Wextra -std=c++17 f1_533.cpp -o f1-533
for range in '0 100' '100 250' '250 400' '400 1350' '1350 4919'; do
  set -- $range
  ./f1-533 3 "$2" "$1" f1_exterior_automorphisms.txt 3 < bank-533.txt
done
```

The [524 witness chain](../n15-f1-heavy-544-534-524/README.md) constructs `bank-524.txt` with SHA-256 `54c1a3e71bd469746794928eaf8693a26a220ed699a4c0b8f5a98ded38951f90`. The final bank has SHA-256 `5daf81a946b3ad78563a17aa9ffe4ebec7e0735758e2d01ad0d927973b3729c9`. Each expected receipt line adds the corresponding interval to the executable's aggregate output.
