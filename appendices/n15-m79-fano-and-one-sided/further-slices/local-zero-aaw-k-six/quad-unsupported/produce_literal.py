#!/usr/bin/env python3
"""Optional SAT producer for representative full line-colourings."""
from collections import Counter
from itertools import combinations,product
import json,sys
from colour_util import A,W,V,ALL,residual

def merge_modes(M,n):
    ne=[(e,f) for e,f in combinations(M,2) if e[0]!=f[0] and not set(e[1:])&set(f[1:])];S=set(ne)
    if n==0:yield ();return
    if n==1:
        for e in ne:yield (e,)
    if n==2:
        for a,b in combinations(ne,2):
            if not set(a)&set(b):yield (a,b)
        for T in combinations(M,3):
            if all(e in S for e in combinations(T,2)):yield (T,)

def stage(La,Lw,M0,Z,lock=None,lowk=3):
    from pysat.solvers import Cadical195
    from pysat.card import CardEnc,EncType
    marks=sorted(M0);m=len(marks); B=[]
    B=[(0,1)] if m==5 else [(1,0)]
    for n,fused_res in B:
        for merge in merge_modes(marks,n):
            keys={};cnf=[]
            def key(x):
                if x not in keys:keys[x]=len(keys)+1
                return keys[x]
            def atmost(VV):cnf.extend((-a,-b) for a,b in combinations(VV,2))
            def one(VV):cnf.append(VV);atmost(VV)
            for t in La+Lw:one([key(('line',t,c)) for c in range(8)])
            for v in V:
                for c in range(8):atmost([key(('line',t,c)) for t in La+Lw if v in t])
            markh={};c0=0
            for m0 in marks:
                if m0 in markh:continue
                group=next((g for g in merge if m0 in g),(m0,))
                for x in group:markh[x]=c0
                c0+=1
            if lock is not None:
                WL,RS=lock
                for t,c in WL.items():cnf.append((key(('line',t,c)),))
                markh={t:WL[t[1:]] for t in marks}
                for a,(v,c) in zip(Z,RS):cnf.append((key(('reserve',a,v,c)),))
            for t,c in markh.items():
                cnf.append((key(('line',t[1:],c)),));cnf.extend((-key(('line',a,c)),) for a in La if t[0] in a)
            for a in Z:
                one([key(('reserve',a,v,c)) for v in sorted(W) for c in range(8)])
                for v,c in product(sorted(W),range(8)):
                    x=key(('reserve',a,v,c));cnf.extend((-x,-key(('line',t,c))) for t in La if a in t);cnf.extend((-x,-key(('line',t,c))) for t in Lw if v in t)
            for v in W:atmost([key(('reserve',a,v,c)) for a in Z for c in range(8)])
            if lock is None:
                for c in range(8):atmost([key(('reserve',a,v,c)) for a in Z for v in sorted(W)])
                cand=[key(('reserve',a,v,c)) for a in Z for v in sorted(W) for c in set(markh.values())]
                cnf.extend(CardEnc.equals(cand,bound=fused_res,top_id=len(keys),encoding=EncType.seqcounter).clauses)
            with Cadical195(bootstrap_with=cnf) as solver:
                if not solver.solve():continue
                z=set(solver.get_model())
            return {t:c for (ty,t,c),v in ((k,v) for k,v in keys.items() if k[0]=='line') if v in z},sorted(k[1:] for k,v in keys.items() if k[0]=='reserve' and v in z)
    raise ValueError('did not find a literal palette')

def sched(G,D):
    from pysat.solvers import Cadical195
    from pysat.card import CardEnc,EncType,IDPool
    pool=IDPool(); cnf=[];ks={}
    for i,t in enumerate(D):
        for e in sorted(G):
            if not set(e)&set(t):ks[i,e]=pool.id((i,e))
    def add(v,b,n):
        fn=CardEnc.equals if n==0 else CardEnc.atleast if n>0 else CardEnc.atmost
        cnf.extend(fn(v,bound=b,vpool=pool,encoding=EncType.seqcounter).clauses)
    for i in range(4):
        for v in V:add([k for (j,e),k in ks.items() if j==i and v in e],1,-1)
    for e in G:add([k for (j,t),k in ks.items() if t==e],1,-1)
    deg=Counter(v for e in G for v in e)
    for v in V:
        q=[k for (j,e),k in ks.items() if v in e];b=max(0,deg[v]-3)
        if v in A:add(q,b,0)
        elif b:add(q,b,1)
    with Cadical195(bootstrap_with=cnf) as sat:
        if not sat.solve():raise RuntimeError('uncovered schedule fixture')
        yes=set(sat.get_model())
    return [sorted(e for (j,e),k in ks.items() if j==i and k in yes) for i in range(4)]


def colour(r):
    T={tuple(t) for t in r['triples']};H={t for t in T if t[0] in A and t[1] in W};X={t for t in T if set(t)<=W};Y={t for t in T if set(t)<=A};F=ALL-{e for t in T for e in combinations(t,2)};G={e for e in F if e[0] in A and e[1] in W};Z=sorted(A-{t[0] for t in H});
    La=sorted(Y|{e for e in F if set(e)<=A});Lw=sorted(X|{e for e in ALL if set(e)<=W and e not in {z for t in X for z in combinations(t,2)}})
    for u,v in product(*(list(combinations(sorted(t for t in H if t[0]==a),2)) for a in (0,1))):
        D=u+v;M=H-set(D)
        try:P,RS=stage(La,Lw,M,Z)
        except ValueError:continue
        break
    else:raise RuntimeError('no literal local palette')
    R={(a,v):c for a,v,c in RS};G-=set(R);Q=sched(G,D);C={t:P[t] for t in La+Lw if t in F|T};C.update((t,P[t[1:]]) for t in M);C.update(R)
    for i,(t,N) in enumerate(zip(D,Q)):
        C[t]=8+i;C.update((e,8+i) for e in N);G-=set(N)
    C.update(residual(G,3,12));assert set(C)==F|T
    return dict(id=r['id'],deferred=D,reserves=RS,matchings=Q,W=sorted((t,P[t]) for t in Lw),colours=sorted(C.items()))

if __name__=='__main__':
    for r in map(json.loads,open(sys.argv[1])):print(json.dumps(colour(r),sort_keys=True,separators=(',',':')),flush=True)
