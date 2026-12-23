# Erdős #19: one quintet, two rows of three, and up to three single lifts

Let a 15-point finite linear space have exactly one quintet, with no other line larger than four. At each point of the quintet, count the other lines of size at least three through that point. If two counts are three and every remaining count is zero or one, the lines admit a proper colouring with at most 15 colours. Lines wholly outside the quintet need no further restriction. In particular, this covers `(3,3,1,1,1)`.

The [proof for up to two single lifts](f1_two_three_up_to_two_proof.md) and its [extension to three](f1_two_three_three_singles_addendum.md) give the reduction and verification steps. This directory contains the required base witnesses, the verified automorphisms, the two supplements, and source with its include. Use assertions in both Python and C++.

```sh
sha256sum -c SHA256SUMS
python3 f1_at_most_one_heavy.py > certified.txt
python3 f1_verify_automorphisms.py
python3 f1_verify_two_by_four_five_extra.py < certified.txt > extended.txt
python3 f1_verify_two_large_extra_v1.py < extended.txt > extended-large.txt
python3 f1_verify_two_large_extra_v2.py < extended-large.txt > extended-final.txt
sha256sum extended-large.txt extended-final.txt
g++ -O3 -std=c++17 f1_two_large.cpp -o two-large
./two-large 1500 0 2 2 f1_exterior_automorphisms.txt 3 3 < extended-large.txt
./two-large 4919 1500 2 2 f1_exterior_automorphisms.txt 3 3 < extended-large.txt
./two-large 4919 0 2 3 f1_exterior_automorphisms.txt 3 3 < extended-final.txt
```

Expected bank SHA-256: `db00db2232eb87e0ea3605538a0de23abe61548d3551f141ccf20eca4985ca7e` for v1 and `9d1b30ef4e4305e0d9b443b0a9e7fc25a7e24b7d2802b7b2059b7e3b8d952202` for the final bank.

Both the [two-lift receipt](f1_two_three_up_to_two_receipt.txt) and [three-lift receipt](f1_two_three_three_singles_receipt.csv) cover 4,919 cores, 278,109,747 unordered marked group pairs, and 144,468,137 orbit representatives, with zero failures. These are counts of marked exterior configurations, not counts of complete nonisomorphic spaces. The [pre-v2 control](f1_two_three_pre_v2_control.txt) records six representatives not covered by the earlier witness bank; these were gaps in the bank, not counterexamples.
