# Erdős #19: W9 closed through seven smaller long lines

On 15 points, assume exactly one sextet, no other line of size at least five, and at most seven more lines of size three or four. All four disjoint ranges now admit a proper 15-line-colouring, with no restriction on the number of uncovered pair lines or the total number of lines. Across the four ranges: 2,565,893 orbit keys, 178,960,660 literal line assignments and 269,418,765 pair owners checked. These are not global registry credits or counts of labelled spaces. Eight or more smaller long lines are outside the result.

| Range | Orbit keys | Line assignments | Pair owners |
| --- | ---: | ---: | ---: |
| [At most six](../n15-w9-at-most-six/) | 205,948 | 14,921,471 | 21,624,540 |
| [Seven, Q at least 4](../n15-w9-seven-qge4/) | 440,138 | 28,289,833 | 46,214,490 |
| Seven, Q=2 or 3 | 1,466,192 | 101,964,091 | 153,950,160 |
| Seven, Q=0 or 1 | 453,615 | 33,785,265 | 47,629,575 |

Q is the number of quadruples among the smaller long lines. The last two ranges have separate producer archives and independent verifiers with receipts. The producer ZIP notes describe how to regenerate the pinned witness streams: obtain `exactly-six.zip` from the [at-most-six reproduction bundle](../n15-w9-at-most-six/reproduction.zip), extract `literal-6-packed.tsv`, and pass it to the appropriate `replay-7-*.sh` for each Q. The large witness streams are regenerated rather than included in these two ZIPs. The independent readers check the regenerated orbits, exact domain mass and proper colouring. Check `SHA256SUMS` before use.
