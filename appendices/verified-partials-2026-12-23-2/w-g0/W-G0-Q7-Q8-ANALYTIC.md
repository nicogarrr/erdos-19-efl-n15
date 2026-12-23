# Ordinary G0 W bank at q=7,8 (eight points)
Let T be a pair-linear family of q triples on eight points, and complete by all uncovered genuine pairs. Give the q triples distinct hues in an eight-hue palette. Write d(v) for triple incidence. The graph of uncovered pairs has degree 7-2d(v), and its edge uv has a list of exactly 8-d(u)-d(v) colours (a genuine pair means their incident triples are disjoint). Colour this leave properly from those lists.

q=8: all d=3, so the leave is a matching and every edge has two free hues.

q=7: total deficiency sum(3-d)=3. Three distributions:
1. One d=0 point, seven d=3: leave is the seven-spoke star. Each spoke has 5 available colours; any subset of ≤5 spokes has union ≥5, and any subset of ≥6 sees all eight colours (a triple covers at most three leaves, the eighth hue is free everywhere). Hall.
2. One d=1 point x, one d=2 y, six d=3: leave degrees 5 and 3 with six leaves, forcing xy and four leaves at x, two at y. Colour xy first. x leaves have remaining lists≥3. If four had union size 3, their original 4-element lists would coincide, forcing identical incident triple sets at different leaves, impossible since they share at most one triple. Hall. y has two leaves of remaining list size≥2. The two stars have disjoint leaves.
3. Three d=2, five d=3: three high vertices have leave degree 3; at least two internal edges (their degrees sum to 9, at most 5 edges to leaves). The internal graph is a path or triangle. Colour internal edges greedily from lists of size 4. In a path, the two ends each have two pendant edges with lists≥2 after excluding their one used hue, and the centre one with list≥1. In a triangle each has one pendant edge with list≥1 after excluding two hues; the two remaining leaves form one independent genuine pair of list size 2. Thus all lists can be coloured without collisions.

No guard on marks, rainbow or cyclic hue is asserted. This proves G0 q7 and q8 unconditionally on a pure eight-point triple pack; q5 and q6 also pass independent labelled enumeration (see JS+log).
