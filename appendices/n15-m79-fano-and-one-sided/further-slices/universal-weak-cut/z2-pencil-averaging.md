# Pure m79 with two isolates: an analytic cut bound

**Theorem.** Let H be a 15-vertex linear 3-uniform hypergraph with 13 triples and exactly two isolated vertices. Some seven-element set A has at most one triple meeting A in exactly two vertices. The complementary side W has size eight. This theorem does not assert the existence of a zero-AAW cut or a signed colouring predicate.

## Common setup

There are 13 supported vertices with total ternary degree 39. Therefore the maximum degree d is at least 3. Linearity gives 2d distinct neighbors for any degree-d vertex, so d ≤ 6. Choose a center o of degree d. Its d pencil triples are o together with disjoint pairs of supported points, called petals. The remaining 12 − 2d supported points are called free. A residual triple avoids o and cannot contain both partners of any petal, by pair ownership. If it contains j free points, its 3 − j other points lie on distinct petals. In every cut used below A contains o and each petal is wholly included in A or wholly omitted. Therefore no pencil triple counts as AAW. For an average strictly below two, integrality gives an actual cut with at most one AAW.

## d = 6

There are no free supported points. Choose A to consist of o, both isolates and two uniformly chosen full petals. A residual triple meets three distinct petals and is AAW exactly when the chosen petals are two of those three. Thus its probability of contributing is 3 / C(6,2) = 1/5. There are seven residual triples, so the mean is 7/5 < 2.

## d = 5

There are two free points. Let a,b,c count the eight residual triples containing respectively zero, one and two free points. Then a+b+c=8 and c≤1, since at most one triple can use the pair of free points. Both cut families put o and both isolates in A.

- X adds two full petals, with mean (3a+b)/10. A zero-free residual contributes for three of the ten petal choices, a one-free residual for one of them, and a two-free residual for none.
- Y adds one full petal and both free points, with mean (2b+4c)/5. A one-free residual requires either of its two petals; a two-free residual requires avoiding its only petal. The zero-free type cannot contribute.

If the mean in Y is below two, use Y. Otherwise b+2c≥5, so 3a+b=24−2b−3c≤14+c≤15. The mean in X is then at most 3/2 < 2.

## d = 4

There are four free points. Let a,b,c,e count the nine residual triples with zero, one, two and three free points. Then a+b+c+e=9 and c+3e≤6, since there are only six pairs of free points and each is used at most once. All three families put o and both isolates in A.

- X adds two full petals, with mean (3a+b)/6, by the same numerator as in d=5 with six petal choices.
- Y adds one full petal and two free points, choosing both parts independently and uniformly. Its mean is (6b+7c+12e)/24. For a one-free residual, requiring its free point and either of its petals gives probability (2/4)(2/4)=1/4. For a two-free residual, using its petal and exactly one free point or avoiding its petal and using both gives (1/4)(4/6)+(3/4)(1/6)=7/24. For a three-free residual, choose two of its three free points out of the six possible pairs, probability 1/2. The zero-free type contributes zero.
- Z adds all four free points and no petal. Its AAW count is exactly c.

If Z does not give at most one AAW, c≥2, so e≤1. If X does not have mean below two either, 3a+b≥12, so 2b+3c+3e≤15. Consequently 6b+7c+12e≤45−2c+3e≤44<48. Hence Y gives the desired mean.

## d = 3

All 13 support degrees are exactly three, since their sum is 39 and each is at most three. There are six free points. Write a,b,c,e for the counts of the ten residual triples with zero, one, two and three free points. Counting incidences of the free points gives b+2c+3e=18.

- X puts o, both isolates and two full petals in A, with mean (3a+b)/3. Only the zero-free and one-free types contribute, with probability 3/3 and 1/3 respectively.
- Y puts o, both isolates, one full petal and two free points in A. Uniform independent choices give mean 2(b+c)/9+e/5. For a one-free residual, the probability is (2/3)(2/6)=2/9. For a two-free residual, the probability is (1/3)(8/15)+(2/3)(1/15)=2/9. For a three-free residual it is 3/15=1/5. The zero-free type cannot contribute.
- Z puts o and all six free points in A, so its AAW count is c. The isolates are in W for this family.

If Z fails, then c≥2. If Y fails to have mean below two, use a+b+c+e=10 to rewrite that inequality as 10a+e≤10. Thus either a=1 and e=0, or a=0. If a=1 and e=0, the two count equations give b=0 and the mean in X is 1. If a=0, the count equations give b=e+2 and c=8−2e. Then c≥2 implies e≤3 and b≤5, so the mean in X is at most 5/3 < 2. This proves the theorem in the last case.

## Separate observation: d = 7 forces no isolates and gives at most two AAW analytically

This is not part of the z=2 theorem. If d=7, the seven petals exhaust the other 14 vertices. Choose A as the center and three uniformly chosen full petals. Each of the six residual triples uses three distinct petals. A residual contributes exactly when the chosen petals contain two of those three and one of the four other petals, of probability 12/C(7,3)=12/35. Neither a pencil line nor any other type contributes. The mean is 72/35 < 3, proving existence with at most two AAW in this band. This averaging argument does not recover the independently certified bound at most one for d=7.
