#!/usr/bin/env python3
"""P12, s(0)=1, q=0 and two points s=1: full labeled leave orbit census and local controls."""
from collections import Counter
from itertools import combinations, permutations, combinations_with_replacement

V=set(range(9)); E=frozenset(combinations(sorted(V),2))
FIX=(0,7,8); STAR=frozenset((0,i) for i in range(1,7))
N=frozenset(range(1,7)); C=tuple(sorted(E-STAR-frozenset(combinations(FIX,2))))
B={k:[(T,frozenset(combinations(T,2))) for T in combinations(range(1,9),k)] for k in (3,4)}
PATH=frozenset(tuple(sorted(e)) for e in ((5,3),(3,7),(7,4),(4,8),(8,6),(6,2)))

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
            if sum(sum(w in b for b in blocks)==1 for w in V)==2:out.append(blocks)
            return
        for b,F in min(([(b,F) for b,F in by[e] if F<=R] for e in sorted(R)),key=len):
            visit(R-F,T+(b,))
    visit(left,())
    return out

def relabel(X):
    for a in permutations(range(1,7)):
        for b in ((7,8),(8,7)):
            mp=(0,)+a+b
            yield frozenset(tuple(sorted((mp[u],mp[v]))) for u,v in X)

def checks(X,ts):
    L=STAR|X
    for blocks in ts:
        s={w:sum(w in b for b in blocks) for w in V}
        lows={w for w in V if s[w]==1}
        assert len(lows)==2 and 0 in lows and sorted(s[w] for w in V-lows)==[3]*6+[4]
        adjacent=tuple(sorted(lows)) in L
        outside=[e for e in L if not set(e)&lows]
        assert len(outside)==int(adjacent)
        assert all(len(set().union(*map(set,es)))<8 for es in combinations(sorted(L),4))
        yield 'adjacent' if adjacent else 'nonadjacent'

def local_controls():
    from itertools import product
    cnt=0
    U=set(range(6))
    # Row-role names are interchangeable. Check all combinations of sets
    # precolored in x and remaining in y up to their intersection size.
    for dx in range(7):
      X=set(range(dx))
      for dy in range(7):
       for common in range(max(0,dx+dy-6),min(dx,dy)+1):
        Y=set(range(common))|set(range(dx,dx+dy-common))
        for p in product(range(4),repeat=6):
         if any(p[a]>=3 for a in X&Y) or sum(p[a] for a in X&Y)>7:continue
         if dx==6 and sum(p)>13 or dy==6 and sum(p)>13:continue
         a=int(dx>=5); b=int(dy>=5)
         assert all(i<=g for i,g in enumerate(sorted(7+a-p[j] for j in X),1))
         assert all(i<=g for i,g in enumerate(sorted(7+b-p[j]-int(j in X) for j in Y),1))
         cnt+=1
    return cnt

def main():
    group=[]
    for a in permutations(range(1,7)):
        for b in ((7,8),(8,7)):
            mp=(0,)+a+b
            group.append({e:tuple(sorted((mp[e[0]],mp[e[1]]))) for e in C})
    remaining=set(combinations(C,6)); seen=orbits=0; totals=Counter()
    absent=tuple(sorted(PATH)); witnesses={}
    while remaining:
        X=remaining.pop(); remaining.add(X)
        orbit={tuple(sorted(mp[e] for e in X)) for mp in group}
        assert orbit<=remaining
        remaining-=orbit; seen+=len(orbit); orbits+=1
        ts=coverings(X)
        if not ts:continue
        cnt=Counter(checks(frozenset(X),ts))
        for typ,k in cnt.items():
            totals[typ]+=len(orbit)*k
            witnesses[typ]=(STAR|frozenset(X),next(iter(ts)))
        print(f'{sorted(cnt.items())}: {len(orbit)} leaves')
    assert (seen,orbits,sum(totals.values()))==(296010,485,420)
    assert set(totals)=={'adjacent','nonadjacent'}
    print(f'TOTAL leaves={seen} orbits={orbits} decompositions={sorted(totals.items())}')
    for L,W in witnesses.values():
        assert verify(L,W) and not verify(L,W[:-1]) and not verify(L,W+(W[0],))
    assert not coverings(absent)
    print(f'controls: {local_controls()} two-column Hall profiles; two positive shapes; absent P7; missing or duplicate blocks rejected')

if __name__=='__main__':main()
