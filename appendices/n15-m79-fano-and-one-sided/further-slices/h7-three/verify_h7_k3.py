#!/usr/bin/env python3
from collections import defaultdict,Counter
from itertools import combinations,permutations
from math import comb
import sys
from verify_one_sided import literal_domain,bits,lines,proper,print_orbit,wstar
from verify_three_repeat import left3


def verify():
    E,T,own,levels=literal_domain(8,sorted,6);EI={e:i for i,e in enumerate(E)};EE=list(map(bits,E));TI={t:i for i,t in enumerate(T)}
    pm=list(permutations(range(8)))
    cures={}
    def typology(L):
        return [(i,j) for i,j in combinations(range(7),2) if not L[i]&L[j]]
    def info(q,s,m):
        assert s.bit_count()==q and m.bit_count()==7
        L=lines(s,m,T,E,own);return L,typology(L)
    for l in open('h7_repairs.tsv'):
        q,s,m,F,C,match=l.split();q,s,m,F=map(int,(q,s,m,F))
        L,P=info(q,s,m);c=list(map(int,C));assert len(set(c[:7]))==6
        u=proper(L,c,8);r={a for a in P if c[a[0]]==c[a[1]]};assert len(r)==1
        forb=frozenset(P[i] for i in bits(F));assert not r&forb
        a,b,d,e,f,g=map(int,match);cols=(a,d,f);vs=(b,e,g)
        assert len(set(cols))==len(set(vs))==3 and all(0<=i<8 for i in cols+vs)
        assert set(range(8))-set(c[:7])<=set(cols)
        for x,y in zip(cols,vs):assert not u[y]>>x&1
        assert (q,s,m,forb) not in cures;cures[q,s,m,forb]=True
    table=defaultdict(lambda:defaultdict(list));nr=Counter();np=Counter();no=Counter()
    for q in range(7):
     for l in open(f'h7-W{q}.tsv'):
        q0,h,s,m,n,C=l.split();q0,h,s,m,n=map(int,(q0,h,s,m,n));assert q0==q and h==7
        L,P=info(q,s,m);dep=None
        if C!='-':
            c=list(map(int,C));u=proper(L,c,8);assert len(set(c[:7]))==5
            dep=frozenset(a for a in P if c[a[0]]==c[a[1]])
            wstar(u,set(c[:7]),5);nr[q]+=1
        table[s][m].append((n,dep))
    for s,d in table.items():
        q=s.bit_count();os,aut=print_orbit(s,T,TI,pm);assert os<=levels[q];levels[q]-=os
        ea=[tuple(1<<EI[(1<<p[a])|(1<<p[b])] for a,b in EE) for p in aut]
        seen=set()
        for m,rec in d.items():
            n=rec[0][0];r=[x for nn,x in rec];assert all(nn==n for nn,x in rec)
            if r==[None]:r=[]
            else:assert None not in r and len(r)==len(set(r))
            L,allowed=info(q,s,m);D=set(allowed);R=set(range(7))
            def check(F):
                np[q]+=1
                if all(F&i for i in r):assert cures.pop((q,s,m,frozenset(F)))
            for g in combinations(range(7),4):
                f=set(combinations(g,2))
                if f<=D:check(f)
            for g in combinations(range(7),3):
                f=set(combinations(g,2))
                if not f<=D:continue
                for a in combinations(sorted(R-set(g)),2):
                    if a in D:check(f|{a})
            for a,b,c in combinations(allowed,3):
                if len(set(a+b+c))==6:check({a,b,c})
            idx=bits(m);oi={sum(e[i] for i in idx) for e in ea};assert len(oi)==n and not seen&oi;seen|=oi;no[q]+=1
        assert len(seen)==comb(28-3*q,7)
    assert not cures and all(not l for l in levels)
    print('W PASS',sum(no.values()),dict(sorted(no.items())),'orbits',sum(nr.values()),'base witnesses',sum(np.values()),'row patterns',87,'repairs',flush=True)

if __name__=='__main__':
    if not __debug__:raise SystemExit('run without -O')
    if sys.argv[1] in ('A','all'):left3('left_k3_cert.tsv')
    if sys.argv[1] in ('W','all'):verify()
