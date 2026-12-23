#!/usr/bin/env python3
"""Independent witness and coverage verifier for the remaining Q6/Z1/T9 cases.
Invocation: python3 verify-q6-z1-t9.py q6-z1-t9-colourings.json.gz
Only the Python standard library is used. No calls to a coloring solver.
"""
from collections import Counter
from itertools import combinations, permutations, product
import gzip
import json
import sys

A, B, U = tuple(range(4)), tuple(range(4, 8)), tuple(range(8, 13))
x, y = 13, 14
anchors = (A+(x,), B+(x,))
W5 = tuple(combinations(U, 2))
P5 = tuple(dict(zip(U, p)) for p in permutations(U))
allpairs = frozenset(combinations(range(15), 2))


def pairs(L):
    return frozenset(combinations(sorted(L), 2))


def verify_certificate(path):
    with gzip.open(path, 'rt') as f:
        rows = json.load(f)
    found = set()
    for u, longlines, coloured in rows:
        key = (u, tuple(tuple(L) for L in longlines))
        assert key not in found, key
        found.add(key)
        colours = [set() for i in range(15)]
        used = set()
        actual = []
        for L, c in coloured:
            L = tuple(L)
            assert L == tuple(sorted(set(L))) and len(L) >= 2 and 0 <= c < 15
            assert not (set(L) & colours[c]), (key, L, c)
            colours[c].update(L)
            pp = pairs(L)
            assert not (pp & used), (key, L)
            used.update(pp)
            if len(L) >= 3:
                actual.append(L)
        assert used == allpairs
        assert tuple(sorted(actual)) == key[1]
    return found


def first_use(seq):
    d = {}
    return tuple(d.setdefault(c, len(d)) for c in seq)


def coverage():
    targets = set()
    counts = Counter()
    shapes = Counter()
    lifts = Counter()
    Pa = pairs(anchors[0]) | pairs(anchors[1])
    for u in (5, 6):
        for C in combinations(W5, u):
            for X in (combinations(U, 3) if u == 5 else [()]):
                if pairs(X).intersection(C):
                    continue
                # Compare every relabeling, rather than deleting generated orbits.
                for p in P5:
                    moved = tuple(sorted(tuple(sorted((p[a],p[b]))) for a,b in C))
                    if (moved, tuple(sorted(p[w] for w in X))) < (C, X):
                        break
                else:
                    shapes[u] += 1
                    Ls = []
                    for sequence in product(range(4), repeat=u):
                        if first_use(sequence) != sequence:
                            continue
                        if any(sequence[i] == sequence[j] and set(C[i]).intersection(C[j])
                               for i,j in combinations(range(u), 2)):
                            continue
                        Ls.append(sequence)
                    for sA,sB in product(Ls, repeat=2):
                        if len(set(zip(sA,sB))) != u:
                            continue
                        lifts[u] += 1
                        Q = [(a,b+4,w,v) for a,b,(w,v) in zip(sA,sB,C)]
                        if X:
                            Q.append(X+(x,))
                        free = allpairs.difference(Pa, *(pairs(q) for q in Q))
                        lists = [[], []]
                        for T in combinations(range(14), 3):
                            p = pairs(T)
                            if p <= free:
                                lists[int(T[0] in A and T[1] in B and T[2] in U)].append((T,p))
                        other,trans = lists
                        for k in range(11-u-len(pairs(X))):
                            for Ns in combinations(other, k):
                                deleted = frozenset.union(frozenset(), *(p for _,p in Ns))
                                if len(deleted) != 3*k:
                                    continue
                                todo = [(T,p) for T,p in trans if not (p & deleted)]
                                def choose(available, remaining, seen, TT):
                                    if remaining == 0:
                                        long = tuple(sorted(anchors+tuple(Q)+tuple(t for t,_ in Ns)+TT))
                                        key = (u,long)
                                        assert key not in targets
                                        targets.add(key)
                                        counts[u,k] += 1
                                        return
                                    for i,(t,p) in enumerate(available[:max(0,len(available)-remaining+1)]):
                                        if not (p & seen):
                                            suffix = [z for z in available[i+1:] if not (z[1] & p)]
                                            choose(suffix, remaining-1, seen|p, TT+(t,))
                                choose(todo, 9-k, frozenset(), ())
    assert dict(shapes) == {5:4, 6:6}, shapes
    assert dict(lifts) == {5:38, 6:94}, lifts
    assert dict(counts) == {(5,0):56,(5,1):406,(5,2):384,(6,1):30,(6,2):262,(6,3):116,(6,4):102}, counts
    return targets, shapes, lifts, counts


if __name__ == '__main__':
    cert = verify_certificate(sys.argv[1])
    expected, shapes, lifts, sizes = coverage()
    assert cert == expected, (len(cert-expected),len(expected-cert))
    print('FAV', len(cert), dict(shapes), dict(lifts), dict(sorted(sizes.items())))
