#!/usr/bin/env python3
"""Read the 3 pinned banks, export first positive rainbow per mark partition and reserves for any 6 W."""
import itertools as I,json,sys
from pathlib import Path
V=range(8); E=list(I.combinations(V,2));out=Path(sys.argv[-1]);out.mkdir(exist_ok=True)
bank=sorted((r for path in sys.argv[1:-1] for r in map(json.loads,open(path)) if len(r['pure']) in range(3,9)),key=lambda d:(len(d['pure']),d['pure']))
def put(f,d):print(json.dumps(d,separators=(',',':')),file=f)
def fill(S,F,used):
    if not S:return []
    x,*rem=S
    for c in F[x]:
        if used[c]==4:continue
        used[c]+=1;r=fill(rem,F,used);used[c]-=1
        if r is not None:return [c,*r]
    return None
with (out/'wrainbow-palette.jsonl').open('w') as W,(out/'wrainbow-reserve.jsonl').open('w') as R:
    for i,d in enumerate(bank):
        H=list(map(tuple,d['pure']));q=len(H)
        Efree=[e for e in E if not any(set(e)<=set(t) for t in H)];L=sorted(H+Efree);Ix={e:j for j,e in enumerate(L)}
        for a,b in I.combinations(Efree,2):
            if set(a)&set(b):continue
            idx,col=next((k,c) for k,c in enumerate(d['bank']) if c[Ix[a]]!=c[Ix[b]])
            h=[col[Ix[a]],col[Ix[b]]]; assert len(set(h))==2
            F=[sorted(set(V)-{c for t,c in zip(L,col) if x in t}) for x in V]
            key=dict(q=q,pure=H,rep=i,marks=[a,b]);put(W,dict(key,sourceIndex=idx,line=L,col=col,markHue=h))
            for S in I.combinations(V,6):
                used=[int(c in h) for c in V];r=fill(S,F,used);assert r is not None,(key,S)
                put(R,dict(key,reserveW=S,reserveHue=r))
