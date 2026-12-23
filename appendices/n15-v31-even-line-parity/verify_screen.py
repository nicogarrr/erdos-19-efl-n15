#!/usr/bin/env python3
"""Recompute the parity exclusion rows from the adjacent frozen v31 input."""
import csv
from collections import Counter
from math import comb
from pathlib import Path

here = Path(__file__).resolve().parent
register = here.parent / 'n15-register-v31'

def records(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

base = records(register / 'base-2167.tsv')
overlay = {r['key'] for r in records(register / 'overlay-76-F3-W9.tsv')}
expected = records(here / 'erdos19-v31-even-line-parity-audit.tsv')
actual = []
removed = Counter()
for row in base:
    key = row['key']
    _, z, profile = key.split('/')
    a = dict(zip(range(3, 16), map(int, profile.split('.')), strict=True))
    n = 15 - int(z)
    r = comb(n, 2) - sum(a[k] * comb(k, 2) for k in a)
    e = sum(a[k] for k in range(4, 16, 2))
    s = sum(k * a[k] for k in range(4, 16, 2))
    skip = [name for name, drop in [('overlay', key in overlay),
            ('five lines', a[6] >= 1 and a[5] >= 4),
            ('original even-support', n % 2 == 0 and 2*r < n-s)] if drop]
    if len(skip) > 1:
        raise SystemExit(f'overlapping prior exclusions at {key}')
    if skip:
        removed[skip[0]] += 1
        continue
    lo = max(0, s - e*(e-1), 0 if n % 2 else n-2*r)
    hi = min(n, s, 2*r if n % 2 else n)
    if lo <= hi:
        continue
    high = max(k for k in a if a[k])
    if high == 4:
        family = 'L4'
    elif high == 5:
        family = f'F{a[5]}'
    elif high == 6 and a[6] == 1 and a[5] in (0, 1):
        family = 'W9' if a[5] == 0 else 'sextet+quintet'
    else:
        raise SystemExit(f'unexpected family at {key}')
    actual.append(dict(zip(expected[0].keys(), map(str, (key, family, n, r, e, s, lo, hi)), strict=True)))
if len(base) != 2167 or removed != {'overlay': 76, 'five lines': 51, 'original even-support': 25}:
    raise SystemExit(f'unexpected frozen register counts: {len(base)}, {removed}')
if len(expected) != 29 or sorted(actual, key=lambda x: x['key']) != sorted(expected, key=lambda x: x['key']):
    raise SystemExit(f'TSV mismatch: computed {len(actual)} rows, expected {len(expected)}')
print('2,015 screened keys; all 29 listed parity exclusions reproduced.')
