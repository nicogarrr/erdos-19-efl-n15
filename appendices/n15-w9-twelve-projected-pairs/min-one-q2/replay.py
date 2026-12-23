#!/usr/bin/env python3
"""P12, s(0)=1, q=2: full labeled leave orbit census and local controls."""
from collections import Counter
from itertools import combinations, permutations, combinations_with_replacement

V=set(range(9)); E=frozenset(combinations(sorted(V),2))
FIX=(0,7,8); STAR=frozenset((0,i) for i in range(1,7))
N=frozenset(range(1,7)); C=tuple(sorted(E-STAR-frozenset(combinations(FIX,2))))
B={k:[(T,frozenset(combinations(T,2))) for T in combinations(range(1,9),k)] for k in (3,4)}
CYCLE=frozenset((i,i+1) for i in range(1,6))|{(1,6)}
PATH=frozenset(tuple(sorted(e)) for e in ((7,4),(4,2),(2,5),(5,6),(6,8),(1,3)))

def verify(L,blocks):
    seen=set(L)
    for b in blocks:
        if tuple(sorted(set(b)))!=b or len(b) not in (3,4) or not set(b)<=V:return False
        F=frozenset(combinations(b,2))
        if F&seen:return False
        seen.update(F)
    return seen==E

def coverings(X):
    L=STAR|frozenset(X); left=E-L-frozenset(combinations(FIX,2))
    quad=[(b,F) for b,F in B[4] if F<=left]
    tri=[(b,F) for b,F in B[3] if F<=left]
    by={e:[(b,F) for b,F in tri if e in F] for e in left}
    out=[]
    def visit(R,T):
        if not R:
            blocks=(FIX,)+T; assert verify(L,blocks)
            out.append(blocks);return
        for b,F in min(([(b,F) for b,F in by[e] if F<=R] for e in sorted(R)),key=len):
            visit(R-F,T+(b,))
    for (a,A),(b,B_) in combinations(quad,2):
        if not A&B_:visit(left-A-B_,(a,b))
    return out

def relabel(X):
    for a in permutations(range(1,7)):
        for b in ((7,8),(8,7)):
            mp=(0,)+a+b
            yield frozenset(tuple(sorted((mp[u],mp[v]))) for u,v in X)

def checks(X,ts,profile):
    L=STAR|X
    four=[set(es) for es in combinations(sorted(L),4) if len(set().union(*map(set,es)))==8]
    assert not any(a.isdisjoint(b) for a,b in combinations(four,2))
    assert bool(four)==(profile=='P6+K2')
    for blocks in ts:
        s={w:sum(len(b)-2 for b in blocks if w in b) for w in V}
        assert s[0]==1 and all(s[w]>=3 for w in V-{0})
        critical={w for w in V-{0} if s[w]==3}
        assert critical<=N
        for u,v in combinations(sorted(critical),2):
            assert sum(u in e or v in e for e in X)>=3
        if profile=='C6':
            for es in combinations(sorted(X),3):
                S=set().union(*map(set,es))
                if len(S)==6:assert S==N

def main():
    c6=tuple(sorted(CYCLE)); path=tuple(sorted(PATH)); C6orb=set(relabel(CYCLE)); Porb=set(relabel(PATH))
    assert len(C6orb)==60 and len(Porb)==360 and not C6orb&Porb
    group=[]
    for a in permutations(range(1,7)):
        for b in ((7,8),(8,7)):
            mp=(0,)+a+b
            group.append({e:tuple(sorted((mp[e[0]],mp[e[1]]))) for e in C})
    remaining=set(combinations(C,6)); seen=orbits=0; results=Counter()
    while remaining:
        X=remaining.pop(); remaining.add(X)
        orbit={tuple(sorted(mp[e] for e in X)) for mp in group}
        assert orbit<=remaining
        remaining-=orbit; seen+=len(orbit); orbits+=1
        ts=coverings(X)
        if not ts:continue
        F=frozenset(X)
        assert F in C6orb or F in Porb
        typ='C6' if F in C6orb else 'P6+K2'
        checks(F,ts,typ)
        results[typ]+=len(orbit)*len(ts)
        print(f'{typ}: {len(orbit)} leaves; {len(ts)} decompositions per leave; pairs-excluded and four-matching checks passed')
    assert seen==296010 and orbits==485 and results=={'C6':120,'P6+K2':720}
    print(f'TOTAL leaves={seen} orbits={orbits} decompositions={sorted(results.items())}')
    witness=coverings(c6)[0]; L=STAR|CYCLE
    assert verify(L,witness) and not verify(L,witness[:-1]) and not verify(L,witness+(witness[0],))
    assert coverings(path)
    assert not coverings(tuple(combinations((1,2,3,4),2)))
    count=0
    for d in range(7):
        for ps in combinations_with_replacement(range(5),d):
            if ps.count(4)>1 or sum(ps)>9:continue
            assert all(i<=g for i,g in enumerate(sorted(8-p for p in ps),1)),(d,ps)
            count+=1
    print(f'controls: {count} Hall-size profiles; two positive leaves; extra-K4 rejected; missing or duplicate blocks rejected')

if __name__=='__main__':main()
