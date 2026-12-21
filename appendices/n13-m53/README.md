# Erdős #19: the eight complement profiles on 13 points with 53 lines

This independent computational replication covers all eight profiles in the complement of the majority line-size profile among linear spaces on 13 points with 53 lines. For each covered isomorphism class we supply one line colouring with 13 colours. The witnesses verify all 78 point pairs exactly once and disjointness of same-colour lines. This appendix is separate from the repository's structural results on 15 points.

| Covered profile(s), by long-line sizes | Isomorphism classes | Checked colourings | Files |
| --- | ---: | ---: | --- |
| Six smaller profiles | 2,993 | 2,993 | [Source, witnesses and replay](../n13-m53-six-profiles/README.md) |
| Three lines of size 4 and five of size 3 | 193,998 | 193,998 | [Full f4 certificate](certificates/f4-4x3-3x5.zip) |
| One line of size 5 and eight of size 3 | 188,444 | 188,444 | [Full f5 certificate](certificates/f5-5x1-3x8.zip) |
| **All eight complement profiles** | **385,435** | **385,435** | |

The majority profile, one line of size 4 and ten of size 3 (16,546,837 classes in the comparison table), is not covered here. This is not a proof for all spaces with 53 lines, all 13-point spaces, or the full Erdős–Faber–Lovász conjecture.

## Reproduce

From this directory, run `sha256sum -c SHA256SUMS`. The six-profile appendix verifies its own manifest, and its replay builds the producer and compares the two independent Python implementations against the literal witness data.

For f4 and f5, unzip each unchanged certificate into a separate temporary directory and follow its `README.md`. Their internal manifests cover 134 and 207 files respectively. f4 covers 20,461 parent ranks in 40 disjoint intervals; f5 covers 32,142 parent ranks in 64 disjoint intervals. Both runs independently regenerated the frozen parent set and the exact child-to-owner relation within every interval, audited the ledger and verified every literal colouring. Keep the canonical rules as written: f4 and f5 use a maximum split-history ordering with a final tie-break, not the six-profile ordinary lexicographic key. The archives retain their original text and receipt bytes. In the f5 archive, the reference to the legacy `f4` prefix in its README is a label typo: `pilot-first-32-raw.txt` contains the f5 prefix.

The [artifact index](ARTIFACTS.tsv) records exact paths, sizes and SHA-256 digests. It pins both stored artifacts and the important files inside both compressed certificates.

## Credit and scope

This is a narrow independent replication within the earlier 13-point claim in [Sarvesh Kapre's pinned archive](https://github.com/sarveshkapre/discoveries/tree/ab734e69f86c7f07f2a6d3963dc36871cec6a238/solves/efl-thirteen-points). The [pinned Veselovac/A001200 table](https://github.com/vepirson/A001200/blob/044ff72eb39bdb019c0e588d989d2f96706a05f0/results/line_size_types_n13.tsv) supplies comparison counts, not the completeness argument. We do not claim priority and did not rerun the full earlier census. AI tools assisted research, implementation and checking.
