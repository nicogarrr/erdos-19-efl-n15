#!/usr/bin/env python3
"""W9 P=9 minimum s=1: raw 2925 labeled leave replay (no quotient)."""
from collections import Counter
from itertools import combinations

V = tuple(range(9))
E = frozenset(combinations(V,2))
XTRI = (0,7,8)
FIXED_LEAVE = frozenset((0,i) for i in range(1,7))
NEIGHBORS = set(range(1,7))

def pairs(B):
    return frozenset(combinations(B,2))

FIXED_USED = pairs(XTRI)
BLOCKS = {k:[(B,pairs(B)) for B in combinations(V[1:],k)] for k in (3,4)}

def solve(extra):
    leave=FIXED_LEAVE|frozenset(extra)
    allowed=E-leave-FIXED_USED
    candidates={k:[(B,F) for B,F in blocks if F<=allowed] for k,blocks in BLOCKS.items()}
    by_pair={e:[(B,F) for B,F in candidates[3] if e in F] for e in allowed}
    counts=Counter()
    def tris(rem,T,Q):
        if not rem:
            all_blocks=T+Q
            assert verify(leave,all_blocks)
            s=Counter()
            for b in all_blocks:
                for v in b:
                    s[v]+=len(b)-2
            assert s[0]==1 and all(s[v]>=3 for v in V[1:])
            assert len(Q)<=1
            assert not any(len(set().union(*map(set,es)))==8 for es in combinations(sorted(leave),4))
            if not Q:
                assert set().union(*map(set,extra))==NEIGHBORS and len(extra)==3
            else:
                assert len(set().union(*map(set,extra)))<6
            counts[len(Q)]+=1
            return
        opts=min(([(B,F) for B,F in by_pair[e] if F<=rem] for e in sorted(rem)),key=len)
        for B,F in opts:
            tris(rem-F,T+(B,),Q)
    def quads(rem,Q,start):
        tris(rem,(XTRI,),Q)
        for i in range(start,len(candidates[4])):
            B,F=candidates[4][i]
            if F<=rem:
                quads(rem-F,Q+(B,),i+1)
    quads(allowed,(),0)
    return counts

def verify(leave,blocks):
    consumed=set()
    for b in blocks:
        if len(b) not in (3,4) or tuple(sorted(set(b)))!=b or not set(b)<=set(V):
            return False
        F=pairs(b)
        if F&leave or F&consumed:
            return False
        consumed.update(F)
    return consumed==E-leave

def main():
    fibers=Counter(); total=Counter(); n=0; realized=0
    for extra in combinations(sorted(E-FIXED_LEAVE-FIXED_USED),3):
        n+=1
        c=solve(extra)
        if sum(c.values()):
            realized+=1
            fibers[tuple(sorted(c.items()))]+=1
            total.update(c)
    assert n==2925 and realized==415
    assert total=={0:120,1:960}
    assert fibers=={((0,8),):15,((1,2),):360,((1,6),):40}
    print(f'labeled leaves: {n}; realized: {realized}; unrealized: {n-realized}')
    for result,nleaves in sorted(fibers.items()):
        print(f'fiber (q, decompositions)={result}: {nleaves} leaves')
    print(f'decompositions by q: {sorted(total.items())}')
    print('checked: s(0)=1; every other s>=3; q<=1; no matching of four projected pairs')
    print('checked: q=0 implies nonstar pairs match all six neighbors; q=1 implies nonstar pairs are not a matching')
    assert solve(((1,2),(3,4),(5,6)))=={0:8}
    assert solve(((1,2),(1,3),(4,7)))=={1:2}
    assert solve(((1,7),(2,7),(3,7)))=={1:6}
    assert not solve(((1,2),(1,3),(1,4)))
    # An explicit positive q=0 witness, found by relabeling affine F3^2;
    # verify rejects both a deleted block and a duplicate block.
    affine={tuple(sorted({3*((r+k*dr)%3)+(c+k*dc)%3 for k in range(3)}))
            for r in range(3) for c in range(3) for dr,dc in ((0,1),(1,0),(1,1),(1,2))}
    rename={5:8,8:5}
    affine={tuple(sorted(rename.get(v,v) for v in b)) for b in affine}
    removed=tuple(sorted(b for b in affine if (0 in b and b!=XTRI)))
    assert XTRI in affine and len(removed)==3
    leave=frozenset().union(*(pairs(b) for b in removed))
    witness=sorted(affine-set(removed))
    assert verify(leave,witness)
    assert not verify(leave,witness[:-1])
    assert not verify(leave,witness+[witness[0]])
    print('controls: three positive leaves; one absent leaf; deleted/duplicated blocks rejected')

if __name__=='__main__':
    main()
