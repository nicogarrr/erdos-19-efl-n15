#!/usr/bin/env python3
from collections import defaultdict,Counter
from itertools import combinations,combinations_with_replacement,permutations
from math import comb
import sys
from verify_one_sided import literal_domain,bits,lines,proper,print_orbit


def left():
    E,T,own,levels=literal_domain(7,list,5);I={t:i for i,t in enumerate(T)}
    V=tuple(range(7));K=(3,2,2,1,1,1,1)
    def move(G,p):return tuple(sorted(tuple(sorted(p[v] for v in g)) for g in G))
    allT=set()
    for G in [tuple(sorted((a,b))) for a in combinations(V,3) for b in combinations(V,2)]+list(combinations_with_replacement(combinations(V,2),3)):
        c=Counter(v for a in G for v in a)
        if all(c[v]<=K[v] for v in V):allT.add(G)
    perms=[p for p in permutations(V) if tuple(K[i] for i in p)==K]
    canon={min(move(G,p) for p in perms) for G in allT}
    legal={s for lv in levels for s in lv if any(T[i]&1 for i in bits(s))}
    table=defaultdict(list)
    for l in open('h8k4_A.tsv'):
        k,G,s,n,C=l.split();G=tuple(tuple(map(int,a)) for a in G.split('.'));s,n=int(s),int(n)
        assert tuple(map(int,k))==K and G in canon
        table[G].append((s,n,list(map(int,C))))
    for G in canon:
        rem=legal.copy(); auto=[p for p in perms if move(G,p)==G]
        must=[0]*7
        for c,g in enumerate(G):
            for v in g:must[v]|=1<<c
        c=len(G)
        for v in V:
            for _ in range(K[v]-must[v].bit_count()):must[v]|=1<<c;c+=1
        assert c==8
        for s,n,C in table[G]:
            o,_=print_orbit(s,T,I,auto);assert len(o)==n and o<=rem;rem-=o
            for u,v in zip(proper(lines(s,0,T,E,own),C,7),must):assert not u&v
        assert not rem
    assert table.keys()==canon
    print('A PASS',len(canon),'templates',sum(map(len,table.values())),'rooted witness records',flush=True)


def right():
    E,T,own,levels=literal_domain(8,sorted,5);EI={e:i for i,e in enumerate(E)};EE=list(map(bits,E));TI={t:i for i,t in enumerate(T)}
    pm=list(permutations(range(8)))
    def reserves(U,marked):
        def aug(c,S):
            for v,b in enumerate(U):
                if b>>c&1 or v in S:continue
                S.add(v)
                if v not in owner or aug(owner[v],S):owner[v]=c;return True
            return False
        owner={}
        for c in set(range(8))-marked:assert aug(c,set())
        for c in sorted(marked):
            if len(owner)==3:break
            aug(c,set())
        assert len(owner)==3
    table=defaultdict(lambda:defaultdict(list));nw=Counter();np=Counter();no=Counter();types=Counter()
    for q in range(6):
     for l in open(f'h8k4_W{q}.tsv'):
        q0,h,s,m,n,C=l.split();q0,h,s,m,n=map(int,(q0,h,s,m,n));assert (q0,h,s.bit_count(),m.bit_count())==(q,8,q,8)
        L=lines(s,m,T,E,own);dep=None
        if C!='-':
            c=list(map(int,C));u=proper(L,c,8);nmark=len(set(c[:8]));assert nmark==6
            assert max(Counter(c[:8]).values())<=2
            dep=frozenset((i,j) for i,j in combinations(range(8),2) if c[i]==c[j]);assert len(dep)==8-nmark
            reserves(u,set(c[:8]));nw[q]+=1;types[8-nmark]+=1
        table[s][m].append((n,dep))
    for s,d in table.items():
        q=s.bit_count();os,aut=print_orbit(s,T,TI,pm);assert os<=levels[q];levels[q]-=os
        ea=[tuple(1<<EI[(1<<p[a])|(1<<p[b])] for a,b in EE) for p in aut]
        seen=set()
        for m,rec in d.items():
            n=rec[0][0];r=[x for nn,x in rec];assert all(nn==n for nn,x in rec)
            if r==[None]:r=[]
            else:assert None not in r and len(r)==len(set(r))
            idx=bits(m);L=[E[i] for i in idx];allowed=[(i,j) for i,j in combinations(range(8),2) if not L[i]&L[j]];D=set(allowed)
            for g in combinations(range(8),3):
                tri=set(combinations(g,2));U=set(g)
                if not tri<=D:continue
                for a,b in combinations(allowed,2):
                    if len(set(a+b))!=4 or U&set(a+b):continue
                    f=tri|{a,b};np[q]+=1;assert any(not f&S for S in r)
            oi={sum(e[i] for i in idx) for e in ea};assert len(oi)==n and not seen&oi;seen|=oi;no[q]+=1
        assert len(seen)==comb(28-3*q,8)
    assert all(not l for l in levels)
    print('W PASS',sum(no.values()),dict(sorted(no.items())),'orbits',sum(nw.values()),'colourings',sum(np.values()),'row patterns',dict(types),'fusion-count breakdown',flush=True)

if __name__=='__main__':
    if not __debug__:raise SystemExit('run without -O')
    if sys.argv[1] in ('A','all'):left()
    if sys.argv[1] in ('W','all'):right()
