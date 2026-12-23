#!/usr/bin/env python3
"""Literal control utilities; the residual producer imports SAT on demand."""
import json,sys
from itertools import combinations
from collections import Counter
A=set(range(7));W=set(range(7,15));V=A|W;ALL=set(combinations(sorted(V),2))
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
    from pysat.solvers import Cadical195
    L=sorted(G); slots=[tuple(range(n*i+1,n*i+n+1)) for i in range(len(L))]; cnf=list(slots)
    for s in slots:cnf.extend((-u,-v) for u,v in combinations(s,2))
    for i,j in combinations(range(len(L)),2):
        if set(L[i])&set(L[j]):cnf.extend((-a,-b) for a,b in zip(slots[i],slots[j]))
    with Cadical195(bootstrap_with=cnf) as s:
        assert s.solve();z=set(s.get_model())
    return {t:base+next(j for j,v in enumerate(sl) if v in z) for t,sl in zip(L,slots)}

