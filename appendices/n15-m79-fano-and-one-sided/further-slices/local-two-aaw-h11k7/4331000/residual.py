from itertools import combinations
from pathlib import Path
import json,sys
A=set(range(7));W=set(range(7,15));

def lines(triples):
    T=set(map(tuple,triples));p=[e for t in T for e in combinations(t,2)];assert len(T)==13 and len(p)==len(set(p))==39
    L=sorted(T|(set(combinations(range(15),2))-set(p)));assert len(L)==79;return L

def domain():
    rows=[[(0,1),(2,3),(4,5),(6,7)],[(2,4),(3,5),(0,6)],[(2,5),(3,4),(0,7)]]
    MT=[(a,*[w+7 for w in sorted(e)]) for a,row in enumerate(rows) for e in row];em=set(tuple(t[1:]) for t in MT)
    for x,y in combinations(sorted(W-{7}),2):
        if (x,y) in em:continue
        yield dict(id=f'r-{x}-{y}',triples=sorted(MT+[(3,x,y),(3,4,7),(5,6,7)]))

def solve(rec):
    from pysat.solvers import Cadical195
    L=lines(rec['triples']);v=[[15*i+c+1 for c in range(15)] for i in range(79)];cl=list(v)
    for row in v:cl.extend((-x,-y) for x,y in combinations(row,2))
    for i,j in combinations(range(79),2):
        if set(L[i])&set(L[j]):cl.extend((-x,-y) for x,y in zip(v[i],v[j]))
    cl.extend([v[i][k]] for k,i in enumerate(i for i,e in enumerate(L) if 0 in e))
    with Cadical195(bootstrap_with=cl) as sat:
        assert sat.solve(); colours=[(x-1)%15 for x in sat.get_model() if x>0]
    return dict(id=rec['id'],colours=colours)

def verify(rec,w):
    assert rec['id']==w['id'];L=lines(rec['triples']);C=w['colours'];assert len(C)==79 and all(0<=c<15 for c in C)
    assert all(x!=y or not set(a)&set(b) for (a,x),(b,y) in combinations(zip(L,C),2))

if __name__=='__main__':
    mode=sys.argv[1];D=list(domain())
    if mode=='domain':
        for e in D:print(json.dumps(e,separators=(',',':')))
    elif mode=='solve':
        for e in D:
            w=solve(e);verify(e,w);print(json.dumps(w,separators=(',',':')))
    else:
        R=[json.loads(l) for l in Path(sys.argv[2]).read_text().splitlines()];assert len(D)==len(R)
        for a,b in zip(D,R):verify(a,b)
        print('PASS normalized literal',len(R))
