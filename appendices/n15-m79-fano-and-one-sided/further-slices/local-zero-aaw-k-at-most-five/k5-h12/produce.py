#!/usr/bin/env python3
from itertools import combinations
from collections import Counter
import json,sys
from w_palette import palette
from colour_util import A,W,V,ALL,crossing_matching,residual

PROFILES=([2,2,2,2,2,1,1],[3,2,2,2,1,1,1],[3,3,2,1,1,1,1],[4,2,2,1,1,1,1],[4,3,1,1,1,1,1])
def rows_of(P):return (0,1) if P[0]<4 else (0,0)
def helper(P,Y):
    U=rows_of(P); owned={e for t in Y for e in combinations(t,2)}; E=sorted(set(combinations(sorted(A),2))-owned)
    rr=list(P)
    for a in U:rr[a]-=1
    for e in E:
        if U[0] in e:continue
        for f in E:
            if e==f or U[1] in f:continue
            hit={a for a in f if P[a]==1}
            if len(hit)>1 or hit&set(e):continue
            if any(rr[a]>2+sum(a in t for t in Y)+int(a in e)+int(a in f) for a in A):continue
            return (*U,e,f,tuple(sorted(hit)))
    raise ValueError('no A same-side helpers')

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
    if sum(len(row)==1 for row in Q)==4:
        SS=[row[0] for row in Q if len(row)==1];Q.append(tuple(SS[:2]))
    B,label=palette(W,X,Q);La={t for t in L if set(t)<=A}-{e,f}; C=a_palette(La,{a:{B[t[1:]] for t in M if t[0]==a} for a in A});C.update({t:B[t] for t in L if set(t)<=W});C.update({t:B[t[1:]] for t in M})
    D=Counter(x for t in G for x in t);Y8={w for w in W if D[w]==7}|{w for w in g[1:] if D[w]==6}; R=crossing_matching(G,set(s),Y8,set(e+d));assert R is not None
    G1=G-set(R);D1=Counter(x for t in G1 for x in t);S=crossing_matching(G1,{a for a in A if D1[a]==6},{w for w in W if D1[w]==6},set(f+g));assert S is not None
    C.update({t:8 for t in (e,d,*R)});C.update({t:9 for t in (f,g,*S)});C.update(residual(G1-set(S),5,10));assert set(C)==L
    return dict(id=r['id'],deferred=(d,g),helpers=(e,f),labels=[label[w] for w in sorted(W)],matching8=R,matching9=S,colours=sorted(C.items()))
if __name__=='__main__':
    for r in map(json.loads,open(sys.argv[1])):print(json.dumps(produce(r),sort_keys=True,separators=(',',':')),flush=True)
