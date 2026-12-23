# F1: five triples and ten quadruples

A finite linear space on 15 points with exactly one quintet, five triples, ten quadruples and no larger line has a proper 15-line-colouring. There are 36 lines, of which 20 are genuine pairs. The exact census has 4,111,034 canonical geometries: 4,111,032 at z=0 and two at z=1, where z counts points on no long line. The only corresponding key in the supplied frozen-v31 crosswalk is `036/00/5.10.1.0.0.0.0.0.0.0.0.0.0`. Both z=1 geometries were verified even though z=1 for this profile was not listed there. This certificate does not cover another profile.

## Proof method

Delete all five triples and restore their corresponding pair lines. The result lies in the complete parent census of (t,q)=(0,10), with 5,021 orbits (5,012 at z=0 and 9 at z=1). Its independent verification is in the existing high-q archive, SHA-256 `1e1eff869515715d223f20a0ba0c8d7420e1b3ee5315015daadafa388346552a`, which has the original augmentation ladder and byte-identical parent data. Deleting triples need not preserve z. Conversely, choosing five edge-disjoint triangles in the graph of genuine pairs of any parent produces a child with the required quintet, quadruples, and triples. Triangles may share a point but not a pair. Thus it is enough to check the complete parent representatives and close under all possible triangle packs.

The optional C++ domain producer branches on an edge. The independent Python coverage verifier instead branches on all triangles through one point, choosing a local matching of their other endpoints. It checks that every resulting canonical signature occurs in the literal file, prohibits duplicates, and requires the union of all coverage windows to equal that file's signature set. The cutoff using the union of the remaining eligible pairs preserves all valid branches by both the pair budget and parity. See `PROOF-Q10-DENSE.md` for a detailed justification of the same enumeration method. The signed scopes in that other note are not assumed here: the only census dependency is the parent (0,10). Literal replay independently reconstructs every line and verifies all 105 pair owners and proper colour incidence for every geometry. Because coverage generates only canonical signatures and requires exact set equality, literal owner checks need not repeat canonicalisation.

The coverage has 13 contiguous windows and 4,535,784 packs across 5,021 parents before deduplication. The 13 separate, contiguous literal windows have 431,658,570 pair-owner checks and 411,103,400 point-colour checks on the 4,111,034 exact target rows. Receipts record these totals but are not substitutes for the executable verification.

## Replay the fixed witness data

Extract the tar and place all eight numbered parts beside the extracted files. Use Bash, GNU coreutils, xz and standard Python 3.10 or later with assertions enabled. No third-party Python packages, C++ search or internet access are needed to verify it.

```bash
sha256sum -c PACKED-SHA256SUMS-T5
cat r16-t5q10-witnesses.tsv.xz.part-{01,02,03,04,05,06,07,08} | xz -dc > r16-t5q10-witnesses.tsv
sha256sum -c SHA256SUMS
bash replay-q10-t5.sh
```

The eight parts are slices of one xz stream, not eight xz files. The compressed stream SHA-256 is `72fcabc4fe40139b8833c710f39ca168b5093b16cf3ab19d3f0b628abf4eba43`; the witness TSV SHA-256 is `fb33868bcdb686a4bc663b8abac4000d7f369bcaa539569915594832c6a1d30b`. The helper uses at most two worker processes, writing temporary data to scratch. The uncompressed witness TSV is 489,477,852 bytes.
