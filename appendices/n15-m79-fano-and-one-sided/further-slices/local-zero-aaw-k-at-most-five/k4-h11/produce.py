#!/usr/bin/env python3
from itertools import combinations
from collections import Counter
import json,sys
from w_palette import palette
from colour_util import A,W,V,ALL,crossing_matching,residual

def helper(P,Y):
    single=[a for a in sorted(A) if P[a]==1]; bd=[a for a in sorted(A) if P[a]==2]; banned={e for t in Y for e in combinations(t,2)}
    def edge(a,b):return tuple(sorted((a,b)))
    if P[:2]==[3,3]:
        u,v=0,1
        return next((u,v,edge(v,a),edge(u,b),b) for a in single for b in single if a!=b and edge(v,a) not in banned and edge(u,b) not in banned)
    for b in bd:
        for s in single:
            if edge(b,s) in banned:continue
            for e in combinations([a for a in single if a!=s],2):
                if e not in banned:return 0,0,e,edge(b,s),s
    raise ValueError('no helper A pairs')

def a_palette(L,I):
    from pysat.solvers import Cadical195
    L=sorted(L);V8=[tuple(range(8*i+1,8*i+9)) for i in range(len(L))];cnf=list(V8)
    for a,ids in zip(L,V8):
        cnf.extend((-x,-y) for x,y in combinations(ids,2));cnf.extend((-ids[c],) for v in a for c in I[v]);
    for i,j in combinations(range(len(L)),2):
        if set(L[i])&set(L[j]):cnf.extend((-x,-y) for x,y in zip(V8[i],V8[j]))
    with Cadical195(bootstrap_with=cnf) as sol:
        assert sol.solve();m=set(sol.get_model())
    return {t:next(c for c,k in enumerate(S) if k in m) for t,S in zip(L,V8)}

def produce(r):
    T={tuple(t) for t in r['triples']};D={e for t in T for e in combinations(t,2)};F=ALL-D;L=T|F
    H={t for t in T if t[0] in A and t[1] in W};X=sorted(t for t in T if set(t)<=W);Y={t for t in T if set(t)<=A}; G={e for e in F if e[0] in A and e[1] in W}
    u,v,e,f,s=helper(r['profile'],Y);d=next(t for t in sorted(H) if t[0]==u);g=next(t for t in sorted(H) if t[0]==v and t!=d);M=H-{d,g};Q=[tuple(sorted(t[1:] for t in M if t[0]==a)) for a in sorted(A)]
    B,label=palette(W,X,Q);La={t for t in L if set(t)<=A}-{e,f}; C=a_palette(La,{a:{B[t[1:]] for t in M if t[0]==a} for a in A});C.update({t:B[t] for t in L if set(t)<=W});C.update({t:B[t[1:]] for t in M})
    D=Counter(x for t in G for x in t);Y8={w for w in W if D[w]==7}|{w for w in g[1:] if D[w]==6}; R=crossing_matching(G,{s},Y8,set(e+d));assert R is not None
    G1=G-set(R);D1=Counter(x for t in G1 for x in t);S=crossing_matching(G1,{a for a in A if D1[a]==6},{w for w in W if D1[w]==6},set(f+g));assert S is not None
    C.update({t:8 for t in (e,d,*R)});C.update({t:9 for t in (f,g,*S)});C.update(residual(G1-set(S),5,10));assert set(C)==L
    return dict(id=r['id'],deferred=(d,g),helpers=(e,f),labels=[label[w] for w in sorted(W)],matching8=R,matching9=S,colours=sorted(C.items()))
if __name__=='__main__':
    for r in map(json.loads,open(sys.argv[1])):print(json.dumps(produce(r),sort_keys=True,separators=(',',':')),flush=True)
