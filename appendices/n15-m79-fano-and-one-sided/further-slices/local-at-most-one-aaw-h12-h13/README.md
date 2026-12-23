# Pure 79-line case, given 7|8 cut: h=12 and h=13 bands, at most one AAW

Let X be a 15-point finite linear space with exactly thirteen triple lines and all other lines pairs, with a specified cut A|W, |A|=7, |W|=8. h is the number of triples with one A point and two W points, r the number with two A points and one W point, k the excess of AWW occurrences over occupied A rows. For h=12 (r=0 or 1) and h=13 (r=0 only, since r=1 forces fewer than 13 triples), X has a proper 15-colouring. Each statement is conditional on the given cut. No claim that such a cut exists, and no claim about other h or a whole-case classification. Profile counts are arithmetic row profiles, not a census of linear spaces.

Coverage: h12 k5, k6, k7, k8, k9 and h13 k6, k7, k8, k9. Arithmetic ranges: occupied rows are between 3 and 7, each row has at most 4 marks.

Each ZIP below is the independently reviewed original, byte for byte. Check with `sha256sum -c SHA256SUMS` in the folder holding the ZIPs. Each ZIP carries its own README (scope, proof) and `replay.sh`; `sh replay.sh --fresh` replays it. Some bands (h13 k8 five profiles and 3332200) take several minutes for the full fresh replay.

| h | Slice | ZIP | r | SHA-256 |
|---|---|---|---|---|
| h12 | k5-6 (5+7 profiles), also h13 k6-7 (7+7) | `m79-rle1-h12k56-h13k67-candidate.zip` | r=0,1 at h12; r=0 at h13 | `a505dfb1a50e31de30b38173f0ae92cda4f3b279f3ddf226115346008266df3d` |
| h12 | k7 (6 profiles; r=1 exceptions 4331100, 3332100, 3322200; 4421100, 4322100, 4222200 have no exceptions) | `m79-rle1-h12k7-candidate-v2.zip` | r=0,1 | `e252266d266907a8467cfdd9cf159b64e155976513cef51d6a43a743c8daa76a` |
| h12 | k8 4332000 | `m79-rle1-h12k8-4332-candidate.zip` | r=0,1 | `8d61238b1c6da7102cbfb135ed9e60fb7408cf0a4cbac35a230a94365b525e0c` |
| h12 | k8 3333000 | `m79-rle1-h12k8-3333-candidate.zip` | r=0,1 | `a9d42688eaba09507abfdd8a9bf18c0651baf7e42fc3dac75a69924df3ab4184` |
| h12 | k8 4431000 and 4422000, k9 4440000 | `m79-rle1-h12k89-twoquad-candidate.zip` | r=0,1 | `994c9e743f4704d7aa346d60301e5915f0ca32056aca532ab92e84ba23db0e43` |
| h13 | k9 (4441000, 4432000, 4333000) | `m79-rle1-h13k9-candidate.zip` | r=0 | `0c10783e7e00c110846bb0d5fffea9809581118f866018402f89251ce27250a1` |
| h13 | k8 4431100, 4422100, 4332100, 3333100, 4322200 (270,497 cases) | `m79-rle1-h13k8-five-candidate.zip` | r=0 | `c1b8158c027e239ac54c05456b0fb92308b8750ca9f6fb78ac454e68f13d75dc` |
| h13 | k8 3332200 (417,078 cases) | `m79-rle1-h13k8-33322-candidate.zip` | r=0 | `4ec1996c9b0961a32fbae4c5a07fb8436c674a013b7e0ed519fafaa19a633a68` |

Dependencies: W2 and W3 palette lemmas and tables at immutable revision `eed82e896c2c0af818f87dad734a4380bf47cb6c` of https://github.com/nicogarrr/erdos-19-efl-n15, used as pinned there; the h12/h13 bands with full literal colourings do not use them. A222/A221 modules are bundled in the ZIPs that use them.

Per-band scope: see `bands/*.md`.
