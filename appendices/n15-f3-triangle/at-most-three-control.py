#!/usr/bin/env python3
from collections import Counter
from itertools import combinations, permutations

P = frozenset(range(15))
ANCHORS = ((0,1,2,10,11), (3,4,5,9,11), (6,7,8,9,10))
# The three rows in each layout have reflection centers 0, 1, 2.
LAYOUTS = (
    ((0,1,2,13,14),(1,5,6,11,12),(2,7,9,10,12)),
    ((0,1,2,13,14),(1,5,6,11,12),(2,8,9,10,11)),
    ((0,1,2,13,14),(1,5,7,10,12),(2,8,9,10,11)),
    ((0,1,2,13,14),(1,6,8,9,11),(2,7,9,10,12)),
    ((0,1,3,12,14),(1,4,6,11,13),(0,2,4,9,10)),
    ((0,1,3,12,14),(1,4,6,11,13),(2,5,8,11,14)),
    ((0,1,3,12,14),(1,4,6,11,13),(2,7,8,11,12)),
    ((0,1,3,12,14),(1,4,8,9,13),(2,6,7,12,13)),
    ((0,2,4,11,13),(1,3,6,11,14),(2,5,7,12,14)),
)

def blocks(Q):
    J = [Q[1]&Q[2], Q[0]&Q[2], Q[0]&Q[1]]
    assert all(len(b)==1 for b in J) and len(set(J))==3
    I = frozenset.union(*J)
    G = [q-I for q in Q] + [P-frozenset.union(*Q)]
    assert list(map(len, G))==[3]*4
    return G, J


MAPS = [[tuple(sum(((t>>j)&1)<<i for i,j in enumerate(p)) for t in range(1<<k))
         for p in permutations(range(k))] for k in range(4)]

def fingerprint(X, G, J):
    hit = [sum(1<<i for i,F in enumerate(X) if v in F) for v in range(15)]
    V = [[hit[v] for v in g] for g in G]
    W = [hit[next(iter(j))] for j in J]
    return min((tuple(sorted((tuple(sorted(M[t] for t in V[i])),M[W[i]]) for i in range(3))),
                tuple(sorted(M[t] for t in V[3]))) for M in MAPS[len(X)])


def legal(F, Q):
    return all(len(F&q)<=1 for q in Q)


def compatible(X):
    return all(len(f&g)<=1 for f,g in combinations(X,2))


def reflected(F, c):
    return all((2*c-v)%15 in F for v in F)


def literal(Q, extra):
    used = set()
    consumed = set()
    for c,F in list(enumerate(Q))+list(extra):
        assert 0<=c<15 and reflected(F,c)
        for v in F:
            assert (v,c) not in used
            used.add((v,c))
        for e in combinations(sorted(F),2):
            assert e not in consumed
            consumed.add(e)
    for u,v in combinations(range(15),2):
        if (u,v) in consumed:
            continue
        c = 8*(u+v)%15  # 2*8=1 mod 15
        assert (u,c) not in used and (v,c) not in used
        used.update(((u,c),(v,c)))
        consumed.add((u,v))
    assert len(consumed)==105


def main():
    legal_sets = [frozenset(L) for k in (3,4) for L in combinations(P,k)]
    Q = tuple(map(frozenset, ANCHORS))
    G,J=blocks(Q)
    options=[F for F in legal_sets if legal(F,Q)]
    types=[{fingerprint((),G,J):()}]
    for k in range(1,4):
        result={}
        for X in types[k-1].values():
            for F in options:
                if any(len(F&g)>1 for g in X):
                    continue
                Y=(*X,F)
                result[fingerprint(Y,G,J)]=Y
        types.append(result)
    actual=[set() for _ in range(4)]
    expected = [set(d) for d in types]
    for layout in LAYOUTS:
        Q=tuple(map(frozenset,layout))
        assert all(reflected(q,c) for c,q in enumerate(Q))
        G,J=blocks(Q)
        symmetric=[(c,F) for F in legal_sets if legal(F,Q) for c in range(3,15) if reflected(F,c)]
        for k in range(4):
            for choices in combinations(symmetric,k):
                if any(len(F&H)>1 or (c==d and F&H) for (c,F),(d,H) in combinations(choices,2)):
                    continue
                mark=fingerprint(tuple(F for _,F in choices),G,J)
                if mark not in actual[k]:
                    literal(Q,choices)
                    actual[k].add(mark)
    assert actual==expected, [len(e-a) for e,a in zip(expected,actual)]
    assert [len(t) for t in types]==[1,11,118,1749]
    for k,t in enumerate(types):
        print(k, 'additional long lines:', len(t), 'profiles, direct colouring checks:', len(actual[k]),
              'by sizes:', sorted(Counter(tuple(sorted(map(len,X))) for X in t.values()).items()))
    print('PASS: nine anchor templates, all locally marked profiles with at most three additional long lines.')


if __name__=='__main__':
    main()
