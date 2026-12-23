#!/usr/bin/env python3
"""Generate literal 79-line controls for the k=2 bridge; SAT is optional."""
import json,sys
from itertools import combinations
from collections import Counter
from pysat.solvers import Cadical195
A=set(range(7));W=set(range(7,15));V=A|W;ALL=set(combinations(sorted(V),2))
def slot_solver(La,Lw,M,d,E,merge,only=None,reserve_marked=False):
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
                cnf.extend((-rr,-key(('line',t,c))) for t in La if a in t);cnf.extend((-rr,-key(('line',t,c))) for t in Lw if w in t or (t in marked and not reserve_marked))
    for c in range(8):atmost([key(('R',a,w,c)) for a in E for w in sorted(W)])
    for w in sorted(W):atmost([key(('R',a,w,c)) for a in E for c in range(8)])
    if reserve_marked:
        assert merge is None
        one([key(('R',a,w,c)) for a in E for w in sorted(W) for c in range(len(marked))])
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

def residual(G,n=6,base=9):
    L=sorted(G); slots=[tuple(range(n*i+1,n*i+n+1)) for i in range(len(L))]; cnf=list(slots)
    for s in slots:cnf.extend((-u,-v) for u,v in combinations(s,2))
    for i,j in combinations(range(len(L)),2):
        if set(L[i])&set(L[j]):cnf.extend((-a,-b) for a,b in zip(slots[i],slots[j]))
    with Cadical195(bootstrap_with=cnf) as s:
        assert s.solve();z=set(s.get_model())
    return {t:base+next(j for j,v in enumerate(sl) if v in z) for t,sl in zip(L,slots)}

