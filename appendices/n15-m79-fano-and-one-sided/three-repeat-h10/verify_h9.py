#!/usr/bin/env python3
from collections import Counter,defaultdict
from itertools import combinations,permutations
from math import comb
import sys
from verify_one_sided import literal_domain,bits,print_orbit,lines,left
from verify_two_repeat import left2,ROOTS

def proper9(L,C):
    use=[0]*8
    assert len(C)==len(L)
    for sl,c in zip(L,C):
        assert 0<=c<=8
        for v in bits(sl):
            assert not use[v]>>c&1
            use[v]|=1<<c
    return use

def merged(C):
    m=C[:9]; assert len(set(m))==8
    r=tuple(i for i,c in enumerate(m) if m.count(c)==2)
    assert len(r)==2
    return r

def wverify(base,repair):
    E,T,OWN,levels=literal_domain(8,sorted,4)
    EI={e:i for i,e in enumerate(E)};TI={t:i for i,t in enumerate(T)};EE=list(map(bits,E))
    supplemental={}
    for l in open(repair):
        q,p,m,i,j,k,t,s,C=l.split();q,p,m,i,j,k,t,s=map(int,(q,p,m,i,j,k,t,s));mark=bits(m)
        assert 0<=q<=4 and p.bit_count()==q and len(mark)==9 and len({i,j,k,t})==4 and set((i,j,k,t))<=set(range(9))
        L=lines(p,m,T,E,OWN);c=list(map(int,C));u=proper9(L,c);pair=merged(c)
        assert not L[i]&L[j] and not L[k]&L[t]
        assert pair not in ((i,j),(k,t)) and s in {i,j,k,t} and s not in pair
        covered=0
        for e in L[:9]:covered|=e
        assert all(not (u[v]>>c[s]&1) for v in bits(255^covered))
        key=q,p,m,(i,j),(k,t);assert key not in supplemental;supplemental[key]=True
    packs=defaultdict(lambda:defaultdict(list)); total=0
    for l in open(base):
        q,h,p,m,n,C=l.split();q,h,p,m,n=map(int,(q,h,p,m,n))
        assert h==9 and p.bit_count()==q and m.bit_count()==9
        L=lines(p,m,T,E,OWN)
        if C=='-': pair=None
        else:
            c=list(map(int,C));u=proper9(L,c);pair=merged(c)
            c9,=set(range(9))-set(c[:9]);covered=0
            for e in L[:9]:covered|=e
            assert all(not (u[v]>>c9&1) for v in bits(255^covered)); total+=1
        packs[p][m].append((n,pair))
    pm=list(permutations(range(8)));P=Counter();M=Counter();special=0; empty=0
    for p,mm in sorted(packs.items()):
        q=p.bit_count();orb,auto=print_orbit(p,T,TI,pm);assert orb<=levels[q];levels[q]-=orb;P[q]+=1
        edge_auto=[tuple(1<<EI[(1<<t[u])+(1<<t[v])] for u,v in EE) for t in auto];seen=set()
        for m,items in mm.items():
            n=items[0][0];assert all(nn==n for nn,pp in items)
            cc=[pp for nn,pp in items]
            if cc==[None]:cc=[];empty+=1
            else:assert None not in cc and len(cc)==len(set(cc))
            idx=bits(m); es=[E[i] for i in idx];setc=set(cc)
            if len(setc)<4:
                dd=set((i,j) for i,j in combinations(range(9),2) if not es[i]&es[j])
                for i,j,k in combinations(range(9),3):
                    F={(i,j),(i,k),(j,k)}
                    if F<=dd:assert not setc<=F
                for a,b in combinations(sorted(dd),2):
                    if not set(a)&set(b) and setc<={a,b}:
                        assert supplemental.pop((q,p,m,a,b));special+=1
            image={sum(a[i] for i in idx) for a in edge_auto};assert len(image)==n and not image&seen;seen.update(image);M[q]+=1
        assert len(seen)==comb(28-3*q,9)
    assert all(not l for l in levels) and not supplemental
    print('W PASS',sum(M.values()),dict(sorted(M.items())),'orbits',total,'base colourings',empty,'without a base colouring',special,'repaired row patterns')

if __name__=='__main__':
    if not __debug__:raise SystemExit('run without -O')
    assert len(sys.argv)==10
    for p,R in zip(sys.argv[1:6],ROOTS):left2(p,R)
    print('A extra-ninth (inside) PASS',left(sys.argv[6],0))
    print('A extra-ninth (outside) PASS',left(sys.argv[7],2))
    wverify(sys.argv[8],sys.argv[9])
