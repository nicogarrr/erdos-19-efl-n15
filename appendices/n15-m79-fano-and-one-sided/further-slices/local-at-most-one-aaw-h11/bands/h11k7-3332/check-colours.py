from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

def key(line):
    return tuple(map(int,line.split()))

def vs(m):
    while m:
        b=m&-m;m^=b;yield b.bit_length()-1

D={}
with open(sys.argv[1]) as f:
    for row in f:
        t=key(row);assert t not in D;D[t]=1
C=Counter();P=[(1<<i)|(1<<j) for i,j in combinations(range(15),2)]
for row in Path('W3332-exception.txt').open():
    *vals,s=row.split();T=tuple(map(int,vals));del D[T]
    assert T==tuple(sorted(T)) and len(T)==13 and all(t.bit_count()==3 for t in T)
    B={};shape=Counter()
    for t in T:
        for x,y in combinations(vs(t),2):
            e=(1<<x)|(1<<y);assert e not in B;B[e]=1
        shape[(t&127).bit_count()]+=1
    assert len(B)==39 and shape[1]==11 and shape[2]==1 and shape[0]+shape[3]==1
    L=list(T)+[e for e in P if e not in B]
    assert len(L)==len(s)==79
    used=[0]*15
    for z,c in zip(L,s):
        v=int(c,16);assert v<15
        for a in vs(z):assert not ((used[a]>>v)&1);used[a]|=1<<v
    C[shape[2],shape[3],shape[0]]+=1
assert not D
print('Independent literal coverage and colour incidence PASS (r,p,q)',sum(C.values()),dict(sorted(C.items())))
