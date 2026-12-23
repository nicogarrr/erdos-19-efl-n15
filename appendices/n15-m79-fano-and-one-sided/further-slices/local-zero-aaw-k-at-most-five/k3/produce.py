#!/usr/bin/env python3
from collections import Counter
from itertools import combinations
from colour_util import A,W,V,ALL,slot_solver,crossing_matching,residual
import json,sys

def produce(r):
    T={tuple(t) for t in r['triples']};D={e for t in T for e in combinations(t,2)};F=ALL-D;L=T|F
    H={t for t in T if t[0] in A and t[1] in W};X={t for t in T if set(t)<=W}; E=sorted(A-{t[0] for t in H}); G={e for e in F if e[0] in A and e[1] in W};u=0
    assert r['k']==3 and r['deficit'][u]>0 and r['profile'][u] in (3,4)
    marks=sorted(t for t in H if t[0]==u);single=Counter(w for t in H if r['profile'][t[0]]==1 for w in t[1:]);hot={w for w,n in single.items() if n>=4};assert len(hot)<=1
    second=next((t for t in marks if hot&set(t)),marks[-1]) if r['profile'][u]==4 else marks[-1];first=next(t for t in marks if t!=second);M=H-{first,second};Lw=sorted(X|({e for e in ALL if set(e)<=W}-{e for t in X for e in combinations(t,2)}));La=sorted(t for t in L if set(t)<=A);
    mu={t[1:]:t[0] for t in M}; choices=[None]+[(e,f) for e,f in combinations(sorted(mu),2) if mu[e]!=mu[f] and not set(e)&set(f)] if len(M)>=7 else [None];out=None
    only=None
    if r.get('force')=='avoid-second':only=W-set(second)
    if r.get('force')=='mark-support':only={w for t in H for w in t[1:]}
    for m in choices:
        out=slot_solver(La,Lw,M,first,E,m,only)
        if out is not None:break
    assert out is not None
    if E:B,R=out
    else:B,R=out,[]
    Z={(a,w):c for a,w,c in R};G-=set(Z);D=Counter(v for e in G for v in e)
    YW={w for w in W if D[w]==7}|{w for w in second[1:] if D[w]==6};YA={a for a in A if D[a]==7};
    S=crossing_matching(G,YA,YW,set(first));assert S is not None
    G1=G-set(S);D1=Counter(v for e in G1 for v in e);Q=crossing_matching(G1,{v for v in A if D1[v]==6},{v for v in W if D1[v]==6},set(second));assert Q is not None
    C={t:B[t] for t in La+Lw if t in L};C.update({t:B[t[1:]] for t in M});C.update(Z);C.update({t:8 for t in (*S,first)});C.update({t:9 for t in (*Q,second)});C.update(residual(G1-set(Q),5,10));assert set(C)==L
    return dict(id=r['id'],deferred=(first,second),reserves=R,W=sorted((t,B[t]) for t in Lw),matching8=S,matching9=Q,colours=sorted(C.items()))

if __name__=='__main__':
    for r in map(json.loads,open(sys.argv[1])):print(json.dumps(produce(r),sort_keys=True,separators=(',',':')),flush=True)
