from collections import Counter
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
BANDS = {
    'map-k2': (2, 3, 9, 31),
    'k3': (3, 4, 10, 92),
    'k4-h6-h10': (4, 6, 10, 136),
    'k4-h11': (4, 11, 11, 18),
    'k5-h7-h11': (5, 7, 11, 213),
    'k5-h12': (5, 12, 12, 18),
}


def read(path):
    return [json.loads(line) for line in (ROOT / path).read_text().splitlines()]


def key(r):
    return r['h'], r['k'], r['p'], r['q'], tuple(r['profile']), tuple(r.get('deficit', ()))


M = read('map-k2/map.jsonl')
assert len(M) == 1358 and len({key(r) for r in M}) == len(M)
B = {key(r) for r in M if r['k'] <= 5 and r['status'] == 'gap-after-pin'}
covered = set()
for name, (k, low, high, n) in BANDS.items():
    D = read(f'{name}/fixtures.jsonl')
    K = {key(r) for r in D}
    assert len(K) == len(D) == n and not K & covered
    assert all(a[1] == k and low <= a[0] <= high for a in K)
    assert K <= B
    covered |= K
assert B == covered
print('baseline', len(M), dict(sorted(Counter(r['status'] for r in M).items())))
for k in range(6):
    pin = sum(r['k'] == k and r['status'] == 'pin-covered' for r in M)
    proof = sum(a[1] == k for a in B)
    print(f'k={k}: pin {pin}, new {proof}, total {pin + proof}')
print('PASS', len(covered), 'new deficit subcells; zero uncovered for k<=5 in this map')
