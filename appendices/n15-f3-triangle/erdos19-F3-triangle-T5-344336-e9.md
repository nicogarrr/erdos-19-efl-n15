# F3 triangle: five-private core 344336 with exactly nine exterior long lines

Nicolás Iglesias García, 22 December 2026. The scope is 15 points, exactly three quintets with distinct pairwise intersections, no longer line, five private triples in the orbit of mask 344336, and exactly nine exterior long lines.

Six independently accepted intervals cover all 234 first-layer rows, with 813,501 compatible `(M,P)` states. The domain has 36,389,334 marked profiles. Of these, 529 are covered by the prior cut with at most one exterior non-J line (four with none and 525 with one). Literal proper-colour and pair checks covered **36,388,805 marked profiles** outside that prior cut. Two construction attempts were discarded before success, and no profile lacked a witness. Independent Burnside confirms all three classes for this core. The final reconciliation uses the previous four separate colour replays and the two final fresh independent replays; it is not a fresh replay of all six intervals. This closes only core 344336 at `e=9`; it does not close the other eight T=5 cores at `e=9`, another band, the arithmetic register, or Problem #19.

## Reproduction

The archive contains the scoped production files, source, receipts, final interval reconciliation and verifier. There are no results for other core masks. Individual witness assignments are generated and checked during replay, not stored.

```sh
sha256sum -c SHA256SUMS
python3 -I -B verify.py
c++ -O3 -std=c++17 -march=native -UNDEBUG -DCOUNT_ONLY src/staged.cpp -o count.bin
./count.bin 9 8 | cmp - count/e9-core-8.txt
c++ -O3 -std=c++17 -march=native -UNDEBUG src/burnside.cpp -o burnside.bin
./burnside.bin 9 8 | awk 'NR <= 2 || $1 == 344336' | cmp - burnside/e9.txt
c++ -O3 -std=c++17 -march=native -UNDEBUG src/staged.cpp -o color.bin
python3 src/lotes.py replay 9 8 --max 6500000 | cmp - reconciliation.tsv
```

Use `set -o pipefail` in Bash; keep assertions enabled. The five-private masks in the generic source are not claims of audited coverage for this band.

[Download the reproduction package](erdos19-F3-triangle-T5-344336-e9-audit.zip) (SHA-256 `ac98d5b5ab5f2c7771d1fe0aab28303e5d82c22ecba351faf4a4e99b5c92b2f8`).
