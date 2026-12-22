#!/usr/bin/env python3
"""Literal m=17 controls restricted to private defects <=3, not a census."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random
import json
from check_disjoint_dense import search,A,B,W,ALL
from check_literal import complete,literal
from verify_disjoint5 import w_types

AL,BL=set(A),set(B); NANC=set(range(13))

def run(T,L):
    whole=complete(ALL,[A,B,*T,*L]); d={v:5-sum(v in e for e in T) for v in ALL}
    assert max(d[v] for v in A+B)<=3
    co={}; used=[set() for _ in ALL]; mark=defaultdict(set)
    def add(e,c):
        assert all(c not in used[v] for v in e),(e,c)
        co[e]=c
        for v in e:used[v].add(c)
    def keep(e):return set(ALL).difference(*(used[v] for v in e))
    AB=[e for e in whole if len(e)==2 and e[0] in AL and e[1] in BL]
    WW=[e for e in whole if len(e)==2 and e[0] in W]
    H={w:[e for e in whole if len(e)==2 and e[0] not in W and e[1]==w] for w in W}
    N={w:{e[0] for e in H[w]} for w in W}
    C={w:[e for e in T if e[0] in N[w] and e[1] in N[w]] for w in W}
    small=sorted(w for w in W if d[w]==2); big=sorted((w for w in W if d[w]>=3),key=lambda w:(d[w],w))
    mode=tuple(d[w] for w in big); pre=set(); spared=set()
    if mode==(3,5):
        v,u=big; big=[u,v]; pre=set(C[v]); assert len(pre)<=5
        spur={x:next((e for e in T if e[0]==x and e[1] not in N[v]),None) for x in sorted(AL&N[v])}
        spared=set(list(x for x,e in spur.items() if e is not None)[:2]); assert len(spared)==2
        pre.update(spur[x] for x in spared)
    elif mode in ((3,3),(4,4)):
        pre=set(C[big[-1]]);assert len(pre)<=13
    elif big:
        pre=set(C[big[-1]][:13]) if d[big[-1]]<=4 else set()
    route=big+small
    add(A,13);add(B,14)
    for i,e in enumerate(sorted(pre)):assert i<13;add(e,i)
    for e in T:
        if e not in co:add(e,min(keep(e)&NANC))
    for e,c in zip(L,(13,14)):add(e,c)
    co.update(search(WW,used))
    if small:
        pool=[sorted(N[w]&BL if big else N[w]) for w in small]
        P=next(P for P in product(*pool) if len(set(P))==len(P))
        for w,x in zip(small,P):
            for before in route[:route.index(w)]:
                if x in N[before]:mark[(x,before)].add(14 if x in AL else 13)
    fork='W_'+''.join(map(str,sorted((d[w] for w in W if d[w]),reverse=True)))
    if mode in ((3,3),(3,5)):
        u,v=big; shared=N[u]&N[v]; s=len(shared); fork+='_shared_'+str(s)
        if s>=4:
            if mode==(3,3):
                choices=(Q for Q in combinations(sorted(shared),s-3) if (N[u]-set(Q))&AL and len((N[u]-set(Q))&BL)>=2)
            else:choices=combinations(sorted(shared-spared),3)
            for x in next(choices):
                danger=(set.intersection(*(set(ALL)-keep((y,v)) for y in N[v]-{x}))&NANC)-used[v]
                assert len(danger)<=3
                mark[(x,u)].update(danger)
    def hub(w):
        L0={e:sorted(keep(e)-mark[e]) for e in H[w]}
        E=sorted(H[w],key=lambda e:(len(L0[e]),e))
        def rec(i,S,out):
            if i==len(E):return out
            for c in L0[E[i]]:
                if c not in S:
                    z=rec(i+1,S|{c},out+[c])
                    if z is not None:return z
            return None
        z=rec(0,set(),[]);assert z is not None,(fork,w,mode,L0)
        for e,c in zip(E,z):add(e,c)
    for w in route:hub(w)
    for w in W:
        if d[w]==1:hub(w)
    assert all(len(keep(e))>=3 for e in AB)
    co.update(search(AB,used));literal(whole,co)
    return fork

def main():
    f0=[(a,b,W[(a+b-5)%5]) for a in A for b in B]
    M=((0,1,2,3,4),(1,0,3,4,2),(2,3,4,0,1),(3,4,1,2,0),(4,2,0,1,3));f1=[(a,b,W[M[a][b-5]]) for a in A for b in B]
    rng=Random(20261224); idx=defaultdict(list); counts=Counter()
    for full in (f0,f1):
        for omit in combinations(full,8):
            D=Counter(v for e in omit for v in e)
            if max(D[x] for x in A+B)>3:continue
            shape=tuple(tuple(sorted(D[v] for v in g)) for g in (A,B,W)); marked=()
            hubs=[w for w in W if D[w]>=2]
            if len(hubs)>=2:
                X={w:{x for e in omit if w in e for x in e[:2]} for w in hubs}
                marked=tuple(sorted((tuple(sorted((D[u],D[v]))),len(X[u]&X[v])) for u,v in combinations(hubs,2)))
            key=(shape,marked)
            if len(idx[key])<16:idx[key].append((full,omit))
    torsos=sorted(w_types())
    for z in torsos:
        L=[tuple(W[i] for i in e) for e in z]
        for states in idx.values():
            full,omit=rng.choice(states)
            T=[e for e in full if e not in omit]; counts[run(T,L)]+=1
            for j,e in enumerate(T):
                repl=next(((e[0],e[1],w) for w in W if w!=e[2] and all(j==i or len(set(q)&{e[0],e[1],w})<=1 for i,q in enumerate(T))),None)
                if repl is not None:counts[run(T[:j]+[repl]+T[j+1:],L)]+=1;break
    print(json.dumps({'status':'PASS','literal_15_point_controls':sum(counts.values()),'sampled_defect_signatures_and_marked_variants':len(idx),'torsos':len(torsos),'branches':dict(sorted(counts.items())),'scope':'private defects <=3, literal controls only, two Latin sources and one compatible replacement, not a census'},indent=2))

if __name__=='__main__':main()
