# At most four nonzero quadruples and one genuine pair are incompatible

Let a 15-point linear space have maximum line size five, exactly two quintets, Q quadruples with 1≤Q≤4, and exactly one genuine pair (2-line). Let a(v), q(v), t(v), d(v) count the anchors, quads, triples and genuine pairs through v. Pair uniqueness gives

    14 = 4a(v) + 3q(v) + 2t(v) + d(v).

Thus d(v) and q(v) have the same parity. With just one genuine pair, exactly two points would have odd q. But each pair of distinct quads shares at most one point, so Σ_v binom(q(v),2)≤binom(Q,2). Since Σ_v q(v)=4Q and floor(q/2)≤binom(q,2), the number of odd-q points is at least

    4Q − 2 Σ_v floor(q(v)/2) ≥ 4Q − 2 binom(Q,2) = Q(5−Q).

For Q=1,2,3,4 this bound is 4,6,6,4, always more than two. Contradiction. This excludes four exact frozen keys of (Q,T) = (4,20), (3,22), (2,24), (1,26), regardless of anchor orientation or support. It supersedes the conditional colouring classification for the first two keys in `q43-dense-z0.md`; that argument is a separate conditional matching construction, not evidence of realization.
