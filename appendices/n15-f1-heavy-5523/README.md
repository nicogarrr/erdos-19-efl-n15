# Erdős #19: one quintet with heavy rows (5,5,2,3)

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the five counts are a permutation of `(5,5,2,3,0)` or `(5,5,2,3,1)`, the lines admit a proper colouring with at most 15 colours. Lines lying wholly outside the quintet have no further restriction. No other profile is claimed.

The [proof](f1_5523_proof.md) and [signed replay receipt](f1_5523_receipt.txt) cover 4,919 exterior cores, 961,314 initial pairs and 86,559 representatives, with zero failures. These are not counts of complete spaces. The independent replay reproduced the receipt byte for byte. With the 132 supplemental witnesses omitted, 55 cases remain uncovered; these are not counterexamples.

Generate `bank-5533.txt` using the [5533 appendix](../n15-f1-heavy-5533/README.md), then run from this directory with assertions enabled:

```sh
sha256sum -c SHA256SUMS
python3 f1_verify_5523_extra_v1.py < ../n15-f1-heavy-5533/bank-5533.txt > bank-5523.txt
sha256sum bank-5523.txt
g++ -O3 -Wall -Wextra -std=c++17 f1_5523.cpp -o f1-5523
for range in '0 180' '180 800' '800 1800' '1800 4919'; do
  set -- $range
  ./f1-5523 2 "$2" "$1" f1_exterior_automorphisms.txt 3 < bank-5523.txt
done
```

The final bank has SHA-256 `ad08a835dca91161f232adf9f43f30f9a0e90cf3f255f4c9ec61c2bf83c03ec1`. The receipt labels each output line with the interval replayed. The splitter does not change the bank.
