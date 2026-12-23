#!/usr/bin/env python3
"""Check the arithmetic-key crosswalk, not the colouring or exclusion proofs."""
import argparse
import csv
from collections import Counter
from math import comb
from pathlib import Path


def rows(path):
    with path.open(encoding='utf-8', newline='') as stream:
        data = [r['key'] for r in csv.DictReader(stream, delimiter='\t')]
    assert len(set(data)) == len(data), path
    return set(data)


def parse(key):
    m, z, counts = key.split('/')
    a = tuple(map(int, counts.split('.')))
    assert len(a) == 13 and min(a) >= 0
    return int(m), int(z), a


def disposition(q, t, z):
    if q >= 9:
        if z >= 1 or q >= 13:
            return 'Q9-plus', 'impossible'
        if q in {9, 10, 11, 12} and 0 <= t <= {9: 8, 10: 6, 11: 4, 12: 2}[q]:
            return 'Q9-plus', 'colourable-if-realizable'
    raise AssertionError((q, t, z))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('register', type=Path, help='path to the frozen public n15-register-v31 directory')
    parser.add_argument('--tsv', action='store_true')
    args = parser.parse_args()
    base = rows(args.register / 'base-2167.tsv')
    overlay = rows(args.register / 'overlay-76-F3-W9.tsv')
    assert len(base) == 2167 and len(overlay) == 76 and overlay <= base
    excluded = Counter()
    result = []
    for key in sorted(base - overlay):
        m, z, a = parse(key)
        t, q, quintets, sextets = a[:4]
        h = 15 - z
        leave = comb(h, 2) - sum(comb(k, 2) * n for k, n in enumerate(a, 3))
        assert leave == m - sum(a) - z * h - comb(z, 2) >= 0, key
        even = sum(k * n for k, n in enumerate(a, 3) if k % 2 == 0)
        union_fail = sextets >= 1 and quintets >= 4
        parity_fail = h % 2 == 0 and 2 * leave < h - even
        assert not (union_fail and parity_fail), key
        if union_fail or parity_fail:
            excluded['union' if union_fail else 'parity'] += 1
            continue
        if quintets != 2 or any(a[3:]):
            continue
        if q < 9:
            continue
        band, status = disposition(q, t, z)
        result.append((key, q, t, z, band, status))
    assert excluded == {'union': 51, 'parity': 25}
    seen = {(q, t, z) for _, q, t, z, _, _ in result}
    expected = {(q, t, 0) for q, limit in ((9, 8), (10, 6), (11, 4), (12, 2), (13, 0))
                for t in range(limit + 1)} | {(9, t, 1) for t in range(4)} | {(10, 0, 1)}
    assert seen == expected and len(seen) == len(result)
    counts = Counter((band, status) for _, _, _, _, band, status in result)
    target = {('Q9-plus', 'colourable-if-realizable'): 24, ('Q9-plus', 'impossible'): 6}
    assert counts == target
    if args.tsv:
        print('v31_key\tquadruples_Q\ttriples_T\toutside_support_z\tband\tdisposition_from_proof')
        for row in result:
            print(*row, sep='\t')
    else:
        for (band, status), n in sorted(counts.items()):
            print(f'{band}\t{status}\t{n}')
        print('Crosswalk PASS. Proofs and realizability are not checked by this script.')


if __name__ == '__main__':
    main()
