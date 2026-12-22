# F3 triangle: core 272650 with exactly nine exterior long lines

Nicolás Iglesias García, 22 December 2026. This is a scoped, post-v0.11 result for the Erdős #19 order-15 study. The three quintets meet pairwise at distinct points, there is no larger line, the six private triples belong to the orbit of mask 272650, and the number of exterior long lines is exactly nine.

All 17 windows together cover the 1,319 first-layer representatives. The 70 independent replay subintervals account for 1,455,229 compatible `(M,P)` states and 121,916,987 checked colourings. Seven construction attempts were discarded before verified success; no profile was left without a witness. Independent Burnside enumeration matches every first-layer count.

The [earlier cut with at most one exterior non-J line](https://github.com/nicogarrr/erdos-19-efl-n15/commit/8d1f418545b441012e9553e28e43905d132ab384) overlaps 5,507 marked profiles (21 with zero and 5,486 with one). Therefore **121,911,480 marked profiles** in this single band are outside that earlier cut. These counts are not a census of individual spaces or a change to the arithmetic register. The result adds no credit to core 272650 at `e >= 10`, to other private cores, or to V6. It does not settle the order-15 case or Problem #19.

## Check the evidence

From the unpacked archive, run `sha256sum -c SHA256SUMS`, then `python3 -I -B verify.py`. The checker verifies the replay subintervals against the production rows, cover without gaps or overlaps, and Burnside's separate counts and overlap by row. W01–W16 use the archived earlier independent colour replays; W17 is the final fresh independent replay (three subintervals). The final reconciliation is not a fresh colour rerun of all 17 windows. Burnside counts the domain, not colourability.

For a source rerun with assertions enabled, use C++17 and do not define `NDEBUG`:

```sh
c++ -O3 -std=c++17 independent.cpp -o /tmp/efl19-e9-burnside
/tmp/efl19-e9-burnside 0 1319 | diff -u full-burnside.txt -
c++ -O3 -std=c++17 producer-e9.cpp -o /tmp/efl19-e9-color
/tmp/efl19-e9-color 1308 1319 | diff -u W17/colors.stdout -
c++ -O3 -std=c++17 domain-e9.cpp -o /tmp/efl19-e9-domain
/tmp/efl19-e9-domain 1308 1319 | diff -u W17/domain.stdout -
```

Use `set -o pipefail` in Bash to check both commands in each pipeline. The rows in `band-totals.tsv` give the other half-open replay windows. Run the Python checker before building anything inside the unpacked directory, as it also checks the exact archive file inventory.

[Download the reproduction package](erdos19-F3-triangle-T6-272650-e9-audit.zip) (SHA-256 `13c50297403b54913ab3782dc412cbb6d3c2307d1df880ad820f938438115d92`).
