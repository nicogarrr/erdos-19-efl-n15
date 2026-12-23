#!/usr/bin/env python3
import argparse
from collections import Counter
import gzip
from itertools import combinations
from pathlib import Path
import re
from struct import pack

N = 15
PENCIL = 1 << 12
UNSUP = 3 << 13
VALID = (1 << N) - 1

def points(mask):
    out = []
    while mask:
        b = mask & -mask
        out.append(b.bit_length() - 1)
        mask -= b
    return out

def key(masks):
    return pack('<13H', *masks)

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--bfs', type=Path)
    a = p.parse_args()
    verified = set()
    for i in range(12):
        r = Path(f'receipts/window-{i:02d}.log').read_text().splitlines()[0]
        m = re.fullmatch(r'range=(\d+):(\d+) seeds=420 depth4=35 depth5=(\d+) depth6=(\d+) depth7=(\d+) min0=(\d+) min1=0 min2=0', r)
        assert m, (i, r)
        lo, hi, _, _, n, zero = map(int, m.groups())
        assert [lo, hi] == [35*i, 35*(i+1)] and n == zero
        count = 0
        with gzip.open(f'witness/window-{i:02d}.tsv.gz', 'rt') as f:
            for line in f:
                *ms, cut, claimed = map(int, line.split('\t'))
                assert len(ms) == 13 and claimed == 0 and 0 < cut <= VALID
                ts = [points(mask) for mask in ms]
                assert all(0 < mask <= VALID and not mask & UNSUP for mask in ms)
                assert all(len(t) == 3 for t in ts)
                deg = Counter(v for t in ts for v in t)
                assert set(deg) == set(range(13)) and deg[12] == max(deg.values()) == 6
                assert all(mask & PENCIL for mask in ms[:6]) and not any(mask & PENCIL for mask in ms[6:])
                assert len({pair for t in ts for pair in combinations(t, 2)}) == 39
                A = set(points(cut))
                assert len(A) == 7 and not any(len(A.intersection(t)) == 2 for t in ts)
                canon = key([v & ~PENCIL for v in ms])
                assert canon not in verified
                verified.add(canon)
                count += 1
        assert count == n
        print(f'{i:02d}\t{lo}\t{hi}\t{count}\t{count}\t0\t0')
    if a.bfs:
        with a.bfs.open() as f:
            for pos, row in enumerate(f):
                idx, *ms = map(int, row.split('\t'))
                assert idx == pos and len(ms) == 13
                verified.remove(key(ms))
        assert not verified
        print('BFS SET EQUALITY')
    else:
        print(f'VALID DISTINCT WITNESSES {len(verified)}')

if __name__ == '__main__':
    main()
