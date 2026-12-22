#!/usr/bin/env python3
"""Exhaust local A-line precolor patterns when no one-exterior A line is a quadruple.

Local types 0, 1, 2 mean no small point, a B point, or a C point. The type's
number is the forbidden anchor, if nonzero. An extra cross edge identifies the
small point on two lines at different centers. Such edges form a matching and
never connect equal A labels. The shared line, if present, uses both centers and
cannot identify its small point with another line. Wing capacity is four.
These are patterns of A lines, not a census of 15-point linear spaces.
"""
from collections import Counter
from itertools import combinations, permutations, product


def classify(shared):
    if shared:
        at_y, at_z = (0, 1, 4), (2, 3, 4)
        centers = ({0}, {0}, {1}, {1}, {0, 1})
        rows = (0, 1, 0, 1, 2)
    else:
        at_y, at_z = (0, 1, 2), (3, 4, 5)
        centers = ({0}, {0}, {0}, {1}, {1}, {1})
        rows = (0, 1, 2, 0, 1, 2)
    indices = range(len(rows))
    base = {(i, j) for i, j in combinations(indices, 2)
            if rows[i] == rows[j] or centers[i] & centers[j]}
    colorings = []
    for ycols, zcols in product(permutations(range(1, 5), 3), repeat=2):
        color = dict(zip(at_y + at_z, ycols + zcols))
        if any(color[i] != c for i, c in zip(at_y, ycols)):
            continue
        if any(color[i] == color[j] for i, j in base):
            continue
        colorings.append(tuple(color[i] for i in indices))
    result = Counter()
    for kind in product(range(3), repeat=len(rows)):
        potential = [(i, j) for i in at_y for j in at_z
                     if i < j and (i, j) not in base and kind[i] == kind[j] != 0]
        for count in range(4):
            for extra in combinations(potential, count):
                if len({v for e in extra for v in e}) != 2 * count:
                    continue
                if any(kind.count(w) - sum(kind[i] == w for i, j in extra) > 4
                       for w in (1, 2)):
                    continue
                good = [c for c in colorings if all(c[i] != kind[i] for i in indices)
                        and all(c[i] != c[j] for i, j in extra)]
                block = any(rows[i] == rows[q] and rows[j] == rows[p] and kind[i] == kind[p]
                            for (i, j), (p, q) in combinations(extra, 2))
                result['local patterns'] += 1
                if good:
                    acceptable = False
                    for color in good:
                        epsilon = [i for i in indices if color[i] == 4]
                        if not epsilon or (len(epsilon) == 1 and len(centers[epsilon[0]]) == 1):
                            acceptable = True
                        if len(epsilon) == 2 and all(kind[i] and len(centers[i]) == 1 for i in epsilon):
                            acceptable = True
                    assert acceptable, (shared, kind, extra, good)
                    result['covers accepted precolor shape'] += 1
                else:
                    result['no precolor'] += 1
                    if block:
                        result['no precolor: same-wing crossed block'] += 1
                    else:
                        assert shared and count in (1, 2), (shared, kind, extra)
                        if count == 1:
                            e, = extra
                            assert kind[4] == kind[e[0]] and kind[:4].count(kind[4]) >= 3
                            result['no precolor: shared one-diagonal diamond'] += 1
                        else:
                            assert kind[extra[0][0]] != kind[extra[1][0]]
                            result['no precolor: shared opposite-wing two-diagonal K5'] += 1
    return result


if __name__ == '__main__':
    for shared in (False, True):
        print('yz meets A:', shared)
        for key, count in sorted(classify(shared).items()):
            print(f'{key}: {count}')
