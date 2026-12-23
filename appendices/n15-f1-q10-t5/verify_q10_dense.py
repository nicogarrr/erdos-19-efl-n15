#!/usr/bin/env python3
"""Replay higher triple counts directly from the exact (0,10) parent census."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from verify import verify_colouring
from verify_augment import canonical, rows

N = 15
Q = 10
SIZES = [5] + [4]*Q
PAIRS = tuple(combinations(range(N), 2))
PBIT = {ab: 1<<i for i, ab in enumerate(PAIRS)}
STARS = tuple(sum(PBIT[ab] for ab in PAIRS if i in ab) for i in range(N))
TRIPLES = tuple((abc, sum(PBIT[ab] for ab in combinations(abc, 2)),
                 sum(1<<v for v in abc)) for abc in combinations(range(N), 3))
PARENT_SHA = 'de0cbbe6c28387c68237ed3667c737c963b3f4d189f2334ceee1008a62198894'


def points(z, shared):
    assert shared == canonical(0, Q, shared)
    lengths = [s - sum(bool(m & (1<<i)) for m in shared) for i, s in enumerate(SIZES)]
    assert min(lengths) >= 0
    geom = list(shared)
    for i, length in enumerate(lengths):
        geom.extend([1<<i]*length)
    geom.extend([0]*z)
    assert len(geom) == N
    assert max((geom[a]&geom[b]).bit_count() for a,b in PAIRS) <= 1
    return geom


def all_packs(feasible, k):
    if not k:
        yield ()
        return
    if len(feasible) < k:
        return
    union = 0
    counts = [0]*N
    for abc, edge, verts in feasible:
        union |= edge
        for a in abc:
            counts[a] += 1
    spare = union.bit_count()-3*k
    if spare < 0 or sum((union & star).bit_count() % 2 for star in STARS) > 2*spare:
        return
    # Decide all lines through one point at once. In this star the other
    # endpoints must be disjoint. NONE is among the possible decisions.
    host = min((i for i in range(N) if counts[i]), key=lambda i: (counts[i], i))
    hbit = 1<<host
    star = tuple(x for x in feasible if x[2] & hbit)
    away = tuple(x for x in feasible if not x[2] & hbit)
    def choose(j, slots, seen, spent, chosen):
        if len(away) >= slots:
            for suffix in all_packs(tuple(x for x in away if not x[1]&spent), slots):
                yield chosen + suffix
        if slots:
            for i in range(j, len(star)):
                abc, edges, vbits = star[i]
                others = vbits ^ hbit
                if not others & seen:
                    yield from choose(i+1, slots-1, seen|others, spent|edges, chosen+(abc,))
    yield from choose(0, k, 0, 0, ())


def main():
    if not __debug__:
        raise SystemExit('do not run with -O')
    cli=ArgumentParser()
    cli.add_argument('t', type=int, choices=range(5,12))
    cli.add_argument('parent', type=Path)
    cli.add_argument('witnesses', type=Path)
    a=cli.parse_args()
    assert sha256(a.parent.read_bytes()).hexdigest() == PARENT_SHA
    t=a.t
    verified, incidences = set(), 0
    for z,sig,colour in rows(a.witnesses,(t,Q)):
        key=(z,sig)
        assert key not in verified and sig == canonical(t,Q,sig)
        incidences+=verify_colouring(t,Q,z,sig,colour)
        verified.add(key)
    assert sum(1 for _ in a.witnesses.open(encoding='ascii')) == len(verified)
    parents, actual, raw = set(), set(), 0
    for z,sig,_ in rows(a.parent,(0,Q)):
        assert (z,sig) not in parents
        parents.add((z,sig))
        geom=points(z,sig)
        avail=sum(PBIT[a,b] for a,b in PAIRS if not geom[a]&geom[b])
        assert avail.bit_count() == 35
        T=tuple(x for x in TRIPLES if x[1]&avail==x[1])
        for pack in all_packs(T,t):
            assert len(pack)==t
            raw+=1
            h=geom.copy()
            for j,abc in enumerate(pack,len(SIZES)):
                for v in abc: h[v]|=1<<j
            child = (h.count(0), canonical(t,Q,tuple(sorted(x for x in h if x.bit_count()>=2))))
            assert child in verified, child
            actual.add(child)
    assert len(parents)==5021 and actual==verified
    print(f'PASS t={t} q={Q} parents={len(parents)} packs={raw} orbits={dict(sorted(Counter(z for z,_ in actual).items()))} pair_owners={105*len(actual)} colour_incidences={incidences}')

if __name__=='__main__':
    main()
