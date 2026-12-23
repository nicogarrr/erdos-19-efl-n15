#!/usr/bin/env python3
"""W palette portfolios for three pure W triples (8 points), all local guards."""
from itertools import combinations, permutations
from collections import Counter
from pathlib import Path
import argparse
import json

TYPES={
    'one':((0,1,2),(0,3,4),(5,6,7)),
    'path':((0,1,2),(0,3,4),(1,5,6)),
    'fork':((0,1,2),(0,3,4),(0,5,6)),
    'cycle':((0,1,3),(0,2,4),(1,2,5)),
}

def domain(tri):
    pairs=set(combinations(range(8),2))-{e for t in tri for e in combinations(t,2)}
    L=sorted(pairs|set(tri)); P=[i for i,t in enumerate(L) if len(t)==2]
    comparisons=[(i,j) for i,j in combinations(P,2) if not set(L[i])&set(L[j])]
    pairs_of_comparisons=[(e,f) for e,f in combinations(comparisons,2) if len(set(e+f))==4]
    match_three=[tuple(combinations(e,2)) for e in combinations(P,3) if len(set().union(*(set(L[i]) for i in e)))==6]
    four=[r+(c,) for r in match_three for c in comparisons if not set().union(*map(set,r))&set(c)]
    three_double=[x for x in combinations(comparisons,3) if len(set().union(*map(set,x)))==6]
    return L,pairs_of_comparisons+match_three+four+three_double,len(pairs_of_comparisons),len(match_three),len(four),len(three_double)

def hit(C,guard):return all(C[a]!=C[b] for a,b in guard)

def produce():
    from pysat.solvers import Cadical195
    from random import Random
    out={}
    for typ,tri in TYPES.items():
        L,G,num2,num3,num4,numdd=domain(tri);count=len(G);n=8
        vv=[[n*i+j+1 for j in range(n)] for i in range(len(L))];cnf=[]
        for p in vv:cnf.append(p);cnf.extend((-a,-b) for a,b in combinations(p,2))
        for i,j in combinations(range(len(L)),2):
            if set(L[i])&set(L[j]):cnf.extend((-x,-y) for x,y in zip(vv[i],vv[j]))
        r=Random(100);v=tuple(range(len(L)*n+1));order=list(range(len(G)));r.shuffle(order)
        CC=[]
        with Cadical195(bootstrap_with=cnf) as S:
            while order:
                want=G[order[0]];gate=S.nof_vars()+1
                for a,b in want:S.append_formula([(-gate,-x,-y) for x,y in zip(vv[a],vv[b])])
                S.set_phases([i if r.randrange(2) else -i for i in v if i]);assert S.solve(assumptions=[gate]); m=set(S.get_model())
                C=tuple(next(c for c,x in enumerate(codes) if x in m) for codes in vv)
                S.add_clause([-gate]);CC.append(C);order=[j for j in order if not hit(C,G[j])]
        out[typ]=dict(lines=L,colours=CC)
    return out

def check(data):
    for typ,tri in TYPES.items():
        L,G,num2,num3,num4,numdd=domain(tri);C=data[typ]['colours']
        assert list(map(tuple,data[typ]['lines']))==L
        for colors in C:
            assert len(colors)==len(L) and all(type(c) is int and 0<=c<8 for c in colors)
            cells=[(v,c) for t,c in zip(L,colors) for v in t];assert len(cells)==len(set(cells))
        assert all(any(hit(colors,g) for colors in C) for g in G)
        single=[(i,j) for i,j in combinations(range(len(L)),2) if len(L[i])==len(L[j])==2 and not set(L[i])&set(L[j])]
        assert all(any(hit(c,(s,)) for c in C) for s in single)
        print(f'{typ} palettes={len(C)} single comparisons={len(single)} pair guards={num2} triple guards={num3} four comps={num4} three doubles={numdd}')

def choose(vertices,tri,marks,data):
    for typ,F in TYPES.items():
        target=set(tri)
        for pp in permutations(sorted(vertices)):
            def K(t):return tuple(sorted(pp[v] for v in t))
            if {K(t) for t in F}==target:break
        else:continue
        V=[K(t) for t in data[typ]['lines']]
        for i,col in enumerate(data[typ]['colours']):
            D=dict(zip(V,col))
            if all(len({D[e] for e in rr})==len(rr) for rr in marks):return D,typ,pp,i
    raise ValueError('no W portfolio witness')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--produce',action='store_true');p.add_argument('--path',default='w3-portfolios.json');a=p.parse_args()
    if a.produce:Path(a.path).write_text(json.dumps(produce(),sort_keys=True,separators=(',',':'))+'\n')
    check(json.loads(Path(a.path).read_text()))
