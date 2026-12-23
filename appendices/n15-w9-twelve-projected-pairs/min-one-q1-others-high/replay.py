#!/usr/bin/env python3
"""P12, s(0)=1, q=1 and s>=3 off x: full labeled leave orbit census and local controls."""
from collections import Counter
from itertools import combinations, permutations, combinations_with_replacement

V=set(range(9)); E=frozenset(combinations(sorted(V),2))
FIX=(0,7,8); STAR=frozenset((0,i) for i in range(1,7))
N=frozenset(range(1,7)); C=tuple(sorted(E-STAR-frozenset(combinations(FIX,2))))
B={k:[(T,frozenset(combinations(T,2))) for T in combinations(range(1,9),k)] for k in (3,4)}
PATH=frozenset(tuple(sorted(e)) for e in ((5,3),(3,7),(7,4),(4,8),(8,6),(6,2)))
CYCLE=frozenset((i,i+1) for i in range(1,6))|{(1,6)}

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
            if all(sum(len(b)-2 for b in blocks if w in b)>=3 for w in V-{0}):out.append(blocks)
            return
        for b,F in min(([(b,F) for b,F in by[e] if F<=R] for e in sorted(R)),key=len):
            visit(R-F,T+(b,))
    for a,A in quad:
        visit(left-A,(a,))
    return out

def relabel(X):
    for a in permutations(range(1,7)):
        for b in ((7,8),(8,7)):
            mp=(0,)+a+b
            yield frozenset(tuple(sorted((mp[u],mp[v]))) for u,v in X)

def checks(X,ts):
    assert max(sum(v in e for e in X) for v in V)==2
    assert not any(len(set().union(*map(set,es)))==8 for es in combinations(sorted(X),4))
    for blocks in ts:
        s={w:sum(len(b)-2 for b in blocks if w in b) for w in V}
        assert s[0]==1 and all(s[w]>=3 for w in V-{0})
        crit={w for w in V-{0} if s[w]==3}
        for U in combinations(sorted(crit),3):
            assert sum(bool(set(U)&set(e)) for e in X)>=3

def main():
    Porb=set(relabel(PATH)); assert len(Porb)==720
    group=[]
    for a in permutations(range(1,7)):
        for b in ((7,8),(8,7)):
            mp=(0,)+a+b
            group.append({e:tuple(sorted((mp[e[0]],mp[e[1]]))) for e in C})
    remaining=set(combinations(C,6)); seen=orbits=total=0
    while remaining:
        X=remaining.pop(); remaining.add(X)
        orbit={tuple(sorted(mp[e] for e in X)) for mp in group}
        assert orbit<=remaining
        remaining-=orbit; seen+=len(orbit); orbits+=1
        ts=coverings(X)
        if not ts:continue
        assert frozenset(X) in Porb and len(ts)==1
        checks(frozenset(X),ts)
        total+=len(orbit)*len(ts)
        print(f'P7+isolated: {len(orbit)} leaves; {len(ts)} decomposition per leave')
    assert (seen,orbits,total)==(296010,485,720)
    print(f'TOTAL leaves={seen} orbits={orbits} target decompositions={total}')
    witness=coverings(tuple(sorted(PATH)))[0]; L=STAR|PATH
    assert verify(L,witness) and not verify(L,witness[:-1]) and not verify(L,witness+(witness[0],))
    assert not coverings(tuple(sorted(CYCLE)))
    count=0
    for d in range(7):
        for ps in combinations_with_replacement(range(4),d):
            if sum(ps)>11:continue
            assert all(i<=g for i,g in enumerate(sorted(8-p for p in ps),1)),(d,ps)
            count+=1
    print(f'controls: {count} Hall-size profiles; positive P7; C6 absent in target; missing or duplicate blocks rejected')

if __name__=='__main__':main()
