# Erdős #19: one quintet, three double rows and one singleton row

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the counts are a permutation of `(2,2,2,1,0)`, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction. This certificate excludes `(2,2,2,1,1)`.

See the [proof and replay](f1_three_doubles_one_proof.md) and the [13-window receipt](f1_three_doubles_one_receipt.csv). The replay checks 4,919 cores, 41,991,807 representatives of initial pairs of double groups and 958,657,111 candidate singleton requests, with zero failures. The request count is measured before eliminating singleton conflicts with the third group; all compatible third groups are checked. It is not a count of complete spaces.

```sh
sha256sum -c SHA256SUMS
python3 f1_at_most_one_heavy.py > certified.txt
python3 f1_verify_automorphisms.py
python3 f1_verify_three_222_one_extra_v1.py < certified.txt > plus1-v1.txt
python3 f1_verify_three_222_one_extra_v2.py < plus1-v1.txt > plus1-final.txt
sha256sum plus1-final.txt
g++ -O3 -std=c++17 f1_three_doubles_one.cpp -o three-doubles-one
./three-doubles-one 4919 0 2 < plus1-final.txt
```

Keep assertions enabled. The final bank has SHA-256 `1bde7047ebc92f8f8303d30801a7279fb59ce65fbe40a3dfab73785cfb682442`. The two supplements validate six and twelve records. The three repaired cores (1878, 2565 and 3319) have zero failures with the final bank; the base bank left three unverified contexts in each, not counterexamples.
