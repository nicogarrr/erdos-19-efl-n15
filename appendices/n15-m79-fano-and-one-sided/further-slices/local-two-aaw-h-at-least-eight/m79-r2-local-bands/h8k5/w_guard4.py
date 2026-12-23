#!/usr/bin/env python3
"""Check cyclic eligible factorizations for one triple row plus one double."""
from itertools import combinations, permutations
from collections import Counter
from w_palette import rr

def check():
    tri=((0,1,2),(0,3,4));used={e for t in tri for e in combinations(t,2)}
    E=[e for e in combinations(range(8),2) if e not in used]
    two=[(i,j) for i,j in combinations(range(len(E)),2) if len(set(E[i]+E[j]))==4]
    good={g:0 for g in two};n=0
    for L in permutations(range(8)):
        if rr(L[3],L[4]) not in (rr(L[0],L[1]),rr(L[0],L[2])):continue
        b=1<<n;n+=1;C=[rr(L[a],L[b]) for a,b in E]
        for e,f in two:
            if C[e]!=C[f]:good[e,f]|=b
    N=[]
    for K in combinations(range(len(E)),3):
        if len(set().union(*(set(E[i]) for i in K)))!=6:continue
        a,b,c=[good[t] for t in combinations(K,2)]
        for g in two:
            if not set(K)&set(g):N.append((a&b&c&good[g]).bit_count())
    if (n,len(N),min(N),max(N))!=(16128,16716,4704,8400):raise ValueError('unexpected coverage result')
    print(f'PASS labels={n} guards={len(N)} min={min(N)} max={max(N)} failures={N.count(0)}')
if __name__=='__main__':check()
