# Even-line incidence parity: 29 exclusions in the frozen order-15 register

## Statement

Let a finite linear space on 15 points have `z` points on no line of size at least three. Let `N = 15 - z` be the number of remaining points, and let `R` be the number of genuine two-point lines with both endpoints among those `N` points. Let `E` count all even-sized lines of size at least four, and let `S` be the sum of their sizes. If `O` is the number of points incident with an odd number of those even-sized lines, then

```text
max(0, S - E(E - 1), N - 2R if N is even) <= O
O <= min(N, S, 2R if N is odd).
```

The condition that applies only at one parity of `N` is omitted at the other parity.

## Proof

At a point `v` in the support, write `e_v` for the number of incident even-sized lines of size at least four and `d_v` for the degree in the graph of the `R` genuine pairs. Counting the other `N - 1` points by the lines through `v` gives `d_v ≡ N - 1 - e_v (mod 2)`. The graph has at most `2R` odd-degree vertices. Thus `O <= 2R` if `N` is odd, and `N - O <= 2R` if `N` is even. Also `O <= N` and `O <= S`.

For every nonnegative integer `e`, the indicator that `e` is odd is at least `e - 2 binom(e,2)`. Sum over the support. Since every pair of distinct even lines shares at most one point, `sum_v binom(e_v,2) <= binom(E,2)`. Substituting `sum_v e_v = S` gives `O >= S - E(E - 1)`.

## Frozen calculation

Input: `appendices/n15-register-v31/` in `nicogarrr/erdos-19-efl-n15` at commit `6a65fa552d6cc8a4afe0455f39b2f42c477849fa`.

1. Start with `base-2167.tsv`. Remove the 76 rows in `overlay-76-F3-W9.tsv`, the 51 rows with at least one sextet and at least four quintets, and the 25 rows satisfying the original even-support test `N even and 2R < N - S`. These three removals are disjoint and leave 2,015 rows.
2. For each remaining row, parse the counts `a_k` by line size `k`, from 3 to 15. Compute `R = binom(N,2) - sum_{k=3}^{15} a_k binom(k,2)`, `E = sum_{even k>=4} a_k`, and `S = sum_{even k>=4} k a_k`. A row is impossible if the lower bound for `O` exceeds the upper bound.
3. This excludes exactly **29** rows: 8 with maximum line size four, 2 with exactly one quintet and maximum size five, 4 with exactly two quintets and maximum size five, 4 with exactly three quintets and maximum size five, 7 with a unique sextet and no quintet, and 4 with a unique sextet and one quintet. The TSV gives the bounds for each row.

Result file: `erdos19-v31-even-line-parity-audit.tsv`, SHA-256 `9e71b4b0035c0d09db71764316b115f8fec9b51634628c69e8a4cb66de1600cc`. The result is an arithmetic exclusion screen, not a census or a colouring. Before reporting net progress, deduplicate against other proofs of impossibility.

## Two-quintet adjudication

The four two-quintet rows with a single genuine pair are all impossible, in either anchor orientation. Here `N = 15`, `R = 1`, `E = Q` and `S = 4Q`, so the upper bound is two and the lower bound is `Q(5-Q)`, which is four or six for `Q=1,2,3,4`.

| Frozen key | (Q,T) | Lower bound | Conclusion |
| --- | --- | ---: | --- |
| `027/00/20.4.2.0.0.0.0.0.0.0.0.0.0` | (4,20) | 4 | Impossible |
| `028/00/22.3.2.0.0.0.0.0.0.0.0.0.0` | (3,22) | 6 | Impossible |
| `029/00/24.2.2.0.0.0.0.0.0.0.0.0.0` | (2,24) | 6 | Impossible |
| `030/00/26.1.2.0.0.0.0.0.0.0.0.0.0` | (1,26) | 4 | Impossible |

The earlier matching proof for (4,20) and (3,22) is conditional on geometry that does not exist. It does not give separate colourability credit. The four rows in this table are included in the 29, not additional to them.
