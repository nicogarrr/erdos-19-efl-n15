# Erdős #19: when local Hall tests do not extend a 15-point precolouring

This is one linear space with 82 lines. It is properly colourable with 15 colours. The example shows that passing Hall's test separately at every residual star does not guarantee that a particular precolouring extends globally.

## Fixture

Let `A={0,1,2,3,4}`, `B={5,6,7,8,9}`, `C={10,11,12,13}`, and `p=14`. The lines are A, B, C and every pair not inside one of those three sets, so the lines cover exactly the 105 pairs, once each. Put `A_i=i`, `B_i=5+i`, and `Z_s=10+s` for `i,s=0,...,4`. Use colours 0 through 14, and initially precolour the three anchors with colour 14, `A_i Z_s` with `(i+s) mod 5`, `B_i Z_s` with `5+((i+s) mod 5)`, and `p c` with `c` for `c` in C. This properly precolours 57 lines. Every uncoloured edge belongs to the `K_{5,5}` between A and B and initially has the four-colour list `{10,11,12,13}`.

With the outside of the `p`-star fixed, its 14 lists pass Hall on all 16,383 nonempty subsets. Swap colours 4 and 9 on `A_0 p` and `B_0 p`. The precolouring is still proper. All 31 nonempty subsets of each of the ten residual stars now satisfy Hall, but no global completion exists: the four common colours can each cover at most five edges (a matching), and colours 4 and 9 can each cover at most one edge because their appearances are confined to a single endpoint on one wing. The 25 edges have capacity at most 22.

## Exactly six changes with the outside of the star fixed

In every proper recolouring that keeps all precoloured lines not through `p` fixed, the four `p c` lines must use the four colours 10–13: each such line's endpoint `c` already sees all ten band colours and anchor colour 14. These four lines exhaust that band at `p`. A line from `p` to A can therefore keep its unique original low-band colour (0–4) or cross to the upper band (5–9); a line to B can keep its unique original upper-band colour or cross to the low band. The ten remaining lines at `p` use all ten band colours, so the number crossing each way is the same, say `q`.

Each freed band colour is available to the residual edges only at the unique endpoint on its original wing where it was freed: the fixed outside precolour leaves that colour on every other endpoint of that wing. It adds matching capacity at most one. The residual 25 edges therefore require `25 <= 4*5+2q`, so `q >= 3` and at least six precoloured lines must change. Permuting the four `p c` colours cannot lower this bound.

Three swaps suffice: exchange the two colours at `A_i p` and `B_i p` for `i=0,1,2`. On the matching `j-i=2 mod 5` between `A_i` and `B_j`, use colours `4,0,1,9,5` in order of `i`. Use colours `10,11,12,13` on the four matchings with `j-i=0,1,3,4 mod 5`, respectively. The literal witness is a proper colouring of all 82 lines and differs from the original precolouring on exactly six lines.

## Reproduce and scope

Run `sha256sum -c SHA256SUMS` and `python3 verify.py` from this directory. The checker reconstructs the geometry and available colours from the exact literal, checks all Hall subsets, and validates the final witness. The counting argument above is what proves minimality over arbitrary recolourings at `p` with the outside fixed. Without that restriction, no minimality claim is made. This is not a result for every `5+5+4+1` configuration or a counterexample to the Erdős–Faber–Lovász conjecture.

Nicolás Iglesias Garcia suggested checking Hall on the entire star after the local recolouring, rather than only on the five lines under consideration. AI tools assisted construction, proof checking, and literal verification. No priority claim is made.
