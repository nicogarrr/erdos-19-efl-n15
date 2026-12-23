import json,itertools,pathlib
data=json.loads(pathlib.Path(__file__).with_name('R2-H0-CROSS-TABLES.json').read_text())
def match(v):
    assert len(v)==len(set(map(tuple,v)))==len({x[0] for x in v})==len({x[1] for x in v})
assert len(data)==5
for d in data:
    F=set()
    for k in ('E8','E9'):
        X,w=d[k]; assert len(X)==2 and len(set(X))==2
        F.update((a,w) for a in X)
    G=set(itertools.product(range(7),range(8)))-F
    assert len(G)==52
    R=d['R']; match(R); assert set(map(tuple,R))=={(i,i) for i in range(7)}
    used=set(map(tuple,R)); assert used<=G
    for k,e in [('M8','E8'),('M9','E9')]:
        M=d[k]; match(M); X,w=d[e]
        assert set(a for a,b in M)==set(range(7))-set(X) and all(b!=w for a,b in M)
        S=set(map(tuple,M)); assert S<=G-used; used|=S
    assert len(G-used)==35
    for M in d['remaining']:
        match(M); S=set(map(tuple,M)); assert len(S)==7 and S<=G-used; used|=S
    assert used==G
    print(d['name'],'PASS 52 genuine cross edges, 35 residual, exact 5 matchings')
print('PASS 5/5')
