from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
import csv, json, sys

def need(v,why):
    if not v: raise ValueError(why)

def bits(b):
    while b:
        j=(b&-b).bit_length()-1
        yield j
        b^=1<<j

def masks(n,k,sort=False):
    vals=[sum(1<<v for v in s) for s in combinations(range(n),k)]
    return sorted(vals) if sort else vals

def line_data(n,sort,avoid=0):
    E=masks(n,2,sort)
    T=[t for t in masks(n,3,sort) if not avoid or t&avoid!=avoid]
    ow={t:sum(1<<i for i,e in enumerate(E) if e&t==e) for t in T}
    return E,T,ow

def literal_packs(T,ow,length):
    out=set()
    def dfs(start,c,owned,p):
        if not c:
            out.add(p);return
        for j in range(start,len(T)-c+1):
            o=ow[T[j]]
            if not o&owned:dfs(j+1,c-1,owned|o,p|(1<<j))
    dfs(0,length,0,0)
    return out

def lines(P,M,E,T,ow):
    pure=[T[j] for j in bits(P)]; marks=[E[j] for j in bits(M)]; used=0
    for t in pure:
        need(not used&ow[t],'pure pair collision'); used|=ow[t]
    need(not used&M,'marked pair collision')
    return marks+pure+[e for j,e in enumerate(E) if not ((M|used)>>j&1)],len(marks)

def proper(L,code,n):
    need(len(L)==len(code) and all(x in '01234567' for x in code),'colour encoding')
    colors=list(map(int,code)); seen=[0]*n
    for l,c in zip(L,colors,strict=True):
        for v in bits(l):
            need(not seen[v]>>c&1,'improper literal colouring')
            seen[v]|=1<<c
    return colors,seen

