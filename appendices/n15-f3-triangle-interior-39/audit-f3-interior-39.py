from itertools import product, permutations
from collections import Counter
P=list(permutations(range(3)))
S=set()
for grid in product(range(-1,3), repeat=9):
    if all(len([x for x in a if x>=0])==len({x for x in a if x>=0}) for a in (*[grid[i:i+3] for i in range(0,9,3)],*[grid[i::3] for i in range(3)])):
        S.add(frozenset((i//3,i%3,x) for i,x in enumerate(grid) if x>=0))
assert len(S)==11776
R=[]
while S:
    t=next(iter(S)); R.append(t)
    images={frozenset((a[x[i]],b[x[j]],c[x[k]]) for x in t) for (i,j,k) in P for a,b,c in product(P,repeat=3)}
    assert images <= S
    S.difference_update(images)
assert Counter(map(len,R))==dict(enumerate((1,1,2,5,8,9,7,4,1,1)))
U=list(product(range(3),range(3,6)))+list(product(range(3),range(6,9)))+list(product(range(3,6),range(6,9)))
J=[(v,9+v//3) for v in range(9)]

def core(t,m):
    triples=[{a,3+b,6+c} for a,b,c in t]
    tdeg=[sum(v in s for s in triples) for v in range(12)]
    reserved=set()
    for (j,k),p in zip(((0,3),(0,6),(3,6)),m):
        reserved.update((j+i,k+p[i]) for i in range(3))
    E=[a for a in U if a not in reserved and not any(set(a)<=s for s in triples)]+J
    return E,[6-tdeg[u]-tdeg[v] for u,v in E]

def reducible(E,C):
    left=set(range(len(E)))
    nbr=[{j for j,f in enumerate(E) if j!=i and not set(e).isdisjoint(f)} for i,e in enumerate(E)]
    while left:
        nxt={i for i in left if len(nbr[i]&left)<C[i]}
        if not nxt:return False
        left-=nxt
    return True

assert all(any(reducible(*core(t,m)) for m in product(P,repeat=3)) for t in R if t)
E,C=core(set(),((0,1,2),)*3)
exp=(4,2,4,4,5,3,5,5,5,0,4,3,3,4,5,4,4,5,2,2,4,4,5,2,2,5,4)
assert all(r<l for r,l in zip(exp,C))
edge_ends=[tuple(j for j,e in enumerate(E) if v in e) for v in range(12)]
D=list(map(len,edge_ends))
assert sum(exp)==sum(n*(n-1)//2 for n in D)
# Enumerate fixed-order contractions of local Vandermonde tensors. At each step,
# the state stores complementary ranks only along the cut to unvisited vertices.
opts=[]
for v,inds in enumerate(edge_ends):
    w=[sum(E[j])-v for j in inds]
    candidates=[]
    for r in permutations(range(len(inds))):
        if all(0<=exp[j]-x<D[other] for j,x,other in zip(inds,r,w)):
            s=1
            for i in range(len(r)):
                for j in range(i):
                    if r[j]>r[i]:s=-s
            candidates.append((r,s))
    opts.append(candidates)
order=sorted(range(12),key=lambda v:len(opts[v]))
states={(-1,)*len(E):1}
for v in order:
    inds=edge_ends[v]
    out=Counter()
    for state,c in states.items():
        if not c:continue
        for ranks,s in opts[v]:
            if any(state[j]!=-1 and state[j]!=k for j,k in zip(inds,ranks)):continue
            nxt=list(state)
            for j,k in zip(inds,ranks):nxt[j]=exp[j]-k if state[j]==-1 else -1
            out[tuple(nxt)]+=c*s
    states=out
assert dict(states)=={(-1,)*len(E):3}
print('Independent PASS: grids 11776, 39 classes, 38 list eliminations, coefficient +3')
