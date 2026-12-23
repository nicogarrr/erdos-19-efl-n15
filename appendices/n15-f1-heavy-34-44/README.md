# Erdős #19: one quintet, heavy counts three and four or four and four

Let a 15-point finite linear space have exactly one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. If the two counts above one are `(3,4)` or `(4,4)`, the lines admit a proper colouring with at most 15 colours. Each other count can be zero or one, and there is no further restriction on lines wholly outside the quintet.

The [proof](f1_two_34_44_proof.md) and [corrected receipt](f1_two_34_44_receipt.csv) cover 4,919 cores per case, with zero failures. The `(3,4)` case checks 324,132,626 marked pairs and 134,950,113 representatives; the `(4,4)` case checks 103,842,555 marked pairs and 31,408,699 representatives. These are not counts of complete nonisomorphic spaces. The two cases complete the list of unordered count pairs in `{2,3,4,5}` together with the earlier two-heavy certificates: [(2,2)](../n15-f1-heavy-22/README.md), [(2,3)](../n15-f1-heavy-32/README.md), [(2,4) and (2,5)](../n15-f1-heavy-42-52/README.md), [(3,3)](../n15-f1-heavy-33/README.md), and [(3,5), (4,5), and (5,5)](../n15-f1-heavy-35-45-55/README.md). No case with three or more such counts is claimed here.

The corrected CSV uses the final v2 bank in all intervals. For `(3,4)`, the interval `[1450,2650)` has 1,652,505 exact calls and 3,482,620 post-filter candidates, because `v2` changes that work at core 1550 without changing the tested pairs, representatives, or zero-failure result. The CSV SHA-256 is `b95c5767081bca31763affb6dd741b8285b2a432d788426c62c56f852bbf2272`.

## Replay

```sh
sha256sum -c SHA256SUMS
python3 f1_at_most_one_heavy.py > certified.txt
python3 f1_verify_automorphisms.py
python3 f1_verify_two_by_four_five_extra.py < certified.txt > ext1.txt
python3 f1_verify_two_large_extra_v1.py < ext1.txt > ext2.txt
python3 f1_verify_two_large_extra_v2.py < ext2.txt > ext3.txt
python3 f1_verify_with_five_extra.py < ext3.txt > regenerated-ext5.txt
cmp ext5.txt regenerated-ext5.txt
python3 f1_verify_two_34_44_extra_v1.py < ext5.txt > last1.txt
python3 f1_verify_two_34_44_extra_v2.py < last1.txt > last2.txt
sha256sum last2.txt
g++ -O3 -std=c++17 f1_two_large.cpp -o two-large
./two-large 4919 0 2 3 f1_exterior_automorphisms.txt 4 3 < last2.txt
./two-large 4919 0 2 3 f1_exterior_automorphisms.txt 4 4 < last2.txt
```

Keep assertions enabled. The final bank `last2.txt` has SHA-256 `9656487b93d54044f342687f1c9c97a00d68a83e493a63b7499bd7fe74d21832`. The replays can use the smaller intervals from the CSV instead.
