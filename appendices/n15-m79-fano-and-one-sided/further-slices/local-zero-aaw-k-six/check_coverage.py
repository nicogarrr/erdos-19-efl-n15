#!/usr/bin/env python3
from collections import Counter
import csv
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def read(name):
    return [json.loads(x) for x in (ROOT/name).read_text().splitlines()]

def key(r):
    return r['h'], r['k'], r['p'], r['q'], tuple(r['profile']), tuple(r['deficit'])

with (ROOT/'COMPONENTS.tsv').open() as src:
    components = list(csv.DictReader(src, delimiter='\t'))
B = read('baseline/map.jsonl')
assert len(B) == 1358
M = {key(r) for r in B if r['k'] == 6 and r['status'] == 'gap-after-pin'}
assert len(M) == 278
assert not any(r['k'] == 6 and r['status'] == 'pin-covered' for r in B)
C = set()
for b in components:
    D = read(f"{b['directory']}/fixtures.jsonl")
    K = {key(r) for r in D}
    assert len(K) == len(D) == int(b['subcells']) and K <= M and not K & C
    C |= K
    print(b['directory'], len(K))
assert C == M
print('By h:', sorted(Counter(k[0] for k in C).items()))
print('PASS:', len(C), 'new deficit subcells, zero uncovered at k=6 in the baseline map')
