#!/usr/bin/env python3
"""Validate supplemental cap-4 witnesses and append them to audited input.
Usage: python f1_verify_two_by_three_extra.py < certified.txt > extended.txt
certified.txt must first be produced by f1_at_most_one_heavy.py in this directory.
"""
from collections import Counter, defaultdict
from pathlib import Path
import gzip
import json
import sys

from f1_isolated_verify import P, pairmask

assert __debug__
path = Path(__file__).resolve().parent
with gzip.open(path/'f1_isolated_colours.json.gz', 'rt') as file:
    data = json.load(file)
with open(path/'f1_with_two_five_extra_v2_4.json') as file:
    extras = json.load(file)
by_core = defaultdict(list)
for idx, colours, avail in extras:
    assert 0 <= idx < len(data)
    long = [tuple(l) for l in data[idx][0]]
    occupied = 0
    for l in long:
        occupied |= pairmask(l)
    full = long + [p for j, p in enumerate(P) if not occupied >> j & 1]
    assert len(full) == len(colours)
    used = [set() for _ in range(10)]
    for l, c in zip(full, colours):
        assert 0 <= c < 14
        for v in l:
            assert c not in used[v]
            used[v].add(c)
    assert len(avail) == 10
    for v, row in enumerate(avail):
        assert len(row) == len(set(row)) == 5
        assert all(0 <= c < 14 and c not in used[v] for c in row)
    assert max(Counter(c for a in avail for c in a).values()) <= 4
    by_core[idx].append([*[c for l,c in zip(full,colours) if len(l)<=3], *[sum(1<<c for c in row) for row in avail]])
read = sys.stdin.readline
assert int(read()) == len(data) == 4919
print(len(data))
for idx in range(len(data)):
    n, b = map(int, read().split())
    print(n, b + len(by_core.get(idx, [])))
    print(read().strip())
    for _ in range(b):
        print(read().strip())
    for v in by_core.get(idx, []):
        assert len(v) == n + 10
        print(*v)
assert not read()
print(f'PASS: {len(extras)} supplemental exterior witnesses.', file=sys.stderr)
