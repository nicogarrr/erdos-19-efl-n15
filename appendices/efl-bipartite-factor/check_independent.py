from collections import Counter
from itertools import combinations
from random import Random
from decimal import Decimal,localcontext
import networkx as nx

R=Random(5598913)
with localcontext() as ctx:
    ctx.prec=65
    for d in range(3,151):
        vals=[]
        for n in range(6*d-4,9*d-3,2):
            if n*d%3: continue
            z=Decimal(d)+Decimal('.5')+(Decimal(d)*Decimal(2*n).ln()).sqrt(); assert abs(z-z.to_integral_value())>Decimal('1e-45')
            if n>=4*int(z)+2*(d-2): vals.append(n)
        if d in [10,11,12,18,30]: print('d=',d,vals)
    assert all(8*d >= 4*int(Decimal(d)+Decimal('.5')+(Decimal(d)*Decimal(16*d).ln()).sqrt())+2*(d-2) for d in range(18,10000))
print('integer threshold corroborated with Decimal; all n=8d for 18<=d<10000')

def bitcount_checks():
    ct=0
    for m in range(1,5):
        U=(1<<m)-1
        K=[(x,y,x.bit_count()+y.bit_count()-m) for x in range(1,U+1) for y in range(1,U+1) if x.bit_count()+y.bit_count()>m]
        for mask in range(1<<(m*m)):
            row=[(mask>>(m*i))&U for i in range(m)]; col=[sum(bool(z&(1<<i)) for z in row) for i in range(m)]; b=min(*(z.bit_count() for z in row),*col); k=2*b-m
            if k<=0: continue
            assert all(sum((row[i]&y).bit_count() for i in range(m) if x>>i&1)>=k*h for x,y,h in K)
            ct+=1
    print('positive factor-cut hypotheses exhaustively checked for m<=4:',ct)
bitcount_checks()

def family(s):
    n=24*s; m=n//2; d=3*s; t=3*d-2; k=d-2
    triples=[tuple(sorted((x,(x+2*i-1)%n,(x+6*s+4*i)%n))) for x in range(n) for i in range(1,s+1)]
    B=Counter(e for L in triples for e in combinations(L,2)); assert set(B.values())=={1}; B=set(B)
    assert len(triples)==n*s and all((u,u+1) in B for u in range(n-1))
    old=[set() for _ in range(n)]; R.shuffle(triples)
    for L in triples:
        used=set.union(*(old[u] for u in L)); c=min(set(range(t))-used)
        for u in L: old[u].add(c)
    C=nx.DiGraph()
    for u in range(n): C.add_edge('s',u,capacity=k) if u%2==0 else C.add_edge(u,'z',capacity=k)
    for u in range(0,n,2):
        for v in range(1,n,2):
            if tuple(sorted((u,v))) not in B: C.add_edge(u,v,capacity=1)
    val,f=nx.maximum_flow(C,'s','z',flow_func=nx.algorithms.flow.preflow_push); assert val==m*k
    M=[(u,v) for u in range(0,n,2) for v,c in f[u].items() if c]; assert len(M)==m*k and set(Counter(u for e in M for u in e).values())=={k}
    lists={(u,v):set(range(t))-old[u]-old[v] for u,v in M}; assert min(map(len,lists.values()))>=k
    for retries in range(70):
        F=[c.copy() for c in old]; Q=set(M)
        while Q:
            e=min(Q,key=lambda z:len(lists[z]-F[z[0]]-F[z[1]])); u,v=e; avail=sorted(lists[e]-F[u]-F[v]);
            if not avail: break
            c=R.choice(avail); Q.remove(e); F[u].add(c); F[v].add(c)
        if not Q: break
    assert not Q and all(len(x)==d+k for x in F)
    used=B|{tuple(sorted(e)) for e in M}; P=Counter(x for e in combinations(range(n),2) if e not in used for x in e); assert set(P.values())=={n-t-1}
    print('family independently with push-relabel factor, randomized greedy list certificate:',s,n,d,len(M),n-t-1)
for s in (1,6,10): family(s)
