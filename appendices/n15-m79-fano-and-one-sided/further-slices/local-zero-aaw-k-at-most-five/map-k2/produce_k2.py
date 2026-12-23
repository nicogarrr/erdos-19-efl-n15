#!/usr/bin/env python3
"""Generate literal 79-line controls for the k=2 bridge; SAT is optional."""
import json,sys
from itertools import combinations
from collections import Counter
from pysat.solvers import Cadical195
A=set(range(7));W=set(range(7,15));V=A|W;ALL=set(combinations(sorted(V),2))
def geo(r):
 T={tuple(t) for t in r['triples']};P={e for t in T for e in combinations(t,2)};L=T|(ALL-P)
 H={t for t in T if t[0] in A and t[1] in W};X={t for t in T if set(t)<=W};E=sorted(A-{t[0] for t in H});G={e for e in ALL-P if e[0] in A and e[1] in W}
 root=r['profile'].index(3);d=next(t for t in sorted(H) if t[0]==root);M=H-{d};
 Lw=sorted(X|({e for e in ALL if set(e)<=W}-{p for t in X for p in combinations(t,2)})); La=sorted(t for t in L if set(t)<=A)
 return H,E,G,d,M,La,Lw,L

def slot_solver(La,Lw,M,d,E,merge,only=None):
    keys={};cnf=[]
    def key(x):
        if x not in keys:keys[x]=len(keys)+1
        return keys[x]
    def atmost(L):cnf.extend((-x,-y) for x,y in combinations(L,2))
    def one(L):cnf.append(L);atmost(L)
    marked={t[1:]:t[0] for t in M}
    for t in La+Lw:one([key(('line',t,j)) for j in range(8)])
    for v in V:
        for c in range(8):atmost([key(('line',t,c)) for t in La+Lw if v in t])
    for u,v in combinations(sorted(marked),2):
        if merge is None or (u,v)!=merge:
            for c in range(8):cnf.append((-key(('line',u,c)),-key(('line',v,c))))
        else:
            for c in range(8):cnf.extend(((-key(('line',u,c)),key(('line',v,c))),(-key(('line',v,c)),key(('line',u,c)))))
    for t,a in marked.items():
        for c in range(8):
            for aa in La:
                if a in aa:cnf.append((-key(('line',t,c)),-key(('line',aa,c))))
    # Reserve labels/points form a matching, outside the hues of all retained marks.
    for a in E:
        one([key(('R',a,w,c)) for w in sorted(W) for c in range(8)])
        for w in sorted(W):
            for c in range(8):
                rr=key(('R',a,w,c));
                if only is not None and w not in only:cnf.append((-rr,))
                cnf.extend((-rr,-key(('line',t,c))) for t in La if a in t);cnf.extend((-rr,-key(('line',t,c))) for t in Lw if w in t or t in marked)
    for c in range(8):atmost([key(('R',a,w,c)) for a in E for w in sorted(W)])
    for w in sorted(W):atmost([key(('R',a,w,c)) for a in E for c in range(8)])
    for c,t in enumerate(sorted(marked)):
        if merge is not None and t==merge[1]:continue
        cc=c-int(merge is not None and t>merge[1]);cnf.append((key(('line',t,cc)),))
    with Cadical195(bootstrap_with=cnf) as s:
        if not s.solve():return None
        vals=set(s.get_model());z={k for k,v in keys.items() if v in vals}
    return {t:c for ty,t,c in z if ty=='line'} if not E else ({x[1]:x[2] for x in z if x[0]=='line'}, sorted(tuple(x[1:]) for x in z if x[0]=='R'))

def crossing_matching(G,Aneed,Wneed,ban):
    aa=sorted(A-ban,key=lambda a:(a not in Aneed,a));C={a:sorted(w for b,w in G if b==a and w not in ban) for a in aa}
    def rec(i,a_missing,w_missing,used):
        if not a_missing and not w_missing:return ()
        if i==len(aa):return None
        a=aa[i]
        for w in C[a]:
            if w in used:continue
            x=rec(i+1,a_missing-{a},w_missing-{w},used|{w})
            if x is not None:return ((a,w),*x)
        if a not in a_missing:return rec(i+1,a_missing,w_missing,used)
    return rec(0,Aneed,Wneed,set())

def residual(G):
    L=sorted(G); slots=[tuple(range(6*i+1,6*i+7)) for i in range(len(L))]; cnf=list(slots)
    for s in slots:cnf.extend((-u,-v) for u,v in combinations(s,2))
    for i,j in combinations(range(len(L)),2):
        if set(L[i])&set(L[j]):cnf.extend((-a,-b) for a,b in zip(slots[i],slots[j]))
    with Cadical195(bootstrap_with=cnf) as s:
        assert s.solve();z=set(s.get_model())
    return {t:9+next(j for j,v in enumerate(sl) if v in z) for t,sl in zip(L,slots)}

def produce(r):
    H,E,G,d,M,La,Lw,L=geo(r); mu={t[1:]:t[0] for t in M}; choices=[None]+[(e,f) for e,f in combinations(sorted(mu),2) if mu[e]!=mu[f] and not set(e)&set(f)] if len(M)>=7 else [None]
    for m in choices:
        out=slot_solver(La,Lw,M,d,E,m,{w for t in H for w in t[1:]} if r.get("force_reserve_support") else None)
        if out is not None:break
    assert out is not None
    if E:B,R=out
    else:B,R=out,[]
    Z={(a,w):c for a,w,c in R};G-=set(Z);D=Counter(v for e in G for v in e)
    S=crossing_matching(G,{v for v in A if D[v]==7},{v for v in W if D[v]==7},set(d));assert S is not None
    C={t:B[t] for t in La+Lw if t in L};C.update({t:B[t[1:]] for t in M});C.update(Z);C.update({t:8 for t in (*S,d)});C.update(residual(G-set(S)))
    assert set(C)==L
    return dict(id=r['id'],deferred=d,reserves=R,W=sorted((t,B[t]) for t in Lw),matching=S,colours=sorted(C.items()))

if __name__=='__main__':
    for r in map(json.loads,open(sys.argv[1])):print(json.dumps(produce(r),sort_keys=True,separators=(',',':')),flush=True)
