#!/usr/bin/env python3
"""Literal controls for m=18; two Latin sources and local substitutions, not a census."""
from collections import Counter, defaultdict
from itertools import combinations
from random import Random
import json
from check_disjoint_dense import search,A,B,W,ALL
from check_literal import complete,literal
from verify_disjoint5 import w_types

AL,BL=set(A),set(B); NANC=set(range(13))

def run(T,L):
    whole=complete(ALL,[A,B,*T,*L]); d={v:5-sum(v in e for e in T) for v in ALL}
    co={}; used=[set() for _ in ALL]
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
    order=sorted((w for w in W if d[w]>=2),key=lambda w:(d[w],w)); ds=tuple(d[w] for w in order)
    p=next((v for v in A+B if d[v]>=4),None); pre=set()
    if (p is None or d[p]==4) and any(i in ds for i in (3,4)):
        z=order[-1]; assert len(C[z])<=15; pre=set(C[z][:13])
        if ds==(3,3) and len(N[order[0]]&N[z])==2:
            pre.update(C[order[0]][:5])
    add(A,13);add(B,14)
    for i,e in enumerate(sorted(pre)):assert i<13;add(e,i)
    for e in T:
        if e not in co:add(e,min(keep(e)&NANC))
    fork='W_'+''.join(map(str,sorted((d[w] for w in W if d[w]),reverse=True)))
    def sdr(edges,ban=None):
        edges=[e for e in edges if e not in co]; ban={} if ban is None else ban
        edges.sort(key=lambda e:(len(keep(e)-ban.get(e,set())),e))
        avail=[sorted(keep(e)-ban.get(e,set())) for e in edges]
        def visit(i,S,out):
            if i==len(edges):yield dict(zip(edges,out));return
            for c in avail[i]:
                if c not in S:yield from visit(i+1,S|{c},out+[c])
        return visit(0,set(),[])
    def cast(c):
        for e,k in c.items():add(e,k)
    def hub(w,ban=None):cast(next(sdr(H[w],ban)))
    if p is not None:
        own=13 if p in AL else 14; opp=27-own
        singleton=[w for w in W if d[w]==1 and p in N[w]]
        if d[p]==4:
            if len(L)==2 and all(w in L[1] for w in singleton):L=L[::-1]
        elif len(L)==2 and all(w in L[1] for w in singleton):L=L[::-1]
        for e,c in zip(L,(own,opp)):add(e,c)
        if d[p]==4:
            wo=next((w for w in singleton if opp not in used[w]),None)
            if wo is None:wo=next(w for w in W if p in N[w] and opp not in used[w])
            tags={wo:opp}
        else:
            wo,wa=next((x,y) for x in singleton for y in W if x!=y and opp not in used[x] and own not in used[y]); tags={wo:opp,wa:own}
        for w,c in tags.items():used[w].add(c)
        co.update(search(WW,used))
        for w,c in tags.items():used[w].remove(c)
        add((p,wo),opp)
        if d[p]==5:add(next(e for e in H[wa] if (e[0] in AL)!=(p in AL)),own)
        for w in sorted(order,key=lambda w:(w!=wo,-d[w],w)):hub(w)
        for w in W:hub(w)
        star=[e for e in AB if p in e]; rest=[e for e in AB if p not in e]
        typ='other'
        if len(rest)==3:
            q=set.intersection(*(set(e) for e in rest))
            if q:
                q=q.pop()
                typ='same_side_triangle' if (q in AL)==(p in AL) else 'opposite_side_triangle'
        if typ=='same_side_triangle':
            for choice in sdr(star):
                R=[keep(e)-{c for f,c in choice.items() if set(e)&set(f)} for e in rest]
                if len(set.union(*R))>=3:cast(choice);break
            else:raise AssertionError('no star SDR preserves triangle')
        elif typ=='opposite_side_triangle':
            X=set.union(*(keep(e) for e in rest)); pq=tuple(sorted((p,q)))
            cast(next(sdr(star,{pq:X} if pq in star and len(X)==3 else {})))
        else:cast(next(sdr(star)))
        co.update(search(rest,used));literal(whole,co)
        return 'private_'+str(d[p])+'_'+fork+'_'+typ+('_marked_hub' if d[wo]>1 else '')
    for e,c in zip(L,(13,14)):add(e,c)
    co.update(search(WW,used))
    if ds==(3,3):
        u,v=order; shared=N[u]&N[v]; s=len(shared); fork+='_shared_'+str(s)
        assert s>=2
        ban={}
        if s>=4:
            mark=next(Q for Q in combinations(sorted(shared),s-3) if (N[u]-set(Q))&AL and (N[u]-set(Q))&BL)
            for x in mark:
                danger=(set.intersection(*(set(ALL)-keep((y,v)) for y in N[v]-{x}))&NANC)-used[v]
                assert len(danger)<=3
                ban[(x,u)]=danger
        hub(u,ban);hub(v)
    elif ds==(2,3):
        u,v=order; shared=N[u]&N[v]; fork+='_shared_'+str(len(shared)); ban={}
        if len(shared)==4:
            x=min(shared); danger=(set.intersection(*(set(ALL)-keep((y,v)) for y in N[v]-{x}))&NANC)-used[v]
            assert len(danger)<=3;ban[(x,u)]=danger
        hub(u,ban);hub(v)
    elif ds==(2,2,3):
        u,v,z=order
        b=next(iter(sorted(BL&N[u]&N[v])),None); fork+=('_protected' if b is not None else '_unshared_B')
        hub(z,{} if b is None else {(b,z):{13}})
        hub(u,{} if b is None else {(b,u):{13}});hub(v)
    elif ds==(2,2,2):
        saw=[w for w in order if used[w]&{13,14}]
        if saw:
            for w in [saw[0]]+[w for w in order if w!=saw[0]]:hub(w)
            fork+='_anchor'
        else:
            b=next(x for x in B if sum(x in N[w] for w in order)>=2)
            touch=[w for w in order if b in N[w]];u,v=touch[0],touch[-1]; w=next(x for x in order if x not in (u,v))
            hub(u,{(b,u):{13}});hub(w,{(b,w):{13}});hub(v)
            fork+='_protected'
    elif ds==(2,2):
        co.update(search(H[order[0]]+H[order[1]],used))
    else:
        for w in order[::-1] if ds==(2,5) else order:hub(w)
    for w in W:hub(w)
    assert all(len(keep(e))>=3 for e in AB)
    co.update(search(AB,used));literal(whole,co)
    return fork

