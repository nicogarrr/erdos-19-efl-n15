#!/usr/bin/env python3
"""Literal verifier of the hard projected templates, with no endpoint symmetry pruning."""
from itertools import combinations, product
from pathlib import Path
import sys

F = tuple(1 | (3 << (1 + 2 * i)) for i in range(4))
CANDIDATES = [sum(1 << j for j in cut) for cut in combinations(range(15), 7)]
WHOLE = [a for a in CANDIDATES if all((a & t & ~1).bit_count() != 1 for t in F)]
LITERAL = [a for a in CANDIDATES if sum((a & t).bit_count() == 2 for t in F) <= 2]
LITERAL.sort(key=lambda a: -sum((a & t).bit_count() == 1 for t in F))


def good(pack, shore):
    assert shore.bit_count() == 7
    count = [(shore & t).bit_count() for t in pack]
    return count.count(2) == 2 and count.count(1) >= 8


def unpack(t, n):
    return tuple(i for i in range(n) if t >> i & 1)


def mask(vertices):
    return sum(1 << i for i in vertices)


def owners(triple):
    a, b, c = triple
    return {(a, b), (a, c), (b, c)}


def main(path):
    total = 0
    items = [list(map(int, l.split())) for l in Path(path).read_text().splitlines()]
    assert len(items) == 27 and len({tuple(l) for l in items}) == 27
    for row in items:
        a, b, c, e, *types = row
        assert len(types) == 9 and all(0 < t < 512 and t.bit_count() == 3 for t in types)
        projected = [unpack(t, 9) for t in types]
        singleton_histogram = [sum(i >= 4 for i in v) for v in projected]
        assert [singleton_histogram.count(j) for j in range(4)] == [a, b, c, e]
        block_count = [sum(i in tr for tr in projected) for i in range(9)]
        assert all(d <= 6 for d in block_count[:4]) and all(1 <= d <= 4 for d in block_count[4:])
        for i, j in combinations(range(9), 2):
            assert sum(i in t and j in t for t in projected) <= (2 if i < 4 else 1) * (2 if j < 4 else 1)
        def choices(i):
            return (2 * i + 1, 2 * i + 2) if i < 4 else (i + 5,)
        possibilities = [sorted(product(*(choices(i) for i in t)), key=mask) for t in projected]
        assert not any(good(F + tuple(mask(v[0]) for v in possibilities), a) for a in WHOLE)
        by_slot = [[(v, mask(v), owners(v)) for v in group] for group in possibilities]
        initial_owners = set().union(*(owners(unpack(t, 15)) for t in F))
        degrees = [sum(t >> i & 1 for t in F) for i in range(15)]
        taken = []
        def visit(p, used):
            nonlocal total
            if p == 9:
                pack = F + tuple(taken)
                compatible = [unpack(t, 15) for t in pack]
                assert len(set().union(*(owners(t) for t in compatible))) == 39
                assert max(degrees) == 4 and degrees[14] == 0 and min(degrees[:14]) >= 1
                for j, shore in enumerate(LITERAL):
                    if good(pack, shore):
                        k = j // 3
                        LITERAL[j], LITERAL[k] = LITERAL[k], LITERAL[j]
                        break
                else:
                    raise AssertionError(('no registered cut', compatible))
                total += 1
                return
            lower = taken[-1] if p and types[p-1] == types[p] else 0
            for v, m, pairs in by_slot[p]:
                if m <= lower or pairs & used or any(degrees[i] == 4 for i in v):
                    continue
                for i in v:
                    degrees[i] += 1
                taken.append(m)
                visit(p + 1, used | pairs)
                taken.pop()
                for i in v:
                    degrees[i] -= 1
        visit(0, initial_owners)
    assert total == 19440
    print(f'OK {len(items)} hard projected rows, {total} literal labelled lifts without endpoint symmetry')


if __name__ == '__main__':
    assert not sys.flags.optimize
    main(sys.argv[1])
