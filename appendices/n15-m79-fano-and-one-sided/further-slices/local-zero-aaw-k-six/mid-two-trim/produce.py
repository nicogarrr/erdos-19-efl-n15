#!/usr/bin/env python3
"""Optional producer for literal controls of all h7..11, k5 branches."""
from itertools import combinations,combinations_with_replacement,product
from collections import Counter
import json,sys
from colour_util import A,W,V,ALL,crossing_matching,residual

def take_plan(r,H,Y):
    P=r['profile'];rows={a:sorted(t for t in H if t[0]==a) for a in sorted(A)}
    for a,b in combinations_with_replacement(range(7),2):
        q=P.copy();q[a]-=1;q[b]-=1
        if any(q[i]<int(P[i]>0) or P[i]-q[i]<r['deficit'][i] for i in range(7)):continue
        if r['h']==10 and sorted(x for x in q if x)!=[1,2,2,3]:continue
        return (rows[a][0],rows[b][int(a==b)]),(),set(),'ordinary'
    raise ValueError('outside this scope')

def merge_modes(M,n):
    ne=[(e,f) for e,f in combinations(M,2) if e[0]!=f[0] and not set(e[1:])&set(f[1:])]
    for Q in combinations(ne,n):
        if len(set(sum(Q,())))==2*n:yield Q

def stage(La,Lw,M0,Z,lock=None,lowk=3):
    from pysat.solvers import Cadical195
    from pysat.card import CardEnc,EncType
    marks=sorted(M0);m=len(marks); B=[]
    B={7:[(0,3),(1,2)],8:[(2,1)],9:[(3,0),(2,1)]}[m]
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
                allowed=Counter(markh.values());
                if m!=8:
                    cnf.extend((-key(('reserve',a,v,c)),) for a in Z for v in sorted(W) for c,k in allowed.items() if k==2)
                cand=[key(('reserve',a,v,c)) for a in Z for v in sorted(W) for c in allowed]
                cnf.extend(CardEnc.equals(cand,bound=fused_res,top_id=len(keys),encoding=EncType.seqcounter).clauses)
            with Cadical195(bootstrap_with=cnf) as solver:
                if not solver.solve():continue
                z=set(solver.get_model())
            return {t:c for (ty,t,c),v in ((k,v) for k,v in keys.items() if k[0]=='line') if v in z},sorted(k[1:] for k,v in keys.items() if k[0]=='reserve' and v in z)
    raise ValueError('did not find a literal palette')

def produce(r):
    T={tuple(t) for t in r['triples']};pairs={e for t in T for e in combinations(t,2)};F=ALL-pairs;L=T|F;H={t for t in T if t[0] in A and t[1] in W}; X={t for t in T if set(t)<=W};Y={t for t in T if set(t)<=A};Z=sorted(A-{t[0] for t in H});G={e for e in F if e[0] in A and e[1] in W}
    D,helpers,extra,mode=take_plan(r,H,Y);M=H-set(D);S=[(*t,helpers[i]) if helpers else (*t,) for i,t in enumerate(D)]; bans=[set(t)| (set(helpers[i]) if helpers else set()) for i,t in enumerate(D)]
    Lw=sorted(X|({e for e in ALL if set(e)<=W}-{e for t in X for e in combinations(t,2)}));La=sorted({t for t in L if set(t)<=A}-set(helpers));lock=None
    B,res=stage(La,Lw,M,Z,lock,2 if mode=='three' else 3);R={(a,w):c for a,w,c in res};G-=set(R);deg=Counter(v for e in G for v in e)
    A8={a for a in A if deg[a]==7}|({a for a in helpers[1] if r['profile'][a]==1} if helpers else set());W8={w for w in W if deg[w]==7}|({w for w in W if deg[w]==6} if mode=='three' else {w for w in D[1][1:] if deg[w]==6});
    M8=crossing_matching(G,A8,W8,bans[0]|extra);assert M8 is not None
    G1=G-set(M8);d1=Counter(v for e in G1 for v in e);A9={a for a in A if d1[a]==6};W9={w for w in W if d1[w]==6};extra9=None
    if mode=='three':
        W9|={w for w in D[2][1:] if d1[w]==5}
    M9=crossing_matching(G1,A9,W9,bans[1]);assert M9 is not None;G2=G1-set(M9);ms=[M8,M9]
    if mode=='three':
        d2=Counter(v for e in G2 for v in e);M10=crossing_matching(G2,{a for a in A if d2[a]==5},{w for w in W if d2[w]==5},bans[2]);assert M10 is not None
        ms.append(M10);G2-=set(M10)
    C={t:B[t] for t in La+Lw if t in L};C.update({t:B[t[1:]] for t in M});C.update(R)
    for i,(m,t) in enumerate(zip(ms,D)):
        C[t]=8+i;C.update({e:8+i for e in m});
        if helpers:C[helpers[i]]=8+i
    C.update(residual(G2,7-len(ms),8+len(ms)));assert set(C)==L
    return dict(id=r['id'],mode=mode,deferred=D,helpers=helpers,extra8=sorted(extra),extra9=extra9,W=sorted((t,B[t]) for t in Lw),reserves=res,matchings=ms,colours=sorted(C.items()))

if __name__=='__main__':
    for r in map(json.loads,open(sys.argv[1])):print(json.dumps(produce(r),sort_keys=True,separators=(',',':')),flush=True)