def main():
    f0=[(a,b,W[(a+b-5)%5]) for a in A for b in B]
    M=((0,1,2,3,4),(1,0,3,4,2),(2,3,4,0,1),(3,4,1,2,0),(4,2,0,1,3));f1=[(a,b,W[M[a][b-5]]) for a in A for b in B]
    rng=Random(20261223); idx=defaultdict(list); counts=Counter()
    for full in (f0,f1):
        for omit in combinations(full,7):
            D=Counter(v for e in omit for v in e)
            shape=tuple(tuple(sorted(D[v] for v in g)) for g in (A,B,W)); marked=()
            hubs=[w for w in W if D[w]>=2]
            if len(hubs)>=2:
                X={w:{x for e in omit if w in e for x in e[:2]} for w in hubs}
                marked=tuple(sorted((tuple(sorted((D[u],D[v]))),len(X[u]&X[v])) for u,v in combinations(hubs,2)))
            key=(shape,marked)
            if len(idx[key])<64:idx[key].append((full,omit))
    for z in sorted(w_types()):
        L=[tuple(W[i] for i in e) for e in z]
        for states in idx.values():
            for full,omit in rng.sample(states,min(2,len(states))):
                T=[e for e in full if e not in omit]; counts[run(T,L)]+=1
                for j,e in enumerate(T):
                    repl=next(((e[0],e[1],w) for w in W if w!=e[2] and all(j==i or len(set(q)&{e[0],e[1],w})<=1 for i,q in enumerate(T))),None)
                    if repl is not None:counts[run(T[:j]+[repl]+T[j+1:],L)]+=1;break
    print(json.dumps({'status':'PASS','literal_15_point_controls':sum(counts.values()),'sampled_defect_signatures_and_marked_variants':len(idx),'branches':dict(sorted(counts.items())),'scope':'literal controls only; two Latin arrays with compatible single-triple substitutions; no enumeration or completability'},indent=2))

if __name__=='__main__':main()
