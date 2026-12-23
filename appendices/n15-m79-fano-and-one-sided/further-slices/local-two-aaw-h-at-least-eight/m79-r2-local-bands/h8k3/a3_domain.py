#!/usr/bin/env python3
"""A-side p=3: pure AAA shapes, exclusions and profile representatives."""
from itertools import combinations, permutations
from collections import Counter
from pathlib import Path
import json

A=tuple(range(7));ED=tuple(combinations(A,2));
TYPES={
    'path':((0,1,2),(0,3,4),(1,5,6)),
    'fork':((0,1,2),(0,3,4),(0,5,6)),
    'cycle':((0,1,3),(0,2,4),(1,2,5)),
}

def canon_inputs():
    for typ,P in TYPES.items():
        Aut=[g for g in permutations(A) if {tuple(sorted(g[v] for v in t)) for t in P}==set(P)]
        owned={e for t in P for e in combinations(t,2)};E=sorted(set(ED)-owned)
        for Q in combinations(E,2):
            for d in [*combinations(A,2),*((a,) for a in A if any(a in t for t in P+Q))]:
                if any((tuple(sorted(tuple(sorted(g[v] for v in e)) for e in Q)),tuple(sorted(g[v] for v in d)))<(Q,d) for g in Aut):continue
                profile=[1]*7
                for v in d:profile[v]+=1 if len(d)==2 else 2
                lines=sorted(set(P)|(set(E)-set(Q)))
                yield dict(shape=typ,pure=P,projected=Q,heavy=d,profile=profile,lines=lines)

def mask(vv):return sum(1<<v for v in vv)

if __name__=='__main__':
    data=list(canon_inputs())
    Path('a3-domain.jsonl').write_text(''.join(json.dumps(r,sort_keys=True,separators=(',',':'))+'\n' for r in data))
    Path('a3-domain.txt').write_text(''.join(' '.join(map(str,[*r['profile'],*map(mask,r['lines'])]))+'\n' for r in data))
    print(dict(Counter((r['shape'],len(r['heavy'])) for r in data)))
