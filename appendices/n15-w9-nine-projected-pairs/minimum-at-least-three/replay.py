#!/usr/bin/env python3
"""Compatibility certificate for P=9, all s>=3; no torso enumeration."""
from collections import Counter
from itertools import combinations, permutations
from compat import check_compat

V=range(9)
FIXED=frozenset((0,i) for i in (1,2,3))
CHOICES=tuple(combinations(range(1,9),2))

def cycles(lengths):
    result=set(); a=0
    for n in lengths:
        assert n>=3
        for j in range(n):
            result.add(tuple(sorted((a+j,a+(j+1)%n))))
        a+=n
    assert a==9 and len(result)==9
    return frozenset(result)

def q_lower_bound(leave):
    deg=Counter(v for e in leave for v in e)
    odd={v for v,d in deg.items() if d%2}
    return 1 if len(odd)==4 and not any(set(e)<=odd for e in leave) else 2

def main():
    roots=0
    for lengths in ((9,),(6,3),(5,4),(3,3,3)):
        n,fail,example=check_compat(cycles(lengths),0)
        assert n>0 and fail==0,example
        roots+=n
        print(f'2-regular profile {lengths}: {n} root partitions; no failures')
    print(f'2-regular total: {roots} root partitions')
    raw=set()
    for es in combinations(CHOICES,6):
        deg=[0,1,1,1,0,0,0,0,0]
        for a,b in es:
            deg[a]+=1; deg[b]+=1
            if deg[a]>3 or deg[b]>3:
                break
        else:
            raw.add(es)
    size_raw=len(raw)
    groups=[]
    for pi in permutations((1,2,3)):
        for pj in permutations(range(4,9)):
            mp=(0,)+pi+pj
            groups.append({e:tuple(sorted((mp[e[0]],mp[e[1]]))) for e in CHOICES})
    assert len(groups)==720
    count=Counter(); seen=0
    while raw:
        es=min(raw)
        orb={tuple(sorted(mp[e] for e in es)) for mp in groups}
        assert orb<=raw
        raw-=orb; seen+=len(orb)
        L=FIXED|frozenset(es)
        q=q_lower_bound(L)
        n,fail,example=check_compat(L,q)
        count[q,'orbits']+=1; count[q,'labels']+=len(orb); count[q,'roots']+=n
        assert n>0 and fail==0,(q,es,n,fail,example)
    expect={(1,'labels'):2040,(1,'orbits'):7,(1,'roots'):15031,
            (2,'labels'):190166,(2,'orbits'):499,(2,'roots'):757606}
    assert count==expect and seen==size_raw==192206
    for q in (1,2):
        print(f'max degree 3, q lower bound {q}: {count[q,"labels"]} labeled leaves, {count[q,"orbits"]} orbits, {count[q,"roots"]} root partitions; no failures')
    # Independent boundary fixtures. The star+edge is outside the degree
    # hypothesis and cannot meet the claimed matching size for q=0.
    K33=frozenset((u,v) for u in (0,1,2) for v in (3,4,5))
    assert q_lower_bound(K33)==2 and not check_compat(K33,2)[1]
    star=frozenset((0,i) for i in range(1,9))|{(1,2)}
    s,f,_=check_compat(star,0)
    assert s and f==s
    print(f'controls: K3,3 accepted for q>=2; out-of-scope 8-star+edge rejected ({f}/{s}) for the q=0 matching demand')

if __name__=='__main__':
    main()
