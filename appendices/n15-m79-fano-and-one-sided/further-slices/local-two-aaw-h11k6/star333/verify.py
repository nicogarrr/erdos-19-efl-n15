from itertools import combinations
from pathlib import Path
import json,sys

def rows(path):return [json.loads(line) for line in Path(path).read_text().splitlines()]

def own_family():
    P=set(combinations(range(7,15),2)); K=set(combinations(range(7,11),2));L=sorted(P-K-{x for x in P if 11 in x}); fixed={(0,7,8),(0,9,10),(0,11,12),(1,7,9),(1,8,10),(1,11,13),(2,7,10),(2,8,9),(2,11,14)}
    assert len(L)==15
    for q in (4,5,6):
        o=tuple(x for x in range(4,7) if x!=q)
        for a,b in combinations(L,2):
            for x,y in ((a,b),(b,a)):
                yield tuple(sorted(fixed|{(3,q,11),(*o,11),(3,*x),(4,*y)}))

def verify(inp,out):
    expected=set(own_family()); assert len(expected)==len(inp)==len(out)==630;done=set();ids=set()
    for x,y in zip(inp,out):
        T=tuple(map(tuple,x['triples']));assert T in expected and T not in done;done.add(T);assert x['id']==y['id'] and x['id'] not in ids;ids.add(x['id'])
        used=[e for t in T for e in combinations(t,2)];assert len(used)==len(set(used))==39
        L=[tuple(l) for l in y['lines']];C=y['colours']; P=set(combinations(range(15),2))-set(used)
        assert len(L)==len(set(L))==len(C)==79 and set(L)==set(T)|P
        masks=[0]*15
        for t,c in zip(L,C):
            assert isinstance(c,int) and 0<=c<15
            for v in t:
                assert not masks[v] & (1<<c); masks[v] |=1<<c
    assert done==expected
    print('PASS 630 normalized K4-star inputs and 630 complete proper 79-line 15-colourings')

if __name__=='__main__':verify(rows(sys.argv[1]),rows(sys.argv[2]))
