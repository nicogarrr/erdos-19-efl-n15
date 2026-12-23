# A 15-point space with an isolated quintet

Private candidate proof for independent review. A quintet is *isolated* if no other line of size at least three meets it. Every order-15 finite linear space with an isolated quintet has a proper line-colouring with 15 colours. The argument does not assume that the quintet is unique, but does not give any whole F1 arithmetic key without the isolation hypothesis.

## 1. Balance the exterior classes

Let A be the isolated quintet and W its ten-point complement. Isolation means that all crossing lines are individual pairs in K(5,10), and W itself is a linear space. A class of a proper line-colouring is made of disjoint lines. We first colour W with 15 available colours, at most three lines in each colour. The 10-point EFL case follows from Kirchweger, Peitl and Szeider, Proposition 9 and Theorem 14 (the reduced result at n<=12), so start with any proper 10-colouring. Let k be the number of its nonempty classes, and a,b the numbers of size four and five, respectively. No class has more than five lines because each line has at least two points. Every size-five class is a perfect matching of five pair lines.

If W contains any nonpair line, then it has at most 43 lines: replacing a triple by the three pairs increases line count by two, and the loss for a larger line is at least two as well. At any point on a nonpair line there are at most seven genuine pair lines, since the nonpair line already owns at least two of its nine neighbours. Thus b<=7: each size-five class consumes a distinct genuine pair line through that point. Also k+3a+4b<=43, by counting at least one line per occupied class and including the excess from these two kinds.

Reduce each size-four class to three lines by moving one, and each size-five class by moving two. We can combine groups as follows, using fresh colours independent of the starting palette.

1. For two size-four classes, move one line from each and put the moved lines in one fresh colour. The first class contains a pair, because four lines of size at least three would use at least twelve points. That pair touches at most two lines of the second class, so the other moved line can avoid it.
2. For one size-four and one size-five class, move a pair from the size-four class and any two of the at least three members of the size-five class that avoid it. The three moved pairs take one fresh colour.
3. For three size-five classes, move two pairs from each into two new colours, each consisting of one pair from each original matching. Find the first triple of disjoint pairs greedily: an edge blocks at most two edges in a matching; the two disjoint chosen edges block at most four edges in the last matching. Delete the three chosen edges from the three matchings. Their new supports differ, since each omits the endpoints of its own chosen edge, and those three edges are distinct. Choose one of the size-four matchings with a vertex missing from the support of another one, and choose its edge through that vertex. This edge meets at most one edge of the second matching, leaving at least three. At least two edges of the third matching avoid the chosen edge; choose one of those. It meets at most two of the at least three remaining choices in the second matching, so a disjoint edge of the second matching completes the second triple. Hence the two required groups are distinct and disjoint within each colour.

For x mixed groups of the second kind, then pairing remaining size-four classes and grouping remaining size-five classes in threes, the number of fresh colours is at most

```
x + ceil((a-x)/2) + ceil(2(b-x)/3).
```

Remainders take a fresh colour each; size-five remainders require at most two moved lines per colour. The exact finite integer check in `verify_isolated_quintet.py` proves that some 0<=x<=min(a,b) makes this quantity at most 15-k, under 0<=k<=10, a+b<=k, b<=7 and k+3a+4b<=43. It does not require any other fact about the starting colouring. If W has only pairs, use a 9-colour 1-factorization of K10 instead (obtained by the usual round-robin construction), and group its nine size-five classes into three groups as in step 3. This uses precisely 15 colours and every class has size three. Alternatively in this special case the full space has m=96 and follows from the ordinary high-m KPS reduction. We have obtained the required balanced colouring in every case.

## 2. Choose the reserve and complete the crossing pairs

Call a vertex of W a zero if it lies on no nonpair line of W. Such a vertex sees nine lines; that is the maximum, and exactly these vertices attain it. Choose the colour alpha for the quintet so that at most five zero vertices in W do not see alpha. If there are at most five zeros, any colour works. If there are six or seven zeros, pick the colour on any pair between two zeros. There cannot be eight or nine zeros when a nonpair line is present, since each such line contains at least three points. If all ten are zeros, the preceding construction has three disjoint pairs in every colour, so any colour works. Giving alpha to A does not cause any conflict with W.

For each w in W we need five distinct colours not already used at w or reserved on A; each colour may be used by at most five vertices w. Form a bipartite capacity network: capacity five from the source to each w; capacity one from w to any permitted colour, omitting alpha; capacity five from every colour to the sink. For a subset S of W of size s, let h_c be the number of its vertices covered by internal lines of colour c, and let d_c=s-h_c count legal destinations of c from S. The min-cut condition for a flow of value 50 is

```
sum over c != alpha of min(5,d_c) >= 5s for every S.
```

Indeed, holding the source-side point set S fixed, put each colour on whichever side charges the smaller of its sink capacity and its incoming capacity from S; the other ten-minus-s points contribute five each. Integer flow gives a simple bipartite graph of chosen point-colour pairs, degree five at every w and degree at most five at each colour. Its edges split into five matchings by the bipartite edge-colouring theorem (or complete it to a 5-regular bipartite multigraph and iteratively apply Hall). Each matching meets every w once, because each w has degree five. Assign a different vertex of A to each matching. This colours the crossing pair at that vertex and w by its matched colour; colours at each endpoint are distinct and never conflict with a previously coloured line.

## 3. Check every cut

For s<=5 there is no truncation of d_c. Every w has at least five permitted colours because it sees at most nine internal colours and alpha discards at most one more. For s>=6 define

```
D_s(h) = max(0,h-s+5).
```

We need the sum of D_s(h_c) over the fourteen nonreserved colours to be at most 70-5s. A class with h covered points in S owns at least f(h) pairs in S, where f(h) is the minimum sum of binomial(size,2) over three groups of total size h. The sizes count points of S on the at most three lines of the class; allow empty groups. Balancing the group sizes minimizes the cost, and distinct colours own distinct pairs. Thus the sum of f(h_c) is at most binomial(s,2). The finite pointwise inequalities checked by the Python file give:

| s | Bound on D_s(h) | Bound on total |
|--:|:--|--:|
| 7 | f(h)+1 | 21+14=35 |
| 8 | f(h) | 28 |
| 9 | 2 f(h)/3 | 24 |
| 10 | 4 f(h)/9 | 20 |

For s=6 let p be the number of nonreserved colours with h_c>0. The total deficit is sum(h_c)-p. If p<=12, each included summand h_c-1 is at most f(h_c)+2, yielding at most 15+24=39. If p=14, sum(h_c)<=54, yielding at most 40. If p=13, a total deficit exceeding 40 could occur only with sum(h_c)=54. That forces every point of S to see nine internal colours, all nonreserved, and hence all six points are zeros missing alpha. The choice of alpha rules this out. For p=13 the deficit is therefore at most 53-13=40. The bound 70-5s now holds in every case, finishing the proof.

## Source and checks

* Kirchweger, Peitl and Szeider (SAT 2023), Proposition 9 and Theorem 14: https://drops.dagstuhl.de/storage/00lipics/lipics-vol271-sat2023/LIPIcs.SAT.2023.13/LIPIcs.SAT.2023.13.pdf
* Run `python3 verify_isolated_quintet.py` with assertions active. It checks the integer grouping range and all pointwise cut inequalities, not a census of linear spaces. The matching moves, reserve and flow arguments are the written proof above.
