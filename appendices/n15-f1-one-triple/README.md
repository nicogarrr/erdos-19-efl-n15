# One quintet and exactly one triple at order 15

Every finite linear space on 15 points with one quintet, exactly one triple, and no line larger than the quintet has a proper line colouring with at most 15 colours, regardless of the number q of quadruples or the number z of points outside the long-line support.

| Quadruples q | Evidence for the one-triple case |
|---|---|
| 0–2 | Ordinary high-line-count reduction; Proposition 9 and Theorem 14 of [Kirchweger, Peitl and Szeider](https://drops.dagstuhl.de/storage/00lipics/lipics-vol271-sat2023/LIPIcs.SAT.2023.13/LIPIcs.SAT.2023.13.pdf) |
| 3–4 | [Small-family certificate](packages/at-most-six-and-r7-q1.zip) |
| 5 | [Seven-long-lines completion](packages/seven-long-lines-completion.zip) |
| 6, 10 | [First one-triple supplement](packages/q6-q10.zip) |
| 7 | [First one-triple supplement, separate q=7 archive](packages/q7.zip) |
| 8 | [Final one-triple supplement, q=8](packages/q8.tar.xz) |
| 9 | [Final one-triple supplement, q=9](packages/q9.tar.xz) |
| 11 | [q=11 exact-domain certificate](packages/q11.zip) |
| 12–13 | [High-q exact-domain certificate and no-triple parents](packages/no-triples-and-high-q.zip) |
| ≥14 | Impossible by the [same high-q certificate](packages/no-triples-and-high-q.zip) |

The q=6 through q=10 supplements check 91,930, 305,722, 476,532, 313,483 and 87,477 canonical geometries, respectively, for a total of **1,275,144**. That count is for those five q values only, not the total number of spaces in the theorem. These supplements cover ten keys marked `t1 exact domain` in the [F1 evidence crosswalk](f1-evidence-crosswalk.tsv); the key count and the geometry count measure different things, and the exact-domain certificates include other z values when they occur.

Verify archive bytes with `sha256sum -c SHA256SUMS`. The package READMEs give exact unpacking and replay commands, including separate replay of the exhaustive no-triple parent domain. For q=8 and q=9 use `README-ONE-TRIPLE-COMPLETE.md` and `sh replay-one-triple.sh 8` or `9` in the corresponding unpacked archive. For q=6, 7 and 10 use `README-ONE-TRIPLE-PARTIAL.md`. Assertions must remain enabled. Coverage uses set union across parent routes: repeated routes to the same canonical child do not add witnesses.

The packages include supporting cases outside t=1. The 374-row crosswalk is a dated inventory of this line of work, not a certificate or a deduplicated count of all progress. It labels 58 rows coloured and six impossible within that line of work and keeps other statuses separate. Neither this theorem nor the inventory claims general F1 or Erdős #19.
