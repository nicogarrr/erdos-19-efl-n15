#!/usr/bin/env python3
from collections import defaultdict,Counter
from itertools import combinations,permutations
from math import comb
import sys
from verify_one_sided import literal_domain,bits,lines,print_orbit
from verify_three_repeat import left3
from verify_h9 import proper9

def support_graph(M):
    return {a:1<<i for i,a in enumerate((i,j) for i,j in combinations(range(10),2) if not M[i]&M[j])}

def mark_equalities(M,C):
    assert len(M)==10 and len(set(C[:10]))==8
    D=support_graph(M)
    return sum(b for (i,j),b in D.items() if C[i]==C[j])

def isolated(M):
    U=0
    for e in M:U|=e
    return bits(255^U)

def right(path,extra):
    E,T,OWN,levels=literal_domain(8,sorted,3); EI={e:i for i,e in enumerate(E)};TI={t:i for i,t in enumerate(T)};EE=list(map(bits,E))
    supplements={}
    for l in open(extra):
        q,p,m,F,k,C=l.split();q,p,m,F,k=map(int,(q,p,m,F,k));c=list(map(int,C));assert p.bit_count()==q and m.bit_count()==10 and 0<=k<10
        L=lines(p,m,T,E,OWN);M=L[:10];used=proper9(L,c);EQ=mark_equalities(M,c)
        assert not EQ&F and c[:10].count(c[k])==1 and all(not (used[v]>>c[k]&1) for v in isolated(M))
        key=q,p,m,F;assert key not in supplements;supplements[key]=True
    table=defaultdict(lambda:defaultdict(list)); witnesses=0;empty=0
    for l in open(path):
        q,h,p,m,n,C=l.split();q,h,p,m,n=map(int,(q,h,p,m,n));assert h==10 and p.bit_count()==q and m.bit_count()==10
        L=lines(p,m,T,E,OWN);M=L[:10]
        if C=='-':eq=None;empty+=1
        else:
            c=list(map(int,C));used=proper9(L,c);eq=mark_equalities(M,c)
            spec,=set(range(9))-set(c[:10]);assert all(not (used[v]>>spec&1) for v in isolated(M));witnesses+=1
        table[p][m].append((n,eq))
    pm=list(permutations(range(8))); P=Counter(); needed=0
    for p,sub in sorted(table.items()):
        q=p.bit_count(); o,auto=print_orbit(p,T,TI,pm);assert o<=levels[q];levels[q]-=o
        ea=[tuple(1<<EI[(1<<t[u])+(1<<t[v])] for u,v in EE) for t in auto];seen=set()
        for m,ls in sub.items():
            n=ls[0][0];assert all(nn==n for nn,eq in ls)
            eqs=[eq for nn,eq in ls]
            if eqs==[None]:eqs=[]
            else:assert None not in eqs and len(set(eqs))==len(eqs)
            idx=bits(m);D=support_graph([E[i] for i in idx]);P[q]+=1
            def need(F):
                nonlocal needed
                if not any(not F&e for e in eqs):assert supplements.pop((q,p,m,F));needed+=1
            for a in combinations(range(10),4):
                C=list(combinations(a,2))
                if all(x in D for x in C):need(sum(D[x] for x in C))
            for a in combinations(range(10),3):
                C=list(combinations(a,2));U=set(a)
                if all(x in D for x in C):
                    F=sum(D[x] for x in C)
                    for (i,j),d in D.items():
                        if i not in U and j not in U:need(F|d)
            e=[((1<<i)|(1<<j),d) for (i,j),d in D.items()]
            for ai,(I,a) in enumerate(e):
                for bi in range(ai+1,len(e)):
                    J,b=e[bi]
                    if I&J:continue
                    for ci in range(bi+1,len(e)):
                        K,c=e[ci]
                        if not ((I|J)&K):need(a|b|c)
            images={sum(a[i] for i in idx) for a in ea};assert len(images)==n and not images&seen;seen.update(images)
        assert len(seen)==comb(28-3*q,10)
    assert all(not l for l in levels) and not supplements
    print('W PASS',sum(P.values()),dict(sorted(P.items())),'orbits',witnesses,'base witnesses',empty,'no-base colouring records',needed,'repairs')

if __name__=='__main__':
    if not __debug__:raise SystemExit('run without -O')
    assert len(sys.argv)==4
    left3(sys.argv[1]);right(sys.argv[2],sys.argv[3])
