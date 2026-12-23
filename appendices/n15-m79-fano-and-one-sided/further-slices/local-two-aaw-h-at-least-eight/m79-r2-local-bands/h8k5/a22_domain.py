#!/usr/bin/env python3
from itertools import combinations, permutations
from pathlib import Path
import json
from collections import Counter
A=range(7);pairs=list(combinations(A,2))
TYPES={
    '2dis':((0,1,2),(3,4,5)), '2meet':((0,1,2),(0,3,4)),
    '3path':((0,1,2),(0,3,4),(1,5,6)), '3fork':((0,1,2),(0,3,4),(0,5,6)), '3cycle':((0,1,3),(0,2,4),(1,2,5))
}

def produce():
    for key,T in TYPES.items():
        aut=[g for g in permutations(A) if {tuple(sorted(g[v] for v in t)) for t in T}==set(T)]
        E=[e for e in pairs if not any(set(e)<=set(t) for t in T)]
        for Q in combinations(E,2):
            for D in combinations(A,3):
                if any((tuple(sorted(tuple(sorted(g[v] for v in e)) for e in Q)),tuple(sorted(g[v] for v in D)))<(Q,D) for g in aut):continue
                yield dict(type=key,pure=T,excluded=Q,profile=[2 if i in D else 1 for i in A],doubles=D,lines=sorted(set(T)|(set(E)-set(Q))))

if __name__=='__main__':
    out=list(produce());Path('a22-domain.jsonl').write_text(''.join(json.dumps(r,sort_keys=True,separators=(',',':'))+'\n' for r in out));Path('a22-domain.txt').write_text(''.join(' '.join(map(str,[len(r['lines']),*r['profile'],*[sum(2**v for v in t) for t in r['lines']]]))+'\n' for r in out));print(Counter(r['type'] for r in out))
