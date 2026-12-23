#!/usr/bin/env python3
from itertools import combinations,permutations
from collections import Counter,defaultdict
from pathlib import Path
from math import comb
import sys
from verify_one_sided import literal_domain,bits,print_orbit,lines,proper,wstar

ROOTS=((0,0),(2,2),(0,1),(0,2),(2,3))

def left2(path,R):
    E,T,own,levels=literal_domain(7,list,7); I={t:i for i,t in enumerate(T)}
    a,b=R; fixed=max(a,b,1)+1
    if a==b:
        for q in range(8): levels[q]={m for m in levels[q] if any(T[j]>>a&1 for j in bits(m))}
    pm=[tuple(range(fixed))+p for p in permutations(range(fixed,7))]; count=Counter()
    for rep,n,C in map(str.split,Path(path).read_text().splitlines()):
        rep,n=int(rep),int(n);q=rep.bit_count(); orbit,_=print_orbit(rep,T,I,pm)
        assert len(orbit)==n and orbit<=levels[q];levels[q]-=orbit
        used=proper(lines(rep,0,T,E,own),list(map(int,C)),7)
        assert all(not (s>>(0 if v==1 else v)&1) for v,s in enumerate(used))
        assert not (used[a]>>1&1) and not (used[b]>>7&1)
        count[q]+=1
    assert all(not l for l in levels)
    print('A',R,'PASS',sum(count.values()),'rooted orbits')

def verify_merge_families(M,eligible):
    assert len(eligible)==len(set(eligible))
    if len(eligible)>=4:return
    ok=set(eligible);ids=range(len(M))
    dd=[(i,j) for i,j in combinations(ids,2) if not (M[i]&M[j])]
    for i,j,k in combinations(ids,3):
        bad={(i,j),(i,k),(j,k)}
        if not (M[i]&M[j] or M[i]&M[k] or M[j]&M[k]): assert not (ok<=bad)
    for a,b in combinations(dd,2):
        if not (set(a)&set(b)): assert not (ok<={a,b})

def right2(path):
    E,T,own,levels=literal_domain(8,sorted,8); I={t:i for i,t in enumerate(T)}; IE={e:i for i,e in enumerate(E)}
    by=defaultdict(lambda:defaultdict(list))
    for line in open(path):
        q,h,pack,m,n,C=line.split();q,h,pack,m,n=map(int,(q,h,pack,m,n))
        assert pack.bit_count()==q and m.bit_count()==h and 6<=h<=8 and q+h<=13
        L=lines(pack,m,T,E,own)
        if C=='-': pair=None
        else:
            c=list(map(int,C)); u=proper(L,c,8); colors=c[:h]
            assert len(set(colors))==h-1
            pair=tuple(i for i,k in enumerate(colors) if colors.count(k)==2);assert len(pair)==2
            wstar(u,set(colors),h-1) # demands 8-(h-1)=9-h reserved positions
        by[pack][h].append((m,n,pair))
    pm=list(permutations(range(8))); EE=list(map(bits,E)); orbits=Counter(); witnesses=Counter(); impossible=Counter()
    for q in range(9):
        if all(h>28-3*q or q+h>13 for h in range(6,9)):levels[q].clear()
    for pack,sub in sorted(by.items()):
        q=pack.bit_count(); orb,autos=print_orbit(pack,T,I,pm)
        assert orb<=levels[q];levels[q]-=orb
        edge_aut=[tuple(1<<IE[(1<<p[u])+(1<<p[v])] for u,v in EE) for p in autos]
        for h in range(6,min(8,13-q)+1):
            marks=defaultdict(list)
            for m,n,pair in sub.get(h,[]):marks[m].append((n,pair))
            seen=set()
            for m,certs in marks.items():
                n=certs[0][0];assert all(j==n for j,c in certs)
                cert=[c for j,c in certs]
                if cert==[None]: cert=[];impossible[q,h]+=1
                else: assert None not in cert
                ii=bits(m);M=[E[i] for i in ii];verify_merge_families(M,cert)
                images={sum(a[i] for i in ii) for a in edge_aut};assert len(images)==n and not seen&images
                seen.update(images);orbits[q,h]+=1;witnesses[q,h]+=len(cert)
            assert len(seen)==comb(28-3*q,h)
    assert all(not a for a in levels)
    for h in range(6,9):print('W',h,'PASS',sum(v for (q,k),v in orbits.items() if k==h),'orbits',sum(v for (q,k),v in witnesses.items() if k==h),'witnesses',sum(v for (q,k),v in impossible.items() if k==h),'no-row-pattern')
    print('W totals',sum(orbits.values()),sum(witnesses.values()),sum(impossible.values()))

if __name__=='__main__':
    if not __debug__:raise SystemExit('run without -O')
    assert len(sys.argv)==7
    for p,R in zip(sys.argv[1:6],ROOTS):left2(p,R)
    right2(sys.argv[6])
