#!/usr/bin/env python3
from collections import defaultdict,Counter
from itertools import combinations,permutations
from math import comb
from pathlib import Path
import argparse

def check(path):
    E=sorted(sum(1<<i for i in x) for x in combinations(range(8),2))
    T=sorted(sum(1<<i for i in x) for x in combinations(range(8),3))
    eid={e:i for i,e in enumerate(E)}; tid={t:i for i,t in enumerate(T)}
    owns=[sum(1<<i for i,e in enumerate(E) if t&e==e) for t in T]
    def idx(bits): return [i for i in range(bits.bit_length()) if bits>>i&1]
    table=defaultdict(list)
    for q,pack,marks,n,cs in map(str.split,Path(path).read_text().splitlines()):
        q,pack,marks,n=map(int,(q,pack,marks,n)); ti=idx(pack); mi=idx(marks)
        assert 0<=q<=6 and len(ti)==q and len(mi)==6-q and all(i<56 for i in ti) and all(i<28 for i in mi)
        used=0
        for j in ti:
            assert not (used&owns[j]); used|=owns[j]
        assert not marks&used
        L=[E[i] for i in mi]+[T[i] for i in ti]+[e for i,e in enumerate(E) if not (used|marks)>>i&1]
        c=list(map(int,cs)); assert len(c)==len(L) and all(0<=v<=7 for v in c)
        assert len(set(c[:6-q]))==6-q
        for i,j in combinations(range(len(L)),2): assert c[i]!=c[j] or not L[i]&L[j]
        table[pack].append((marks,n))
    # Independent domain: enumerate every labelled packing directly as an increasing subset of triples.
    levels=[set() for _ in range(7)]
    def gen(j,mask,used,q):
        levels[q].add(mask)
        if q<6:
            for k in range(j,56):
                if not used&owns[k]:gen(k+1,mask+(1<<k),used|owns[k],q+1)
    gen(0,0,0,0)
    perms=list(permutations(range(8)))
    scount=Counter(); pcount=Counter(); mcount=Counter(); acted=Counter()
    for pack,reps in sorted(table.items()):
        q=pack.bit_count(); ti=idx(pack); atom=[tuple(idx(T[i])) for i in ti]
        orbit=set(); auto=[]
        for p in perms:
            v=sum(1<<tid[sum(1<<p[i] for i in a)] for a in atom);orbit.add(v)
            if v==pack:auto.append(p)
        assert len(orbit)*len(auto)==40320 and orbit<=levels[q]
        levels[q].difference_update(orbit); scount[q]+=len(orbit);pcount[q]+=1
        edge_aut=[tuple(1<<eid[(1<<p[u])+(1<<p[v])] for u,v in map(idx,E)) for p in auto]
        seen=set()
        for m, n in reps:
            inds=idx(m)
            image={sum(a[i] for i in inds) for a in edge_aut}
            assert len(image)==n and not (image&seen)
            seen.update(image); mcount[q]+=1
        assert len(seen)==comb(28-3*q,6-q)
        acted[q]+=len(seen)
    assert all(not leftover for leftover in levels)
    print('q  labelled pure   pure orbits   marked orbits   conditional labelled')
    for q in range(7): print(q,scount[q],pcount[q],mcount[q],acted[q])
    print('PASS',sum(mcount.values()),'literal rainbow colourings and full orbit coverage')
if __name__=='__main__':
    if not __debug__: raise SystemExit('run without -O')
    p=argparse.ArgumentParser();p.add_argument('certificate');check(p.parse_args().certificate)
