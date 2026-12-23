from itertools import combinations
import json,sys
from pysat.solvers import Cadical195
from domain import V

def solve(T,prev):
    T=list(map(tuple,T));occupied={q for t in T for q in combinations(t,2)};assert len(occupied)==39
    L=sorted(T+[q for q in combinations(V,2) if q not in occupied]);n=len(L);assert n==79
    incident=[[i for i,t in enumerate(L) if v in t] for v in V]
    F=lambda k,c:c*n+k+1
    anchor=max(incident,key=len)
    edges=sorted({e for I in incident for e in combinations(I,2)})
    clauses=[]
    for i,t in enumerate(L):
        cs=[F(i,c) for c in range(15)];clauses.append(cs);clauses.extend((-a,-b) for a,b in combinations(cs,2))
    for i,j in edges:clauses.extend((-F(i,c),-F(j,c)) for c in range(15))
    clauses.extend([F(i,c)] for c,i in enumerate(anchor))
    with Cadical195(bootstrap_with=clauses) as sat:
        if prev:
            perm={prev[L[i]]:c for c,i in enumerate(anchor) if L[i] in prev};free=iter(sorted(set(range(15))-set(perm.values())))
            for c in range(15):
                if c not in perm:perm[c]=next(free)
            sat.set_phases([F(i,perm[prev[t]]) for i,t in enumerate(L) if t in prev])
        if not sat.solve():raise RuntimeError('no checked colouring produced')
        src=[k-1 for k in sat.get_model() if k>0];C=[None]*n
        for q in src:C[q%n]=q//n
        assert None not in C
    return dict(zip(L,C))

if __name__=='__main__':
    prev={}
    for line in open(sys.argv[1]):
        r=json.loads(line);prev=solve(r['triples'],prev);print(json.dumps(dict(id=r['id'],lines=list(prev),colours=list(prev.values())),separators=(',',':')),flush=True)
