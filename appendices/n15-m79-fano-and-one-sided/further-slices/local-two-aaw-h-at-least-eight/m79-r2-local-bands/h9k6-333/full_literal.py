#!/usr/bin/env python3
"""Optional local production of full-line certificates. Replay needs no solver."""
import argparse,json
from itertools import combinations,islice
from pathlib import Path

POINTS=tuple(range(15)); PAIRS=frozenset(combinations(POINTS,2)); N=15

def lines_of(T):
    blocks=frozenset(map(tuple,T)); internal={e for block in blocks for e in combinations(block,2)}
    if len(blocks)!=13 or len(internal)!=39:raise ValueError('not a linear m79 triple set')
    return sorted(blocks|(PAIRS-internal))

def make(r,seed):
    from pysat.solvers import Cadical195
    L=lines_of(r['triples']); keys=[tuple(range(N*i+1,N*i+N+1)) for i in range(len(L))]; clauses=list(keys)
    # A forbidden equality is needed exactly when two lines share a point.
    intersection=[[i for i,t in enumerate(L) if v in t] for v in POINTS]
    for code in keys:clauses.extend((-x,-y) for x,y in combinations(code,2))
    for rows in intersection:
        for i,j in combinations(rows,2):clauses.extend((-a,-b) for a,b in zip(keys[i],keys[j]))
    anchor=max(intersection,key=len)
    if seed is not None:
        # Keep as many of the previous preferred colours as the new anchor permits.
        rename={}
        for c,i in enumerate(anchor):
            x=seed.get(L[i]);
            if x is not None and x not in rename:rename[x]=c
        spare=iter(c for c in range(N) if c not in rename.values())
        for x in range(N):
            if x not in rename:rename[x]=next(spare)
        hints=[keys[i][rename[seed[t]]] for i,t in enumerate(L) if i not in anchor and t in seed]
    else:hints=[]
    clauses.extend((keys[i][c],) for c,i in enumerate(anchor))
    with Cadical195(bootstrap_with=clauses) as s:
        if hints:s.set_phases(hints)
        if not s.solve():raise RuntimeError(f'no witness for {r["id"]}')
        m=set(s.get_model())
    col=[next(c for c,k in enumerate(row) if k in m) for row in keys]
    return dict(id=r['id'],lines=L,colours=col),dict(zip(L,col))

def quotient_star():
    # Three distinct one-factors of a K4, plus one star edge per occupied row.
    quad=(8,9,10,11); center=7; leaves=(12,13,14)
    H=[]
    for a,v in enumerate(quad[1:]):
        H.extend(((a,quad[0],v),(a,*tuple(w for w in quad if w not in (quad[0],v))),(a,center,leaves[a])))
    E=[(3,6,center),(4,5,center)]
    return tuple(sorted(H+E))

def star_inputs():
    B=quotient_star(); forbidden={e for line in B for e in combinations(line,2)}
    candidates=[t for shore in (POINTS[:7],POINTS[7:]) for t in combinations(shore,3) if all(e not in forbidden for e in combinations(t,2))]
    for i,(x,y) in enumerate((x,y) for x,y in combinations(candidates,2) if len(set(x)&set(y))<=1):
        yield dict(id=f'star-k4-{i}',triples=sorted((*B,x,y)))

def main():
    p=argparse.ArgumentParser();p.add_argument('--inputs');p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int);p.add_argument('--write-star-inputs');p.add_argument('--output');a=p.parse_args()
    if a.write_star_inputs:
        with open(a.write_star_inputs,'w') as f:
            for r in star_inputs():f.write(json.dumps(r,separators=(',',':'))+'\n')
        return
    if not a.inputs or not a.output:p.error('--inputs and --output are required for witness generation')
    seed=None
    with open(a.inputs) as f,open(a.output,'w') as out:
        for r in islice(map(json.loads,f),a.start,a.stop):
            w,seed=make(r,seed);out.write(json.dumps(w,separators=(',',':'))+'\n');out.flush()

if __name__=='__main__':main()
