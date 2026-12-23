#!/usr/bin/env python3
"""Check the logged exact witnesses by finding actual genuine-line colours.

No factorization, no fictitious removals, and no quota flow. At each private,
require distinct selected colours for the actual genuine positions. At each
quintet point, require distinct colours across its marks and genuine positions.
"""
import argparse
from collections import Counter, defaultdict
from pathlib import Path


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length() - 1
        m -= b


def cells_for(lines, marks):
    union = 0
    outside = []
    for need, marks_r in zip((5, 4, 4, 3, 0), marks, strict=True):
        assert marks_r.bit_count() == need and not (union & marks_r)
        union |= marks_r
        occupied = 0
        for i in bits(marks_r):
            assert not (occupied & lines[i])
            occupied |= lines[i]
        outside.append(tuple(bits(1023 ^ occupied)))
    return outside


def check_and_find(lines, marks, colours, available):
    out = cells_for(lines, marks)
    mark_colours = [tuple(colours[i] for i in bits(m)) for m in marks]
    assert all(len(set(row)) == len(row) for row in mark_colours)
    available = tuple(map(set, map(bits, available)))
    used_r = list(map(set, mark_colours))
    used_x = [set() for _ in range(10)]
    genuine = [(r, x) for r, xs in enumerate(out) for x in xs]
    assigned = {}

    def dfs(rem):
        if not rem:
            return True
        choices = []
        for r, x in rem:
            options = available[x] - used_r[r] - used_x[x]
            if not options:
                return False
            choices.append((len(options), r, x, options))
        _, r, x, options = min(choices)
        later = tuple(z for z in rem if z != (r, x))
        for c in sorted(options):
            used_r[r].add(c); used_x[x].add(c); assigned[r, x] = c
            if dfs(later):
                return True
            used_r[r].remove(c); used_x[x].remove(c); del assigned[r, x]
        return False

    assert dfs(tuple(genuine)), 'no explicit genuine-line assignment'
    # Verify the concrete assignment again as a list of physical lines.
    # Long exterior lines have already been independently reconstructed by verify_bank.py.
    lifted_to = {i: 10 + r for r, m in enumerate(marks) for i in bits(m)}
    actual = [(set(bits(mask)) | ({lifted_to[i]} if i in lifted_to else set()), c)
              for i, (mask, c) in enumerate(zip(lines, colours, strict=True))]
    actual.extend(({10 + r, x}, assigned[r, x]) for r, x in genuine)
    actual.append((set(range(10, 15)), 14))
    seen = [set() for _ in range(15)]
    for pts, c in actual:
        for j in pts:
            assert c not in seen[j]
            seen[j].add(c)
    assert all(assigned[r, x] in available[x] for r, x in genuine)
    return [[assigned[r, x] for x in xs] for r, xs in enumerate(out)]


def main():
    assert __debug__
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('bank', type=Path)
    p.add_argument('trace', type=Path)
    p.add_argument('receipt', type=Path)
    a = p.parse_args()
    observed = defaultdict(list)
    for l in a.trace.read_text().splitlines():
        label, *s = l.split()
        assert label == 'EXACTPASS' and len(s) == 7
        core, f, aa, b, c, single, var = map(int, s)
        assert 0 <= core < 4919 and single == -1
        observed[core].append(((f, aa, b, c, 0), var))
    counts = {}
    for row in a.receipt.read_text().splitlines()[1:]:
        core, *_, exact, gap = map(int, row.split('\t'))
        assert not gap and core not in counts
        counts[core] = exact
    assert list(counts) == list(range(4919))
    assert all(len(observed[k]) == v for k, v in counts.items())
    with a.bank.open() as bank:
        assert int(bank.readline()) == len(counts)
        for index, exact in counts.items():
            n, k = map(int, bank.readline().split())
            lines = list(map(int, bank.readline().split()))
            assert len(lines) == n
            variants = [bank.readline() for _ in range(k)]
            assert len({m for m, _ in observed[index]}) == exact
            for marks, v in observed[index]:
                assert marks[-1] == 0 and all(m > 0 and m >> n == 0 for m in marks[:4]) and 0 <= v < k
                row = list(map(int, variants[v].split()))
                assert len(row) == n + 10
                check_and_find(lines, marks, row[:n], row[n:])
        assert not bank.read()
    print(f'PASS: {sum(counts.values())} direct assignments of genuine-line colours on {sum(bool(v) for v in counts.values())} cores.')


if __name__ == '__main__':
    main()
