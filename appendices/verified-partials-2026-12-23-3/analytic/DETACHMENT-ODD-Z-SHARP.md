# Improved odd-z fixed-core detachment selection

Scope: an already properly line-coloured complete linear space on m points using a palette of m old hues (unused hues are allowed). D is the maximum number of incident hues at a point and L is the maximum number of points covered by one hue. Adjoin z pure exterior points, with all new lines genuine pairs. Assume the previously established pure detachment criterion: a selection of z distinct hues free at every core point, with use a_c at most z per hue and at most z odd values of z-a_c, is sufficient for the extension. The proof below guarantees that selection for every odd z under

    m >= 2D+2L-2.

Together with the separate even-z construction this is an all-parity sufficient condition, not a resolution of EFL. The selection proof depends on the stated complete-core geometry, not on arbitrary row/column prohibition matrices. We do not prove the pure detachment criterion itself here.

For m=1, use the direct trivial core selection. For m>=2, D>=1 and L>=2 (the hue of any actual core line covers at least two points). The palette includes z fresh hues, free everywhere.

## SDR anchoring and pair selection

The available-old-hue bipartite graph (core points vs m old hues) has minimum degree >=m/2 on both shores: each point has >=m-D, each hue is free at >=m-L points, and the bound implies m>=2D, m>=2L. Hence there exists an SDR picking one available old hue per point, using each old hue exactly once. For z=1 these are the final selections and exactly one odd deficit (the sole fresh hue) remains.

Let z=2t+1, t>=1. Pair the points arbitrarily, leaving one singleton when m is odd. Each pair forbids at most 2D-1 old hues because the unique line owning the pair gives a shared used hue. Consequently the common available old hues per pair number >=m-2D+1>=2L-1. Exclude its two distinct SDR anchor hues; the resulting old list has >=2L-3 choices. Each old hue is forbidden on at most L pair blocks before excluding the anchors, and at most L+1 after.

For each pair choose 2t distinct common hues from that list and the z fresh hues, allowing every hue (old or fresh) to be chosen on at most t pair blocks. Give both members of the pair the same choices, in addition to their separate SDR anchors. A singleton, if present, takes its old anchor and 2t arbitrary distinct fresh hues. The pair-stage column cap t is valid for both kinds of hues. Old hues have odd use at most 2t+1, fresh hues have use at most 2t+1 regardless of a singleton. Only fresh hues can have odd deficit, thus at most z. All remaining claims are to construct the pair-stage selection.

## Hall with capacities

For x selected pair blocks, a unit-edge max-flow Hall criterion is that the sum over hues of min(t, their incidence count within the selected blocks) is at least 2tx. The z fresh hues contribute z min(t,x). If x<=t this suffices. For x>t the required remaining old supply is

    2tx - (2t+1)t = t(2(x-t)-1).

Each pair has at least 2L-3 old options, so (since x>=t)

    sum_old min(t,deg(c)) >= (t/x) sum_old deg(c) >= t(2L-3).

For x<=L+t-1 this meets the demand. If x>=L+t+1 then each old hue is available on >=x-L-1>=t blocks, giving supply mt; this also meets the demand since 2x<=m.

The only critical size is x=L+t. Each old hue is available on at least t-1 pair blocks. Let b count the deficient hues attaining exactly t-1. The old capacity is mt-b. It is enough to prove b<=t(2D-1), since

    mt-b >= t(m-2D+1) >= t(2L-1),

the needed supply at the critical size.

## Deficient hues

A deficient hue must be forbidden on exactly L+1 of these selected pair blocks. Therefore its original geometric incidence covers exactly L points in L distinct selected pairs, and its own unique anchor is assigned in the additional selected pair. In particular every deficient hue is fully supported on the selected 2x points and cannot be a hue shared by the two points in any selected pair. Each selected pair has at least one original shared (therefore nondeficient) hue. Its two points together have at most 2(D-1) incidences in deficient hues. Summing yields

    b L <= 2(D-1) x.

Also, as the anchors are a globally bijective SDR, each deficient hue is the anchor of a distinct selected point. Hence b<=2x.

For t>=2 and L>=2, (L+t)/L<=t, so

    b <= 2(D-1)(L+t)/L <= 2(D-1)t <= (2D-1)t.

For t=1 we have x=L+1. If D<=L, then b<=2(D-1)(1+1/L)<2D, giving b<=2D-1 by integrality. If D>=L+2, then b<=2x=2L+2<=2D-1. In the only remaining case D=L+1, the sole candidate violation is b=2L+2. Then equality holds in the incidence bound: every selected point has exactly L deficient used hues and a unique nondeficient used hue (since D=L+1). The bound on m forces m>=4L, so at least m-2(L+1)>=2L-2>=2 points are outside the selected blocks. No deficient hue covers any outside point. For every selected point v, every line containing v and an outside point must therefore have v's unique nondeficient hue. Properness makes it one and the same line through v; it contains every outside point. For any two selected points their respective such lines intersect in at least two outside points, so by linearity they are identical. This unique line contains all selected and outside points, i.e. all m points, contradicting L<m. Thus b<=2L+1=2D-1 here also.

Every Hall inequality now holds, so the pair-stage selection exists. The anchors, pair choices and singleton choices meet the pure detachment criterion with the stated improved bound for every odd z. No claim is made for arbitrary exterior hyperedges, precoloured core palettes larger than m, or global EFL.
