#!/usr/bin/env python3
"""Validate supplemental cap-4 witnesses and append them to audited input.
Usage: python3 f1_verify_54442_v5.py AUTOS [5] < bank-54443.txt > bank-54442.txt
The required parent bank hash is fixed by the accompanying proof.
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
extras = []
rounds = int(sys.argv[2]) if len(sys.argv)>2 else 5
assert rounds == 5

for j in range(1, rounds+1):
    with open(path/f'f1_54442_extra_v{j}.json') as file:
        literal = json.load(file)
    extras.extend(literal)
auto = Path(sys.argv[1]).open()
assert int(auto.readline()) == len(data)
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
    masks = list(map(int, read().split()))
    long = [tuple(l) for l in data[idx][0]]
    occupied = 0
    for l in long:
        bits = pairmask(l)
        assert not occupied & bits
        occupied |= bits
    full = long + [p for j, p in enumerate(P) if not occupied >> j & 1]
    assert masks == [sum(1<<p for p in l) for l in full if len(l)<=3] and len(masks)==n
    ng = int(auto.readline())
    assert 0 <= ng <= 10
    for _ in range(ng):
        perm = list(map(int,auto.readline().split()))
        assert sorted(perm) == list(range(10))
        assert {tuple(sorted(perm[p] for p in l)) for l in full} == set(full)
    print(*masks)
    for _ in range(b):
        print(read().strip())
    for v in by_core.get(idx, []):
        assert len(v) == n + 10
        print(*v)
assert not read() and not auto.read()
print(f'PASS: {len(extras)} supplemental exterior witnesses, plus all automorphisms on all ranks.', file=sys.stderr)
