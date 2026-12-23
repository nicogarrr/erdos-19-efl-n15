#!/usr/bin/env python3
"""Exact coarse r=0 realizability: pure A and marked W are independent shores."""
from itertools import combinations,combinations_with_replacement,permutations
from collections import Counter
from functools import lru_cache
import argparse,json

A=tuple(range(7));W=tuple(range(7,15));TARGETS=tuple(tuple(reversed(t)) for t in combinations_with_replacement(range(5),7) if sum(t)<=13)

def owned_model(V,cap):
    E=tuple(combinations(V,2)); ix={e:1<<j for j,e in enumerate(E)}; T=tuple(combinations(V,3)); owners=[sum(ix[e] for e in combinations(t,2)) for t in T];out=[set() for _ in range(cap+1)]
    def iterate(i,s,mask,k):
        out[k].add(s)
        if k==cap:return
        for j in range(i,len(T)):
            if not mask&owners[j]:iterate(j+1,s+(j,),mask|owners[j],k+1)
    iterate(0,(),0,0)
    return E,T,owners,out

def w_orbits(T,levels):
    it={t:i for i,t in enumerate(T)}; S=tuple(permutations(W));D=[]
    for lv in levels:
        pending=set(lv);reps=[]
        while pending:
            r=min(pending);reps.append(r);pts=[tuple(v-7 for v in T[j]) for j in r]
            orb={tuple(sorted(it[tuple(sorted(g[x] for x in t))] for t in pts)) for g in S}
            assert orb<=pending;pending-=orb
        D.append(reps)
    return D

def shore_a():
    _,T,_,levels=owned_model(A,7);AOK={}
    for p,lv in enumerate(levels):
        counts={}
        for r in sorted(lv):
            d=Counter(v for i in r for v in T[i]);dt=tuple(d[v] for v in A)
            counts.setdefault(dt,tuple(T[i] for i in r))
        for P in TARGETS:
            D={}
            for d,r in counts.items():
                g=tuple(max(0,n-2-d[a]) if n else 0 for a,n in enumerate(P))
                D.setdefault(g,r)
            AOK[P,p]=D
    return AOK,list(map(len,levels))

def shore_w():
    E,T,X,levels=owned_model(W,8); O=w_orbits(T,levels); U=(1<<len(E))-1
    M=[(0,)]
    for k in range(1,5):M.append(tuple(sum(1<<i for i in rr) for rr in combinations(range(len(E)),k) if len({v for i in rr for v in E[i]})==2*k))
    @lru_cache(maxsize=200_000)
    def fill(S,P):
        if not P:return ()
        if sum(P)>S.bit_count():return None
        for j in M[P[0]]:
            if not j&S==j:continue
            alt=fill(S^j,P[1:]);
            if alt is not None:return (j,*alt)
        return None
    out={}
    for q,reps in enumerate(O):
        for P in TARGETS:
            if sum(P)+3*q>28:continue
            for r in reps:
                spare=U^sum(X[j] for j in r);m=fill(spare,tuple(x for x in P if x))
                if m is not None:
                    out[P,q]=tuple(T[j] for j in r)+tuple((a,*E[i]) for a,mr in enumerate(m) for i in range(len(E)) if (mr>>i)&1);break
    return out,list(map(len,levels)),list(map(len,O))

def old(P,p,g):
    h=sum(P); k=h-sum(x>0 for x in P); V=tuple(x for x in P if x); guard=not any(g)
    if k<=1:return 'one-sided-k0-k1'
    if p==7:return 'fano-in-A'
    if k==2 and 3<=h<=9 and guard:return 'one-sided-k2'
    if k==3 and 4<=h<=10 and guard:return 'one-sided-k3'
    if k==4 and guard and (h in (6,7,9) or h==8 and V==(3,2,2,1) or h==10 and V in ((2,2,2,2,1,1),(3,2,2,1,1,1)) or h==11 and V in ((2,2,2,2,1,1,1),(3,2,2,1,1,1,1))):return 'one-sided-k4'
    return None

def records():
    AS,AL=shore_a();WS,WL,WO=shore_w();print('Pure labelled A',AL,'W',WL,'W orbits',WO,file=__import__('sys').stderr)
    for P in sorted(TARGETS,key=lambda P:(sum(P),sum(P)-sum(x>0 for x in P),P)):
        h=sum(P);k=h-sum(x>0 for x in P)
        for p in range(8):
            q=13-h-p
            if not 0<=q<=8:continue
            S=WS.get((P,q)); r=dict(h=h,k=k,profile=P,p=p,q=q)
            if S is None:
                yield dict(r,status='unrealizable-W');continue
            for g,T in sorted(AS[P,p].items()):
                triples=sorted(T+S);assert len(triples)==13 and len({e for t in triples for e in combinations(t,2)})==39
                pin=old(P,p,g);yield dict(r,deficit=g,status='pin-covered' if pin else 'gap-after-pin',source=pin,triples=triples)

if __name__=='__main__':
    for r in records():print(json.dumps(r,sort_keys=True,separators=(',',':')))
