#!/usr/bin/env python3
"""Literal controls for the analytical defect-four proof (21 transversals)."""
from collections import Counter,defaultdict
from itertools import combinations
from random import Random
import json
from check_disjoint_dense import search,A,B,W,ALL
from check_literal import complete,literal
from verify_disjoint5 import w_types


def run(T,L):
    line=complete(ALL,[A,B,*T,*L]); Tset=set(T)
    D={v:5-sum(v in e for e in T) for v in ALL}
    co={}; used=[set() for _ in ALL]
    def add(e,c):
        assert all(c not in used[v] for v in e), (e,c)
        co[e]=c
        for v in e:used[v].add(c)
    def keep(e):return set(ALL).difference(*(used[v] for v in e))
    add(A,13); add(B,14)
    core=[e for e in T if D[e[0]] and D[e[1]]];assert len(core)<=12
    for i,e in enumerate(core):add(e,i)
    for e in T:
        if e not in co:add(e,min(keep(e)&set(range(13))))
    ws=[e for e in line if len(e)==2 and not set(e)-set(W)]
    wb=[e for e in line if len(e)==2 and sum(v in W for v in e)==1]
    ab=[e for e in line if len(e)==2 and any(v in A for v in e) and any(v in B for v in e)]
    private_hub=next((v for v in A+B if D[v]==4),None)
    if private_hub is None:
        for e,c in zip(L,(13,14)):add(e,c)
        co.update(search(ws,used))
    else:
        own=13 if private_hub in A else 14;opp=27-own
        cc=(own,opp)
        for e,c in zip(L,cc):add(e,c)
        w0=next(v for v in W if D[v] and opp not in used[v]);used[w0].add(opp)
        co.update(search(ws,used));used[w0].remove(opp)
        e=tuple(sorted((private_hub,w0)));assert e in wb
        add(e,opp)
        co.update(search([p for p in wb if private_hub in p and p not in co],used))
        co.update(search([p for p in wb if p not in co],used))
        assert min(len(keep(e)) for e in ab)>=4
        co.update(search(ab,used));literal(line,co)
        return 'private_hub_4'
    hubs=[w for w in W if D[w]>=2]
    if len(hubs)==2:
        e1,e2=([e for e in wb if w in e] for w in hubs)
        O1={next(v for v in e if v not in W):e for e in e1}; O2={next(v for v in e if v not in W):e for e in e2}
        shared=set(O1)&set(O2)
        s2=set(O2)-shared
        if not shared:
            co.update(search(e1,used));co.update(search(e2,used))
        elif s2:
            x=min(shared); l=keep(O2[x]); T0=keep(O2[min(s2)])
            bad=l-T0 if len(T0)==3 and T0<=l and len(l)==4 else set()
            add(O1[x],min(keep(O1[x])-bad))
            co.update(search([e for e in e1 if e not in co],used))
            assert len(set().union(*(keep(e) for e in e2)))>=4
            co.update(search(e2,used))
        else:
            first=search(e1,used)
            if len(set().union(*(keep(e) for e in e2)))==3:
                for e,c in first.items():
                    for u in e:used[u].remove(c)
                vals=set(first.values())
                e=next((e for e in first if keep(e)-vals),None)
                if e is not None:first[e]=min(keep(e)-vals)
                else:
                    e,f=sorted(first)[:2];first[e],first[f]=first[f],first[e]
                for e,c in first.items():add(e,c)
            else:co.update(first)
            assert len(set().union(*(keep(e) for e in e2)))>=4
            co.update(search(e2,used))
        branch='W_hubs_2_2_shared_'+str(len(shared))
    else:
        branch='W_max_'+str(max(D[v] for v in W))
        if hubs:co.update(search([e for e in wb if hubs[0] in e],used))
    for w in W:
        co.update(search([p for p in wb if w in p and p not in co],used))
    assert min(len(keep(e)) for e in ab)>=3
    co.update(search(ab,used));literal(line,co)
    return branch


def main():
    T0=[(a,b,W[(a+b-5)%5]) for a in A for b in B]; rng=Random(210312)
    bins=defaultdict(list)
    for omit in combinations(T0,4):
        D=Counter(v for e in omit for v in e)
        key=tuple(tuple(sorted(D[v] for v in G)) for G in (A,B,W))
        bins[key].append(omit)
    checks=Counter()
    for z in sorted(w_types()):
        L=[tuple(W[i] for i in e) for e in z]
        alt=((0,1,2,3,4),(1,0,3,4,2),(2,3,4,0,1),(3,4,1,2,0),(4,2,0,1,3))
        dense=[(a,b,W[alt[a][b-5]]) for a in A for b in B if a>=2 or b>=7]
        for _ in range(8):
            rng.shuffle(dense)
            key=run(dense,L);assert key=='W_hubs_2_2_shared_4';checks[key]+=1
        for states in bins.values():
            for omit in rng.sample(states,min(8,len(states))):
                T=[e for e in T0 if e not in omit]
                checks[run(T,L)]+=1
                for ix,e in enumerate(T):
                    mod=next(((e[0],e[1],w) for w in W if w!=e[2] and all(j==ix or len(set(q)&{e[0],e[1],w})<=1 for j,q in enumerate(T))),None)
                    if mod is not None:
                        checks[run(T[:ix]+[mod]+T[ix+1:],L)]+=1
                        break
    print(json.dumps({'status':'PASS','literal_15_point_controls':sum(checks.values()),'sampled_initial_defect_signatures':len(bins),'branches':dict(sorted(checks.items())),'scope':'literal controls only, including compatible single-triple replacements'},indent=2))

if __name__=='__main__':main()
