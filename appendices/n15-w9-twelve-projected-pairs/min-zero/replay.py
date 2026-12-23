#!/usr/bin/env python3
"""P=12 with s(0)=0: independent torso exact-cover and Hall-size controls."""
from itertools import combinations, combinations_with_replacement, permutations
from collections import Counter

V=set(range(9)); E=frozenset(combinations(range(9),2))
STAR=frozenset((0,i) for i in range(1,9))
C=tuple(combinations(range(1,9),2)); PERMS=tuple(permutations(range(1,9)))
B={k:[(T,frozenset(combinations(T,2))) for T in combinations(range(1,9),k)] for k in (3,4)}
CANON={
    ((1,2),(1,3),(1,4),(1,5)):(1,(2,3,3,3,3,4,4,4),False,6),
    ((1,2),(1,3),(4,5),(4,6)):(1,(3,3,3,3,3,3,4,4),False,2),
    ((1,2),(3,4),(5,6),(7,8)):(0,(3,3,3,3,3,3,3,3),True,8),
}

def verify(L,blocks):
    used=set(L)
    for b in blocks:
        F=set(combinations(b,2))
        if tuple(sorted(set(b)))!=b or len(b) not in (3,4) or F&used:return False
        used.update(F)
    return used==E

def search(S):
    L=STAR|frozenset(S); left=E-L
    by={e:[(T,F) for T,F in B[3] if F<=left and e in F] for e in left}
    Qs=[(T,F) for T,F in B[4] if F<=left]
    total=Counter()
    def tri(R,T,Q):
        if not R:
            assert verify(L,T+Q)
            s=tuple(sorted(sum(len(b)-2 for b in T+Q if v in b) for v in range(1,9)))
            mat4=any(len(set().union(*map(set,es)))==8 for es in combinations(sorted(L),4))
            total[len(Q),s,mat4]+=1
            if S==((1,2),(1,3),(1,4),(1,5)):
                assert sum(len(b)-2 for b in T+Q if 1 in b)==2
            return
        for b,F in min(([(b,F) for b,F in by[e] if F<=R] for e in sorted(R)),key=len):
            tri(R-F,T+(b,),Q)
    def qua(R,Q,i):
        tri(R,(),Q)
        for j in range(i,len(Qs)):
            b,F=Qs[j]
            if F<=R:qua(R-F,Q+(b,),j+1)
    qua(left,(),0)
    return total

def local_hall():
    cases=overlap=0
    for q in (0,1):
        for b in range(7):
            d=6-b
            for p in combinations_with_replacement(range(5-q),d):
                if p.count(4)>1 or sum(p)>12-2*q:continue
                eps=int(q==0 or b<=2)
                options=[6+eps-v for v in p]
                if b==0 and p==(2,)*6:
                    assert q==0
                    assert sorted(options)[-1]==5
                    options[-1]+=1
                    overlap+=1
                assert all(k<=g for k,g in enumerate(sorted(options),1)),(q,b,p,options)
                cases+=1
    print(f'local Hall: {cases} size profiles; {overlap} needs forced alpha-independent overlap')

def main():
    raw=set(combinations(C,4)); n=t=real=0; seen={}
    for S in sorted(raw):
        if S not in raw:continue
        orb={tuple(sorted(tuple(sorted((f[a-1],f[b-1]))) for a,b in S)) for f in PERMS}
        assert orb<=raw
        raw-=orb;n+=len(orb);t+=1
        ans=search(S)
        if ans:
            assert len(ans)==1
            k, cnt=next(iter(ans.items())); seen[S]=(*k,cnt)
            print(f'extra={S} labeled_leaves={len(orb)} result={seen[S]}')
            real+=1
    assert not raw and (n,t,real)==(20475,11,3) and seen==CANON
    print(f'TOTAL leaves={n}, orbits={t}, realized_orbits={real}')
    local_hall()
    affine={tuple(sorted({3*((r+k*dr)%3)+(c+k*dc)%3 for k in range(3)}))
            for r in range(3) for c in range(3) for dr,dc in ((0,1),(1,0),(1,1),(1,2))}
    remain=tuple(sorted(b for b in affine if 0 not in b)); L=frozenset().union(*(frozenset(combinations(b,2)) for b in affine if 0 in b))
    assert len(L)==12 and verify(L,remain)
    assert not verify(L,remain[:-1]) and not verify(L,remain+(remain[0],))
    assert not search(((1,2),(1,4),(2,3),(3,4)))
    print('controls: affine raised leave accepted; C4 extras absent; missing/duplicate blocks rejected; unboosted all-five Hall profile fails')

if __name__=='__main__':
    main()
