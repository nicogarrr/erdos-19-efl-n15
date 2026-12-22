# Erdős Problem #19: F3 triangle, seven private triples and seven to eleven exterior lines

Every 15-point linear space in this slice has a proper line colouring with 15 colours. It has exactly three quintets, no longer line, and three distinct pairwise quintet intersections. There are seven private triples and between seven and eleven exterior long lines, each a triple or a quadruple.

The four private masks are distinct representatives under anchor-preserving relabeling and exhaust the private cores at size seven. Exterior line count is invariant. Thus the 20 core-and-band cells in the [table](reconciled-bands.tsv) are disjoint. In each cell the audited colouring count equals the independently computed [Burnside domain count](../erdos19-F3-triangle-T7-independent-burnside-receipt.txt). The audits are linked below.

| Private mask | Audited colourings | Already covered by the J cut | At least two non-J lines |
|---:|---:|---:|---:|
| [305418](../t7-305418/README.md) | 33,613,591 | 31,890 | 33,581,701 |
| [2656417](audit-2656417.zip) | 15,100,941 | 11,100 | 15,089,841 |
| [2656529](https://github.com/nicogarrr/erdos-19-efl-n15/commit/f4e4ef4340e27bdd6f065b9383cab3ac59ecd069) | 13,338,787 | 10,096 | 13,328,691 |
| [2664705](audit-2664705.zip) | 26,654,241 | 19,951 | 26,634,290 |
| **Total** | **88,707,560** | **73,037** | **88,634,523** |

The [overlap counter](overlap-burnside.py) and its [reproduced output](overlap-burnside-receipt.txt) count the profiles already covered by the separate bound of at most one exterior long line outside the J triples. The subtraction is relative to that cut. The total is a count of marked orbits in the reconciled slice, not net new credit over earlier publications of two of the four cores, nor a count of unmarked linear spaces.

This package verifies only the stated seven-through-eleven bands. It gives no new result for twelve or more exterior lines, six or fewer private triples, V6, two quintets or the full conjecture. The earlier, separately verified exterior bands together with this slice cover all exterior families at seven private triples.
