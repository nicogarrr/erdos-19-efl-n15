#!/usr/bin/env python3
"""Verify the explicit exterior permutations used by the profile checker.
Run f1_isolated_verify.py to check the exterior catalogue. Use Python without -O.
"""
from pathlib import Path
import gzip
import json

path = Path(__file__).resolve().parent
assert __debug__
with gzip.open(path/'f1_isolated_colours.json.gz', 'rt') as file:
    data = json.load(file)
with open(path/'f1_exterior_automorphisms.txt') as file:
    words = iter(map(int, file.read().split()))
assert next(words) == len(data) == 4919
checked = 0
for core in data:
    long_lines = set(map(tuple, core[0]))
    count = next(words)
    assert 0 <= count <= 10
    for _ in range(count):
        p = tuple(next(words) for _ in range(10))
        assert sorted(p) == list(range(10))
        assert {tuple(sorted(p[x] for x in line)) for line in long_lines} == long_lines
        checked += 1
assert next(words, None) is None
assert checked == 3466
print(f'PASS: {checked} exterior automorphisms across {len(data)} cores.')
