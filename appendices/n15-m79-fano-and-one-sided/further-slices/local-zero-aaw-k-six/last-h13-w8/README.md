# Last two k6 cells: h13 at 3331111 and 4321111

Version 2 explicitly saturates every initial W6 endpoint of the second or third deferred lift in hue 8. This ensures the third lift avoids all final degree-five demands after hue 9. The counted scope and any finite palette domains are unchanged.

Given-cut proof for two h13 profiles. The local W lemma is proved by the bundled eight-colour tables; the local A lemma is imported from the exact pinned h10 auxiliary result. See `PROOF.md`.

```sh
sha256sum -c SHA256SUMS
bash replay.sh
```

Replay needs xz, Python 3 and a C++17 compiler. No SAT or producer is run by the verifier. It checks 2,868,312 W palettes across both bands, two literal 79-line controls and one extra two-hole control. The full colourings use A=0..6 and W=7..14, in half-open windows [0,2) and [0,1).

## Compact W literal records

Local W labels are 0..7, with W edge indices in lexicographic order. A 32-bit little-endian record stores the normalized cyclic palette ID in bits 0..9; the local trim option in bits 10..14; a nonzero ten-bit mask of the retained edges (in edge-index order) recoloured to hue 7 in bits 15..24; and the positions of f and g in the sorted deferred triple in bits 25..26 and 27..28 respectively. The other bits are zero. Trims use lexicographic combination order, nested by heavy row: one from each triple or two from the quad and one from the triple. The factor IDs are the lexicographically sorted canonical palette strings; within each string hues are normalized by first appearance.

`windows.jsonl` gives half-open record and byte windows in each expanded binary stream, by band and heavy-configuration index. Records within each window use lexicographic singleton-set combinations of four edges, retaining the minimum mask in the relevant orbit. `verify-w.cpp` independently reconstructs the enumeration and all orbit masses. A window of consecutive heavy configurations can be checked by passing its expanded byte slice and the half-open configuration indices `i j` to `verify-w BAND SLICE i j`.

`produce-w.cpp` is an optional deterministic W table producer, and `produce.py fixtures.jsonl` optionally uses PySAT to regenerate the full line examples. Neither is a verifier dependency.
