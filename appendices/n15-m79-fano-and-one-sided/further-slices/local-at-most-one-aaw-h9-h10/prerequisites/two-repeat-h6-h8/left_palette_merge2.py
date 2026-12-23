#!/usr/bin/env python3
from itertools import combinations,permutations
from collections import Counter
import sys
T=[sum(1<<i for i in t) for t in combinations(range(7),3)]
E=[sum(1<<i for i in e) for e in combinations(range(7),2)]
idxT={t:i for i,t in enumerate(T)}
owned=[sum(1<<i for i,e in enumerate(E) if e&t==e) for t in T]

def domain():
    def gen(j,mask,used):
        yield mask
        for k in range(j,35):
            if not used&owned[k]:yield from gen(k+1,mask+(1<<k),used|owned[k])
    return set(gen(0,0,0))
def orbit(mask):
    sel=[tuple(i for i in range(7) if t>>i&1) for j,t in enumerate(T) if mask>>j&1]
    return {sum(1<<idxT[sum(1<<p[i] for i in t)] for t in sel) for tail in permutations(range(FIX,7)) for p in [tuple(range(FIX))+tail]}
def lines(mask):
    ss=[j for j in range(35) if mask>>j&1];used=sum(owned[j] for j in ss)
    return [T[j] for j in ss]+[e for j,e in enumerate(E) if not used>>j&1]
def find(mask):
    L=lines(mask);N=len(L);a=[1,1]+[1<<i for i in range(2,7)]; a[R1]|=2; a[R2]|=128; vals=[-1]*N
    vertices=[tuple(i for i in range(7) if q>>i&1) for q in L]
    weight=[sum(q&r!=0 for r in L) for q in L]
    def go(todo):
        if not todo:return True
        bi=-1;br=1000;bv=0
        for i in todo:
            b=0
            for v in vertices[i]: b|=a[v]
            r=(8-b.bit_count())*32-weight[i]
            if r<br:bi=i;br=r;bv=255^b
        rest=todo-{bi}
        while bv:
            b=bv&-bv;bv^=b;vals[bi]=b.bit_length()-1
            for v in vertices[bi]:a[v]^=b
            if go(rest):return True
            for v in vertices[bi]:a[v]^=b
        vals[bi]=-1
        return False
    if go(set(range(N))):return vals
    return None

def check(mask,c):
    L=lines(mask);assert len(c)==len(L)
    a=[1,1]+[1<<i for i in range(2,7)]; a[R1]|=2; a[R2]|=128
    for m, j in zip(L,c):
        assert 0<=j<=7
        for v in range(7):
            if m>>v&1:
                assert not (a[v]>>j&1);a[v]|=1<<j

R1,R2=map(int,sys.argv.pop(1).split(',')); FIX=max(R1,R2,1)+1
assert (R1,R2) in ((0,0),(2,2),(0,1),(0,2),(2,3))
def main():
    unseen=domain(); counts=Counter()
    if R1==R2: unseen={m for m in unseen if any((m>>j&1) and (T[j]>>R1&1) for j in range(35))}
    if len(sys.argv)>1:
        for line in open(sys.argv[1]):
            mask,n,c=line.split();mask,n=int(mask),int(n); o=orbit(mask)
            assert len(o)==n and o<=unseen
            unseen.difference_update(o);check(mask,list(map(int,c)));counts[mask.bit_count()]+=1
        assert not unseen
        print('PASS',dict(sorted(counts.items())),sum(counts.values()))
    else:
        while unseen:
            mask=min(unseen);o=orbit(mask);unseen.difference_update(o); c=find(mask)
            assert c is not None,(mask,lines(mask)); check(mask,c)
            print(mask,len(o),''.join(str(i) for i in c))
if __name__=='__main__':
    if not __debug__:raise SystemExit('run without -O')
    main()
