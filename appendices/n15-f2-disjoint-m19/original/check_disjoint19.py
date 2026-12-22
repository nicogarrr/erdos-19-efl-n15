#!/usr/bin/env python3
"""Literal controls for m=19. Not a count of all incidence types."""
from collections import Counter, defaultdict
from itertools import combinations
from random import Random
import json
from check_disjoint_dense import search,A,B,W,ALL
from check_literal import complete,literal
from verify_disjoint5 import w_types

def run(T,L):
    whole=complete(ALL,[A,B,*T,*L]); d=Counter({v:5-sum(v in e for e in T) for v in ALL})
    co={}; used=[set() for _ in ALL]
    def add(e,c):
        assert all(c not in used[v] for v in e),(e,c)
        co[e]=c
        for v in e:used[v].add(c)
    def keep(e):return set(ALL).difference(*(used[v] for v in e))
    AB=[e for e in whole if len(e)==2 and e[0] in A and e[1] in B]
    WW=[e for e in whole if len(e)==2 and e[0] in W]
    H={w:[e for e in whole if len(e)==2 and e[0] not in W and e[1]==w] for w in W}
    N={w:{e[0] for e in H[w]} for w in W}
    C={w:[e for e in T if e[0] in N[w] and e[1] in N[w]] for w in W}
    hi=sorted((w for w in W if d[w]>=2),key=lambda w:(d[w],w)); shape=tuple(d[w] for w in hi)
    p=next((v for v in A+B if d[v]>=4),None); pre=set()
    if p is None and any(i in shape for i in (3,4)):
        z=hi[-1]; pre=set(C[z][:13]); assert len(C[z])<=14
        if shape==(3,3):assert len(N[hi[0]]&N[z])>=2
    add(A,13);add(B,14)
    for i,e in enumerate(sorted(pre)):add(e,i)
    for e in T:
        if e not in co:add(e,min(keep(e)&set(range(13))))
    if p is not None:
        own=13 if p in A else 14; opp=27-own
        if d[p]==4:
            opts=[w for w in W if d[w]==1 and p in N[w]]
            assert len(opts)>=2
            if len(L)==2 and all(w in L[1] for w in opts):L=L[::-1]
        for e,c in zip(L,(own,opp)):add(e,c)
        if d[p]==4:
            wo=next(w for w in opts if opp not in used[w]); tags={wo:opp}
        else:
            wo,wa=next((x,y) for x in W for y in W if x!=y and opp not in used[x] and own not in used[y])
            tags={wo:opp,wa:own}
        for w,c in tags.items():used[w].add(c)
        co.update(search(WW,used))
        for w,c in tags.items():used[w].remove(c)
        add((p,wo),opp)
        if d[p]==5:
            add(next(e for e in H[wa] if (e[0] in A)!=(p in A)),own)
        for w in hi:
            co.update(search([e for e in H[w] if e not in co],used))
        for w in W:co.update(search([e for e in H[w] if e not in co],used))
        co.update(search([e for e in AB if p in e],used))
        co.update(search([e for e in AB if e not in co],used));literal(whole,co)
        return 'private_'+str(d[p])+'_W_'+''.join(map(str,shape or (0,)))
    for e,c in zip(L,(13,14)):add(e,c)
    co.update(search(WW,used))
    fork='W_'+''.join(map(str,sorted((d[w] for w in W if d[w]),reverse=True)))
    def hub(w,ban={}):
        # Separate tiny SDR loop, with restrictions only on the designated edges.
        edges=sorted(H[w],key=lambda e:(len(keep(e)-ban.get(e,set())),e))
        avail=[sorted(keep(e)-ban.get(e,set())) for e in edges]
        def rec(i,S,out):
            if i==len(edges):return out
            for c in avail[i]:
                if c not in S:
                    z=rec(i+1,S|{c},out+[c])
                    if z is not None:return z
            return None
        cols=rec(0,set(),[])
        assert cols is not None,(shape,w,edges,avail)
        for e,c in zip(edges,cols):add(e,c)
    if shape==(3,3):
        u,v=hi; shared=N[u]&N[v]; s=len(shared); fork+='_shared_'+str(s)
        ban={}
        if s>=4:
            K={co[e] for e in C[v]}; assert len(K)<=9-s
            for mark in combinations(sorted(shared),s-3):
                unmarked=N[u]-set(mark)
                if not (unmarked&set(A) and unmarked&set(B)):continue
                R=[keep((x,u))-K for x in mark]
                if all(len(set().union(*Z))>=k for k in range(1,len(R)+1) for Z in combinations(R,k)):
                    ban={(x,u):K for x in mark};break
            assert len(ban)==s-3
        hub(u,ban);hub(v)
    elif shape==(2,3):
        u,v=hi; shared=N[u]&N[v]; fork+='_shared_'+str(len(shared))
        if len(shared)==4:
            x=min(shared); q=(x,u)
            danger=(set.intersection(*(set(ALL)-keep((y,v)) for y in N[v]-{x})) & set(range(13))) - used[v]
            assert len(danger)<=3
            hub(u,{q:danger})
        else:hub(u)
        hub(v)
    elif shape==(2,2,2):
        saw=[w for w in hi if used[w]&{13,14}]
        if saw:
            order=[saw[0]]+[w for w in hi if w!=saw[0]]
            for w in order:hub(w)
            fork+='_anchor'
        else:
            b=next(x for x in B if d[x]>=2); touches=[w for w in hi if b in N[w]]
            u,v=touches[0],touches[-1]; w=next(x for x in hi if x not in (u,v))
            hub(u,{(b,u):{13}});hub(w,{(b,w):{13}});hub(v)
            fork+='_protected'
    elif shape==(2,2):
        co.update(search(H[hi[0]]+H[hi[1]],used))
    else:
        for w in hi:hub(w)
    for w in W:co.update(search([e for e in H[w] if e not in co],used))
    assert all(len(keep(e))>=3 for e in AB)
    co.update(search(AB,used));literal(whole,co)
    return fork

def main():
    f0=[(a,b,W[(a+b-5)%5]) for a in A for b in B]
    M=((0,1,2,3,4),(1,0,3,4,2),(2,3,4,0,1),(3,4,1,2,0),(4,2,0,1,3));f1=[(a,b,W[M[a][b-5]]) for a in A for b in B]
    rng=Random(20261222); idx=defaultdict(list); counts=Counter()
    for full in (f0,f1):
        for omit in combinations(full,6):
            D=Counter(v for e in omit for v in e)
            shape=tuple(tuple(sorted(D[v] for v in g)) for g in (A,B,W)); marked=0
            if tuple(sorted(D[w] for w in W)) in ((0,0,0,3,3),(0,0,1,2,3),(0,0,0,2,4)):
                u,v=sorted((w for w in W if D[w]>=2)); X=[{x for e in omit if w in e for x in e[:2]} for w in (u,v)]
                marked=len(X[0]&X[1])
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
    print(json.dumps({'status':'PASS','literal_15_point_controls':sum(counts.values()),'sampled_defect_signatures_and_marked_variants':len(idx),'branches':dict(sorted(counts.items())),'scope':'literal controls, with two Latin arrays and compatible single-triple replacements; no assertion of enumeration or completability'},indent=2))

if __name__=='__main__':main()
