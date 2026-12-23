#!/usr/bin/env python3
from collections import defaultdict,Counter
from itertools import combinations,combinations_with_replacement,permutations
from math import comb
import sys
from verify_one_sided import literal_domain,bits,lines,proper,print_orbit

KIND=((2,2,2,2,1,1,1),(3,2,2,1,1,1,1))

def left():
    E,T,own,levels=literal_domain(7,list,2);I={t:i for i,t in enumerate(T)}
    V=tuple(range(7))
    def move(G,p):return tuple(sorted(tuple(sorted(p[v] for v in g)) for g in G))
    table=defaultdict(list)
    for l in open('h11k4_A.tsv'):
        k,G,s,n,C=l.split();G=tuple(tuple(map(int,a)) for a in G.split('.'));s,n=int(s),int(n)
        K=tuple(map(int,k));assert K in KIND
        table[K,G].append((s,n,list(map(int,C))))
    total=0
    for K in KIND:
        allowed=set()
        for G in combinations_with_replacement(combinations(V,2),3):
            c=Counter(v for a in G for v in a)
            if all(c[v]<=K[v] for v in V):allowed.add(G)
        perms=[p for p in permutations(V) if tuple(K[i] for i in p)==K]
        canon={min(move(G,p) for p in perms) for G in allowed}
        for G in canon:
            legal={s for lv in levels for s in lv if K==KIND[0] or any(T[i]&1 for i in bits(s))}
            if K==KIND[0] and {4,5,6}<={i for g in G for i in g}:legal-=levels[1]
            auto=[p for p in perms if move(G,p)==G];must=[0]*7
            for c,g in enumerate(G):
                for v in g:must[v]|=1<<c
            c=len(G)
            for v in V:
                for _ in range(K[v]-must[v].bit_count()):must[v]|=1<<c;c+=1
            assert c==8
            for s,n,C in table.pop((K,G)):
                o,_=print_orbit(s,T,I,auto);assert len(o)==n and o<=legal;legal-=o
                for u,v in zip(proper(lines(s,0,T,E,own),C,7),must):assert not u&v
                total+=1
            assert not legal
        print('A PASS',K,len(canon),'templates',flush=True)
    assert not table
    print('A totals',total,flush=True)

def right(q):
    E,T,own,levels=literal_domain(8,sorted,2);EI={e:i for i,e in enumerate(E)};EE=list(map(bits,E));TI={t:i for i,t in enumerate(T)}
    pm=list(permutations(range(8))); table=defaultdict(lambda:defaultdict(list));nw=np=no=0
    for l in open(f'h11k4_W{q}.tsv'):
        q0,h,s,m,n,C=l.split();q0,h,s,m,n=map(int,(q0,h,s,m,n));assert (q0,h,s.bit_count(),m.bit_count())==(q,11,q,11)
        L=lines(s,m,T,E,own);dep=None
        if C!='-':
            c=list(map(int,C));assert len(c)==len(L)
            U=[0]*8
            for l0,i in zip(L,c):
                assert 0<=i<=8
                for v in bits(l0):assert not U[v]>>i&1;U[v]|=1<<i
            assert sorted(Counter(c[:11]).values())==[1]*5+[2]*3
            x,=set(range(9))-set(c[:11]);M=0
            for e in L[:11]:M|=e
            assert all(not U[v]>>x&1 for v in bits(M^255))
            F=J=0
            for i,j in combinations(range(11),2):
                if c[i]==c[j]:F|=1<<(i*11+j);J|=(1<<i)|(1<<j)
            dep=F,J;nw+=1
        table[s][m].append((n,dep))
    for s,d in table.items():
        os,aut=print_orbit(s,T,TI,pm);assert os<=levels[q];levels[q]-=os
        ea=[tuple(1<<EI[(1<<p[a])|(1<<p[b])] for a,b in EE) for p in aut]
        seen=bytearray(1<<25);ns=0
        for m,rec in d.items():
            n=rec[0][0];r=[x for nn,x in rec];assert all(nn==n for nn,x in rec)
            if r==[None]:r=[]
            else:assert None not in r and len(r)==len(set(r))
            idx=bits(m);L=[E[i] for i in idx];D={(i,j):1<<(i*11+j) for i,j in combinations(range(11),2) if not L[i]&L[j]}
            es=[((1<<i)|(1<<j),f) for (i,j),f in D.items()]
            for ai,(U,a) in enumerate(es):
                for bi in range(ai+1,len(es)):
                    V,b=es[bi]
                    if U&V:continue
                    J=U|V
                    for ci in range(bi+1,len(es)):
                        W,c=es[ci]
                        if J&W:continue
                        H=J|W
                        for di in range(ci+1,len(es)):
                            X,d0=es[di]
                            if H&X:continue
                            np+=1;F=a|b|c|d0
                            if q==1:
                                H0=H|X;assert any(not e0&F and (J0&~H0).bit_count()<=2 for e0,J0 in r)
                            else:assert any(not e0&F for e0,_ in r)
            for i,j,k in combinations(range(11),3):
                a=D.get((i,j),0);b=D.get((i,k),0);c=D.get((j,k),0)
                if not a or not b or not c:continue
                K=(1<<i)|(1<<j)|(1<<k);L0=a|b|c
                for ai,(U,d0) in enumerate(es):
                    if K&U:continue
                    H=K|U
                    for bi in range(ai+1,len(es)):
                        V,e=es[bi]
                        if H&V:continue
                        np+=1;F=L0|d0|e;assert any(not e0&F for e0,_ in r)
            oi={sum(a[i] for i in idx) for a in ea};assert len(oi)==n
            for x in oi:
                j=x>>3;b=1<<(x&7);assert not seen[j]&b;seen[j]|=b
            ns+=n;no+=1
        assert ns==comb(28-3*q,11)
    assert not levels[q]
    print('W PASS',q,no,'orbits',nw,'witnesses',np,'row patterns',flush=True)

if __name__=='__main__':
    if not __debug__:raise SystemExit('run without -O')
    if sys.argv[1]=='A':left()
    else:right(int(sys.argv[1]))
