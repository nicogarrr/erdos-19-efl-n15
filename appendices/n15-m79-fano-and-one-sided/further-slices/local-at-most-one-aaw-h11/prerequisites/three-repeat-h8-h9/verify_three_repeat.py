#!/usr/bin/env python3
from itertools import combinations, combinations_with_replacement,permutations
from collections import Counter,defaultdict
from math import comb
from pathlib import Path
import sys
from verify_one_sided import bits,literal_domain,lines,proper,print_orbit,wstar
V=tuple(range(7)); POS=((2,2,2,1,1,1,1),(3,2,1,1,1,1,1),(4,1,1,1,1,1,1))

def left3(path):
    E,T,OWN,levels=literal_domain(7,list,7);I={t:i for i,t in enumerate(T)}
    def act(G,p):return tuple(sorted(tuple(sorted(p[i] for i in g)) for g in G))
    table=defaultdict(list)
    for K,G,rep,n,C in map(str.split,Path(path).read_text().splitlines()):
        table[tuple(map(int,K)),tuple(tuple(map(int,g)) for g in G.split('.'))].append((int(rep),int(n),list(map(int,C))))
    total=0
    for K in POS:
        ps=[p for p in permutations(V) if all(K[v]==K[p[v]] for v in V)]
        alltemp={(g,) for g in combinations(V,3)}
        for a,b in combinations_with_replacement(combinations(V,2),2):
            if all((v in a)+(v in b)<=K[v] for v in V):alltemp.add((a,b))
        gs=set()
        while alltemp:
            g=min(alltemp); image={act(g,p) for p in ps};alltemp-=image;gs.add(g)
        legal=set()
        for l in levels:
            for pack in l:
                if all(sum(T[i]>>v&1 for i in bits(pack))>=K[v]-2 for v in V):legal.add(pack)
        count=0
        for G in sorted(gs):
            remaining=set(legal); auto=[p for p in ps if act(G,p)==G]
            must=[0]*7
            for i,g in enumerate(G):
                for v in g:must[v]|=1<<i
            nc=len(G)
            for v in V:
                for _ in range(K[v]-must[v].bit_count()):must[v]|=1<<nc;nc+=1
            assert nc==8
            for p,n,C in table.pop((K,G)):
                o,_=print_orbit(p,T,I,auto);assert len(o)==n and o<=remaining;remaining-=o
                for u,v in zip(proper(lines(p,0,T,E,OWN),C,7),must):assert not (u&v)
                count+=1
            assert not remaining
        print('A',''.join(map(str,K)),'PASS',len(gs),'templates',count,'rooted orbits');total+=count
    assert not table;print('A totals',total)

def valid_repeat_masks(M,success):
    dd={}; t=0
    for i,j in combinations(range(len(M)),2):
        if not (M[i]&M[j]):dd[i,j]=1<<t;t+=1
    def valid(F):return any(not F&S for S in success)
    e=list(dd)
    for G in combinations(range(len(M)),4):
        xs=list(combinations(G,2))
        if all(x in dd for x in xs): assert valid(sum(dd[x] for x in xs))
    for G in combinations(range(len(M)),3):
        xs=list(combinations(G,2))
        if all(x in dd for x in xs):
            base=sum(dd[x] for x in xs);g=set(G)
            for a,b in e:
                if a not in g and b not in g:assert valid(base|dd[a,b])
    es=[(i,j,(1<<i)|(1<<j),dd[i,j]) for i,j in e]
    for ai,(_,_,U,a) in enumerate(es):
        for bi in range(ai+1,len(es)):
            _,_,W,b=es[bi]
            if U&W:continue
            H=U|W
            for ci in range(bi+1,len(es)):
                _,_,J,c=es[ci]
                if not H&J:assert valid(a|b|c)

def right3(path):
    E,T,OWN,levels=literal_domain(8,sorted,5); EI={e:i for i,e in enumerate(E)};TI={t:i for i,t in enumerate(T)}; EE=list(map(bits,E))
    table=defaultdict(lambda:defaultdict(list));witnesses=Counter();placeholders=Counter()
    for l in open(path):
        q,h,p,m,n,C=l.split();q,h,p,m,n=map(int,(q,h,p,m,n))
        assert h in (8,9) and p.bit_count()==q and q+h<=13 and m.bit_count()==h
        L=lines(p,m,T,E,OWN);e=[(i,j) for i,j in combinations(range(h),2) if not (L[i]&L[j])]
        if C=='-': eq=None;placeholders[h]+=1
        else:
            c=list(map(int,C));use=proper(L,c,8); colors=c[:h]
            assert len(set(colors))==h-2
            eq=sum(1<<k for k,(i,j) in enumerate(e) if colors[i]==colors[j]);assert eq.bit_count() in (2,3)
            wstar(use,set(colors),h-2);witnesses[h]+=1
        table[p][h].append((m,n,eq))
    perm=list(permutations(range(8)));orbits=Counter()
    for p,sub in sorted(table.items()):
        q=p.bit_count(); o,auto=print_orbit(p,T,TI,perm);assert o<=levels[q];levels[q]-=o
        ea=[tuple(1<<EI[(1<<p[u])+(1<<p[v])] for u,v in EE) for p in auto]
        for h in range(8,min(9,13-q)+1):
            mm=defaultdict(list)
            for m,n,b in sub.get(h,[]):mm[m].append((n,b))
            seen=set()
            for m,items in mm.items():
                n=items[0][0];assert all(nn==n for nn,b in items)
                ss=[b for nn,b in items]
                if ss==[None]:ss=[]
                else:assert None not in ss and len(ss)==len(set(ss))
                ii=bits(m);valid_repeat_masks([E[i] for i in ii],ss)
                images={sum(a[i] for i in ii) for a in ea};assert len(images)==n and not images&seen
                seen.update(images);orbits[h]+=1
            assert len(seen)==comb(28-3*q,h)
    assert all(not l for l in levels)
    for h in (8,9):print('W',h,'PASS',orbits[h],witnesses[h],placeholders[h])
    print('W totals',sum(orbits.values()),sum(witnesses.values()),sum(placeholders.values()))

if __name__=='__main__':
    if not __debug__:raise SystemExit('run without -O')
    assert len(sys.argv)==3
    left3(sys.argv[1]);right3(sys.argv[2])
