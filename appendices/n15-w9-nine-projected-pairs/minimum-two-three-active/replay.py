#!/usr/bin/env python3
"""P=9, three active low vertices: torso orbit and purity mask replay."""
from collections import Counter
from itertools import combinations, permutations
from compat_table import table

V=set(range(9))
E=frozenset(combinations(sorted(V),2))
FIX=((0,5,6),(0,7,8))
STAR=frozenset((0,i) for i in range(1,5))

def pairs(b):
    return frozenset(combinations(b,2))

CAND={k:[(B,pairs(B)) for B in combinations(range(1,9),k)] for k in (3,4)}
FIX_USED=frozenset().union(*(pairs(b) for b in FIX))

def verify(blocks):
    seen=set()
    for b in blocks:
        if tuple(sorted(set(b)))!=b or not set(b)<=V or len(b) not in (2,3,4):
            return False
        F=pairs(b)
        if F&seen:return False
        seen.update(F)
    return seen==E

def torsos(extra):
    L=STAR|frozenset(extra); left=E-L-FIX_USED
    cand={k:[(B,F) for B,F in CAND[k] if F<=left] for k in (3,4)}
    by={e:[(B,F) for B,F in cand[3] if e in F] for e in left}
    results=[]
    def tri(R,T,Q):
        if not R:
            blocks=T+Q+FIX+tuple(sorted(L)); assert verify(blocks)
            s={v:sum(len(B)-2 for B in T+Q+FIX if v in B) for v in V}
            low=frozenset(v for v in V if s[v]==2)
            if min(s.values())==2 and len(low)==3:
                assert len(Q)<=1 and all(set(B)&low for B in L)
                results.append((blocks,low,len(Q),L))
            return
        opts=min(([(B,F) for B,F in by[e] if F<=R] for e in sorted(R)),key=len)
        for B,F in opts:tri(R-F,T+(B,),Q)
    def quad(R,Q,i):
        tri(R,(),Q)
        for j in range(i,len(cand[4])):
            B,F=cand[4][j]
            if F<=R:quad(R-F,Q+(B,),j+1)
    quad(left,(),0)
    return results

def scan(data):
    blocks,low,q,L=data
    A=[B for B in blocks if set(B)&low]; N=len(A)
    assert N==15 and sum(len(B)==2 for B in A)==9
    guar,roots=table(L)
    bis={w:sum(1<<i for i,B in enumerate(A) if w in B) for w in low}
    assert all(m.bit_count()==6 for m in bis.values())
    cover=[]
    for k in (1,2,3):
        for ids in combinations(range(N),k):
            S=set().union(*(set(A[i]) for i in ids))
            if len(S)==sum(len(A[i]) for i in ids):
                T=tuple(A[i] for i in ids)
                if guar(T,4-q-k):cover.append((sum(1<<i for i in ids), S&low, k, T))
    counts=Counter()
    for e in range(1,6):
        for pure in range(1<<N):
            b={w:6-(pure&mask).bit_count() for w,mask in bis.items()}
            if any(v>=6-e for v in b.values()):continue
            ok=[(S,k,T) for p,S,k,T in cover if pure&p==p]
            full=[k for S,k,T in ok if S==low]
            if full:
                counts[e,'full',min(full)]+=1
                continue
            assert e==1,(e,pure)
            lifted=[B for i,B in enumerate(A) if len(B)==2 and not pure&(1<<i)]
            targeted=[k for S,k,T in ok if k<=2 and len(S)==2
                      for w in low-S if b[w]==4
                      and all(guar(T+(B,),4-q-k) for B in lifted if w not in B)]
            assert targeted,(q,e,pure,b)
            counts[e,'target',min(targeted)]+=1
    assert sum(counts.values())==36785
    assert sum(n for (e,kind,k),n in counts.items() if kind=='target')==({0:31,1:13}[q])
    assert counts[1,'full',3]>0
    return counts,roots

def main():
    group=[]
    for x in permutations(range(1,5)):
        for y in permutations(range(5,9)):
            mp=(0,)+x+y
            mapped={tuple(sorted(mp[v] for v in T)) for T in FIX}
            if mapped==set(FIX):group.append(mp)
    assert len(group)==192
    raw=set(combinations(sorted(E-STAR-FIX_USED),5))
    seen=types=realized=masks=targeted=0
    for S in sorted(raw):
        if S not in raw:continue
        orb={tuple(sorted(tuple(sorted((mp[u],mp[v]))) for u,v in S)) for mp in group}
        assert orb<=raw
        raw-=orb; seen+=len(orb); types+=1
        for data in torsos(S):
            realized+=1
            counts,roots=scan(data)
            masks+=sum(counts.values())
            targeted+=sum(n for (e,kind,k),n in counts.items() if kind=='target')
            print(f'leave extra={S} labels={len(orb)} q={data[2]} root partitions={roots} counts (e,mode,alpha_size)={sorted(counts.items())}')
    assert not raw and (seen,types,realized,masks,targeted)==(65780,625,3,110355,75)
    print(f'TOTAL leaves={seen} orbits={types} normalized torsos={realized} masks-with-empty-count={masks} directed={targeted}')
    # Negative arithmetic control: without overlap a y-list of a row p=Q=1
    # loses the last unit required by its degree.
    assert 8-1-1 < 9-1-1
    # Geometric controls: a true fixed witness class, and an absent class.
    true=torsos(((1,2),(1,3),(1,5),(2,3),(2,7)))
    assert len(true)==1
    assert not torsos(((1,2),(1,3),(1,4),(1,5),(1,6)))
    assert not verify(true[0][0][:-1])
    assert not verify(true[0][0]+(true[0][0][0],))
    print('controls: positive and absent leaves; missing/duplicated blocks rejected; need for alpha size 3 and for directed beta independently detected')

if __name__=='__main__':
    main()
