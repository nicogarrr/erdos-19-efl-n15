# Support and incidence exclusions

Assume a finite linear space on 15 points, with exactly two quintets and no larger line. Let `z` be the number of points on no line of size at least three, and `Q` the number of quadruples. All points counted by `z` lie outside the two quintets. Every quadruple uses at least two exterior points: a non-anchor line meets each quintet at most once. Each pair is used by exactly one line.

## At least one point off support and at least nine quadruples

For disjoint quintets there are at most four supported exterior points if `z >= 1`, so the quadruples have at most six possible exterior pairs. For secant quintets with `z >= 2`, the same bound applies. For secant quintets with `z = 1`, there are five supported exterior points and ten available exterior pairs. If any quadruple uses at least three exterior points, it spends at least three exterior pairs. Then nine quadruples would spend at least eleven pairs, impossible. Thus every quadruple uses exactly two exterior points and one private point from each quintet. In either private part, each of the four private points can occur in at most two such quadruples, since each consumes two different contacts with the five supported exterior points. Hence `Q <= 8`, a contradiction.

## Thirteen or more quadruples

For disjoint quintets, there are only five exterior points and at most four quadruples through each of them: each spends three of its fourteen contacts. Hence `2Q <= 20`. If the anchors meet, there are eight private points, one intersection, and six exterior points. A private point has ten contacts not owned by its anchor, the intersection has six, and an exterior point has fourteen. The total number of quadruple incidences is at most `8 floor(10/3) + floor(6/3) + 6 floor(14/3) = 50`. But thirteen quadruples require 52. This second exclusion is also in the [dense proof](proof.md).

These are nonexistence results, not colourings. In the frozen v31 crosswalk, they exclude five `z = 1` keys and the one `Q = 13, z = 0` key.
