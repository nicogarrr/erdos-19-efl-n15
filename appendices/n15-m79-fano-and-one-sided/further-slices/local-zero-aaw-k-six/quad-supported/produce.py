#!/usr/bin/env python3
"""Optional producer for literal controls for the 44 three-deferral transfer."""
from itertools import combinations,permutations,product
from collections import Counter
import json,sys
from colour_util import A,W,V,ALL,crossing_matching,residual

def take_plan(r,H,Y):
    good=min({a for t in Y for a in t if r['profile'][a]==4});other=1-good
    g=min(t for t in H if t[0]==good)
    f=min(t for t in H if t[0]==other and not set(t[1:])&set(g[1:]))
    e=min(t for t in H if t[0]==other and t!=f)
    return (e,f,g),(),set(),'three'


def protect(H,profile):
    S=[t for t in sorted(H) if profile[t[0]]==1]
    unions=[set(e[1:])|set(f[1:]) for e,f in combinations(S,2) if set(e[1:])&set(f[1:])]
    U1,U2=set(),set()
    if len(S)==1:U1={S[0][1]}
    elif len(S)==2:
        U1=set(S[0][1:])
        if unions:U2={min(set(S[0][1:])&set(S[1][1:]))}
        else:U1.add(S[1][1])
    elif len(S)==3:
        t=next((e for e in S if all(set(e[1:])&U for U in unions)))
        U1=U2=set(t[1:])
    T=[s for s in combinations(S,3) if len({v for t in s for v in t[1:]})==3]
    assert len(T)<=1
    X={(t[0],v) for s in T for t in s[:1] for v in {v for l in s for v in l[1:]}-set(t[1:])}
    return U1,U2,X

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
    if lock is not None:B=[(0,0)]
    elif m<=6:B=[(0,lowk-1)]
    elif m==7:B=[(2,0),(1,1)]
    else:B=[(2,0)]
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

def produce(r):
    T={tuple(t) for t in r['triples']};pairs={e for t in T for e in combinations(t,2)};F=ALL-pairs;L=T|F;H={t for t in T if t[0] in A and t[1] in W}; X={t for t in T if set(t)<=W};Y={t for t in T if set(t)<=A};Z=sorted(A-{t[0] for t in H});G={e for e in F if e[0] in A and e[1] in W}
    D,helpers,extra,mode=take_plan(r,H,Y);M=H-set(D);S=[(*t,helpers[i]) if helpers else (*t,) for i,t in enumerate(D)]; bans=[set(t)| (set(helpers[i]) if helpers else set()) for i,t in enumerate(D)]
    Lw=sorted(X|({e for e in ALL if set(e)<=W}-{e for t in X for e in combinations(t,2)}));La=sorted({t for t in L if set(t)<=A}-set(helpers));lock=None
    B,res=stage(La,Lw,M,Z,lock,3);R={(a,w):c for a,w,c in res};G-=set(R);deg=Counter(v for e in G for v in e)
    A8=set(Z);U1,U2,blockedS=protect(H,r['profile']);blockedV={(a,v) for a in Z for v in U2};
    M8=crossing_matching(G,A8,set(),bans[0]|U1);assert M8 is not None and len(M8)==len(Z)
    G1=G-set(M8);d1=Counter(v for e in G1 for v in e);A9={a for a in A if d1[a]==6};W9={w for w in D[2][1:] if d1[w]==5}
    M9=crossing_matching(G1-blockedV-blockedS,A9,W9,bans[1]);assert M9 is not None;G2=G1-set(M9);ms=[M8,M9]
    d2=Counter(v for e in G2 for v in e);M10=crossing_matching(G2,{a for a in A if d2[a]==5},{w for w in W if d2[w]==5},bans[2]);assert M10 is not None
    ms.append(M10);G2-=set(M10)
    C={t:B[t] for t in La+Lw if t in L};C.update({t:B[t[1:]] for t in M});C.update(R)
    for i,(m,t) in enumerate(zip(ms,D)):
        C[t]=8+i;C.update({e:8+i for e in m});
        if helpers:C[helpers[i]]=8+i
    C.update(residual(G2,7-len(ms),8+len(ms)));assert set(C)==L
    return dict(id=r['id'],mode=mode,deferred=D,helpers=helpers,extra8=sorted(extra),guard=[sorted(U1),sorted(U2),sorted(blockedS)],W=sorted((t,B[t]) for t in Lw),reserves=res,matchings=ms,colours=sorted(C.items()))

if __name__=='__main__':
    for r in map(json.loads,open(sys.argv[1])):print(json.dumps(produce(r),sort_keys=True,separators=(',',':')),flush=True)
