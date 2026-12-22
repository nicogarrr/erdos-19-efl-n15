#!/usr/bin/env python3
"""Literal checks, not an enumeration of the full two-quintet class.
Uses a small incidence-graph search for torso colorings, not the note's modular tables.
"""
from collections import Counter
from itertools import combinations
import json


def norm(s):
    return tuple(sorted(s))


def complete(vertices, large):
    used = set()
    blocks = list(large)
    for line in blocks:
        pp = set(combinations(line, 2))
        assert used.isdisjoint(pp)
        used.update(pp)
    return blocks + [p for p in combinations(vertices, 2) if p not in used]


def assign(lines, k):
    neighbors = [set() for _ in lines]
    for i, j in combinations(range(len(lines)), 2):
        if set(lines[i]).intersection(lines[j]):
            neighbors[i].add(j)
            neighbors[j].add(i)
    result = {}
    def rec(nused):
        if len(result) == len(lines):
            return True
        def banned(i):
            return {result[j] for j in neighbors[i] if j in result}
        def priority(i):
            return (len(banned(i)), len(neighbors[i]), len(lines[i]), -i)
        i = max((j for j in range(len(lines)) if j not in result), key=priority)
        bad = banned(i)
        for c in range(min(nused + 1, k)):
            if c not in bad:
                result[i] = c
                if rec(max(nused, c + 1)):
                    return True
                del result[i]
        return False
    assert rec(0), (lines, k)
    return {e:result[i] for i,e in enumerate(lines)}


def families(V):
    opts = sorted(list(combinations(V, 3)) + list(combinations(V, 4)), key=lambda e:(len(e),e))
    yield ()
    yield from ((e,) for e in opts)
    for e,f in combinations(opts,2):
        if len(set(e)&set(f)) <= 1:
            yield (e,f)


def literal(lines, coloring):
    assert len(lines) == len(set(lines))
    assert set(lines) == set(coloring)
    seen_pairs = Counter()
    seen_vc = set()
    for e,c in coloring.items():
        assert 0 <= c < 15
        seen_pairs.update(combinations(e,2))
        for v in e:
            assert (v,c) not in seen_vc, (e,c,v)
            seen_vc.add((v,c))
    assert seen_pairs == Counter(combinations(range(15),2))
    assert sum(len(e) == 5 for e in lines) == 2


def disjoint():
    A, B, W = range(5), range(5,10), range(10,15)
    ctr = Counter()
    for long in families(W):
        exterior = complete(W,long)
        maxsize = 4 if len(long)==1 and len(long[0])==3 else 5
        for t in range(maxsize+1):
            for S in combinations(W,t):
                fake = [(w,15) for w in S]
                co = assign(exterior+fake,5)
                f = {w:co[w,15] for w in S}
                old = {e:co[e] for e in exterior}
                for exchanged in range(1 if t==0 else 2):
                    C,D=(B,A) if exchanged else (A,B)
                    triples = [norm((C[2],D[(2+3*i)%5],w)) for i,w in enumerate(S)]
                    labsA, labsB={},{}
                    src,T=(labsB,labsA) if exchanged else (labsA,labsB)
                    src[C[2]]=0
                    for i,w in enumerate(S): T[D[(2+3*i)%5]]=f[w]
                    for grp,lab in [(A,labsA),(B,labsB)]:
                        lab.update(zip((q for q in grp if q not in lab), (c for c in range(5) if c not in lab.values())))
                    # Complete pair partition, then color its actual lines only.
                    lines=complete(range(15),[tuple(A),tuple(B),*long,*triples])
                    co2={tuple(A):10,tuple(B):5,**old}
                    for e in lines:
                        if e in co2: continue
                        a=next((v for v in e if v in A),None)
                        b=next((v for v in e if v in B),None)
                        w=next((v for v in e if v in W),None)
                        if a is not None and b is not None: co2[e]=(labsA[a]+labsB[b])%5
                        elif a is not None: co2[e]=5+(a+w-10)%5
                        else: co2[e]=10+(b-5+w-10)%5
                    literal(lines,co2)
                    ctr[(tuple(map(len,long)),t)] += 1
    return ctr


def secant():
    x=0
    A,B,W=range(1,5),range(5,9),range(9,15)
    X=(x,*W)
    ctr=Counter()
    for long in families(X):
        exterior=complete(X,long)
        co=assign(exterior,7)
        xdeg=sum(x in e for e in exterior)
        free=sorted(set(range(7))-{co[e] for e in exterior if x in e})
        alpha=free[0]
        AB, BB=(x,*A),(x,*B)
        lines=complete(range(15),[AB,BB,*long])
        for a in (*A,*B):
            for w in W:
                co[a,w]=7+(a-1+w-9)%8
        if len(free)>=2:
            beta=free[1]
        else:
            a,w=A[0],W[0]
            beta,r=co[x,w],co[a,w]
            co[x,w],co[a,w]=r,beta
        use=sorted(set(range(7))-{alpha,beta})[:4]
        for a in A:
            for b in B:
                co[a,b]=use[(a+b-6)%4]
        co[AB],co[BB]=alpha,beta
        literal(lines,co)
        ctr[(tuple(map(len,long)),xdeg)] += 1
    return ctr


if __name__=='__main__':
    out={}
    for section,fn in [('disjoint',disjoint),('secant',secant)]:
        count=fn()
        out[section]={'literal_colorings':sum(count.values()),'subcounts':[[list(geom),n,num] for (geom,n),num in sorted(count.items())]}
    print(json.dumps({'status':'PASS','scope':'literal controls only','results':out},sort_keys=True,indent=2))
