# Para reclamaciones: Erdős #19, F1 exact t=4, q=10

Evidence package, not a submission or publication. The claim is: a finite linear space on 15 points with exactly one quintet, four triples, ten quadruples and no larger lines admits a proper line colouring with at most 15 colours. The remaining lines are pairs. The two v31 keys have `m=38` and `z=0` or `z=1`. Larger `z` is impossible: the long lines besides the quintet occupy at least 34 distinct pairs among the at most eight supported points outside it when `z>=2`, which provide at most 28 pairs. No other F1 band or solution of #19 is claimed.

## Exact run and audit

| Item | Verified extent |
| --- | ---: |
| t=3 parent orbits | 2,208,399 |
| Coverage windows | 221 |
| Signatures before cross-window deduplication | 15,743,430 |
| Distinct t=4 orbits, z=0 | 4,137,839 |
| Distinct t=4 orbits, z=1 | 21 |
| Distinct t=4 orbits, total | 4,137,860 |
| Literal windows | 83 |
| Pair owners checked | 434,475,300 |
| Point-colour incidences checked | 426,199,580 |

The producer and independent audit both regenerated the full union and all 83 literal windows. The independent coverage implementation enumerated each available triangle on actual points, normalised by permutations of equal-sized lines, and matched all 221 parent and signature digests and the complete bytewise-sorted union. The independent auditor regenerated the committed witness TSV using the pinned deterministic colouring producer, then checked all colourings with an independent C++ reader; the regenerations agree with all 83 shard digests and the global digest. A second comparator checked exact row alignment and the partial digests. The auditor did not certify the separate compressed witness transfer wrapper. The auditor rejects colour collisions, colours outside the palette, extra lines, false support sizes, and wrong witness lengths. No failures occurred in the certified run.

Completeness uses the independently checked exact t=3 parent layer: delete one triple to return to that layer; conversely restore any triple whose pairs remain unowned by long lines. The final line family includes every genuine pair not owned by a long line. The run canonicalises and deduplicates across all parent windows. The original parent order is retained; its pinned literal TSV is the input.

Public parent: https://raw.githubusercontent.com/nicogarrr/erdos-19-efl-n15/2592673c4e9feb38401a349cadd10708168d8c9b/appendices/n15-f1-three-triples-q10/README.md . Pin the whole path, including the commit, when citing it.

## Artifacts and reproducibility

- `f1-q10-t4-oracle-private.tar.xz`: original unchanged execution kit; inside are its plan, implementation, controls, instructions, manifest, and checksums. SHA-256 `08f8cb3a2970dc5b8bd65332d4f7f92d63d576bd04f1049ec0ade0df9e4a1b6a`.
- `f1-q10-t4-audit-receipts.tar.gz`: original unmodified producer bundle with input/control anchors, both per-window receipt tables, summary and output manifest. SHA-256 `0f4f563088a601063c48a2f1f1f699b6911eeb641976d35e899661dd78162687`.
- `auditor-G-independent-replay-receipt.md`: the signed independent full replay receipt, SHA-256 `b3d442ac7019c67921c17116890f75b4ecffaafda34bb4ef1c223525b0036377`. `auditor-G-sources/` contains the six exact files listed in the receipt; `REPLAY.md` shows how to use them. The external wrapper and delivery-map pins recorded below and in G's receipt are provenance, not required inputs and are not bundled.
- The raw parent, domain and witness datasets are not included: the parent is publicly pinned and both replay routes regenerate the larger TSVs. Additional transfers can be verified against the raw TSV hashes below.
- `verify_claim_receipts.py` verifies the metadata of the actual Oracle result, against the exact original kit and pinned domain, witness and counts. It does not substitute for enumeration or the independent literal replay.

| Exact file | Bytes | SHA-256 |
| --- | ---: | --- |
| t=3 parent witness TSV | | `c5eddeb33eee890013a0271e0b29584c43900904bdd137989fa1125c32007062` |
| t=4 domain TSV | 325,394,525 | `13ed36ca8a315142ee7cbc6e52ff8bdf423c24a9bdf99ac58d1e18abdcc47b1f` |
| t=4 witness TSV | 486,771,065 | `6740c75a67b589e027b4674c6a5939e547dcff634a357dfa1731b41b6e51090d` |
| Kit `SHA256SUMS` (the input anchor) | | `9dd026709dd8f909fbd41e0550456a2eb87b8aaf602fbea21f719f708defefcd` |
| Kit `PLAN.json` | | `6e19932392fb6ef6fa47fcab6e4ef1903504b848aa586f98c3029aa257bb842e` |
| Original producer receipts ZIP | | `90ac2baa50d5fd51c8d5ace0a119bd93fe803d8c10a51a7a0f80db550cac302a` |
| Original producer receipts TAR | | `0f4f563088a601063c48a2f1f1f699b6911eeb641976d35e899661dd78162687` |
| External sources ZIP | | `3391d0928f10301f37bc73316f9f68a8d76fc70ca77c5299921290ab42e355f8` |
| Independent C++ enumerator | | `a3f213c9ed21742571800fa1178a95382135dcde610f57544064404cf4ee5e82` |
| Independent C++ literal verifier | | `a41d482d732fe5cadbbae0d52198d200b2162a2c885bb90b295685ae0a454cfa` |
