#!/usr/bin/env python3
"""Literal m=16 controls restricted to private defects <=3, not a census."""
from collections import Counter, defaultdict
from itertools import combinations, product, permutations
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
    if mode==(3,3,3):return three(T,L,whole,d,WW,H,N,AB)
    if mode==(4,5):big=big[::-1]

    if mode==(3,5):
        v,u=big; big=[u,v]; pre=set(C[v]); assert len(pre)<=6
        spur={x:next((e for e in T if e[0]==x and e[1] not in N[v]),None) for x in sorted(AL&N[v])}
        spared=set(list(x for x,e in spur.items() if e is not None)[:2]); assert len(spared)==2
        pre.update(spur[x] for x in spared)
    elif mode in ((3,3),(4,4),(4,5)):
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
        P=next((P for P in product(*pool) if len(set(P))==len(P)),None)
        if P is None:
            assert len(small)==3 and len({tuple(S) for S in pool})==1 and big
            P=[*pool[0],min(N[small[-1]]&AL)]
        for w,x in zip(small,P):
            for before in route[:route.index(w)]:
                if x in N[before]:mark[(x,before)].add(14 if x in AL else 13)
    fork='W_'+''.join(map(str,sorted((d[w] for w in W if d[w]),reverse=True)))
    if mode in ((3,3),(3,5)):
        u,v=big; shared=N[u]&N[v]; s=len(shared); fork+='_shared_'+str(s)
        if s>=4:
            if mode==(3,3):
                choices=(Q for Q in combinations(sorted(shared),s-3) if (N[u]-set(Q))&AL and len((N[u]-set(Q))&BL)>=2 and not any(13 in mark[(x,u)] for x in Q))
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

def three(T,L,whole,d,WW,H,N,AB):
    hi=sorted(w for w in W if d[w]==3); low=sorted(set(W)-set(hi)); co={}; used=[set() for _ in ALL]
    def add(e,c):
        assert e not in co and all(c not in used[x] for x in e),(e,c)
        co[e]=c
        for x in e:used[x].add(c)
    def keep(e):return set(ALL).difference(*(used[x] for x in e))
    add(A,13);add(B,14)
    outside=[w for w in hi if all(w not in e for e in L)]
    if not L:
        a,b,c=hi; special=[(next(t for t in T if t[2]==b),0),(next(t for t in T if t[2]==c),1)]
        x=min(N[a]&N[b]); y=min((N[b]&N[c])-{x}); order=[a,b,c]
    elif len(L)==1 and len(L[0])==3 and len(outside)==2:
        a,b=outside;c=next(w for w in hi if w not in outside);order=[a,b,c]
        special=[(next(t for t in T if t[2]==b),0)];x=min(N[a]&N[b]);y=None
    else:
        special=[];order=outside+[w for w in hi if w not in outside]
    reserved={k for t,k in special}
    for t,k in special:add(t,k)
    dense=sorted(t for t in T if t[2] in low)
    for t,k in zip(dense,sorted(NANC-reserved)):add(t,k)
    for t in T:
        if t not in co:add(t,min(keep(t)&(NANC-reserved)))
    for e,k in zip(L,(13,14)):add(e,k)
    if not L:
        u,v,z,r=sorted(hi+[low[0]])
        for pair in ((u,v),(z,r)):add(pair,13)
        for pair in ((u,z),(v,r)):add(pair,14)
    elif special:
        add(tuple(outside),13)
        add(tuple(sorted((a,L[0][0]))),14);add(tuple(sorted((b,L[0][1]))),14)
    for w in W:used[w].update(reserved)
    unfilled=[e for e in WW if e not in co]
    co.update(search(unfilled,used))
    for w in W:used[w].difference_update(reserved);used[w].update(k for e,k in special if w in e)
    for w in order:
        if special and w==a:add((x,a),0)
        if not L and w==b:add((y,b),1)
        temporary=(not L and w==a and y in N[a] and 1 not in used[y])
        if temporary:used[y].add(1)
        co.update(search([e for e in H[w] if e not in co],used))
        if temporary:used[y].remove(1)
    assert all(len(keep(e))>=3 for e in AB)
    co.update(search(AB,used));literal(whole,co)
    return 'W_333_'+('K5' if not L else ('two_exterior' if special else 'other'))

def main():
    f0=[(a,b,W[(a+b-5)%5]) for a in A for b in B]
    M=((0,1,2,3,4),(1,0,3,4,2),(2,3,4,0,1),(3,4,1,2,0),(4,2,0,1,3));f1=[(a,b,W[M[a][b-5]]) for a in A for b in B]
    rng=Random(20261224); idx=defaultdict(list); counts=Counter()
    from itertools import combinations_with_replacement
    parts=[q for q in combinations_with_replacement(range(6),5) if sum(q)==9]
    for full in (f0,f1):
        by={w:[e for e in full if e[2]==w] for w in W}
        for part in parts:
            for k in range(600):
                pat=rng.sample(list(part),len(W))
                omit=tuple(e for w,c in zip(W,pat) for e in rng.sample(by[w],c))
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
