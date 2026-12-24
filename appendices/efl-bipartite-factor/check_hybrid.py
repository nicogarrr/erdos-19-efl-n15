"""Verify both failures of the old criteria and a literal coloring via the hybrid."""
from collections import Counter
from itertools import combinations

F=((0,1,2),(0,3,4),(0,5,6),(1,3,5),(1,4,6),(2,3,6),(2,4,5))
C=[[L,tuple(u+7 for u in L)] for L in F]
C[5].append((0,7,14)); C[6].append((1,14,15))
PRE=[(3,14,0),(2,14,1),(4,14,2),(4,15,0),(8,15,1),(9,15,2),(11,15,3),(10,15,4)]
FAC=[(5,12,0),(6,13,0)]
SIDE={5,6}
N,T=16,7
V=set(range(N)); tones=set(range(T))

def solve(edges):
    colors={}; adj={e:[f for f in edges if f!=e and set(e)&set(f)] for e in edges}
    def go(todo):
        if not todo:return True
        def avail(e):return set(range(T,N))-{colors[f] for f in adj[e] if f in colors}
        e=min(todo,key=lambda f:(len(avail(f)),f))
        for i in sorted(avail(e)):
            colors[e]=i
            if go(todo-{e}):return True
        colors.pop(e,None)
        return False
    assert go(set(edges))
    return colors

K=[set() for _ in V]
def add(L,i):
    for u in L:
        assert i not in K[u]
        K[u].add(i)

P=Counter(tuple(sorted(p)) for M in C for L in M for p in combinations(L,2))
assert set(P.values())=={1} and len(P)==48
R=set(combinations(range(N),2))-P.keys()
for i,M in enumerate(C):
    for L in M:add(L,i)
reach={0}
while True:
    X=reach|{w for e in P if reach.intersection(e) for w in e}
    if X==reach:break
    reach=X
assert reach==V
assert all(set(x)&set(y) for x,y in combinations(F,2))
assert len(set(C[5][-1])&set(C[6][-1]))==1
D=list(map(len,K)); assert Counter(D)=={1:1,2:1,3:11,4:3}
assert all(D[u]>=3 for u in range(15) if (u,15) in R)
print('all t: old flow upper bound and total demand')
for t in range(7,N):
    bound=7*max(0,N-t-6)+(t-7)*(N-t)
    feasible_totals=[]
    for two in range(8):
        one=14-2*two; zero=t-one-two
        if zero>=0:
            feasible_totals.append(zero*(N-t)+one*max(0,N-t-3)+two*max(0,N-t-6))
    assert max(feasible_totals)==bound
    if t==7:bound-=6  # Both extra triples use distinct colors, all occupied by Fanos.
    demand=sum(max(0,t-2*x) for x in D)
    assert bound<demand
    print(t,bound,demand)

k=[max(0,T-2*d) for d in D]; p={14:3,15:5}
X=[({14,15} if i<3 else {15} if i<5 else set()) for i in range(T)]
for i,S in enumerate(X):
    cap=max(0,N-3*len(C[i])-T)
    assert len(S)<=cap and all(i not in K[v] for v in S)
    assert S<={v for u,w,j in PRE if j==i for v in (u,w)}
assert all(sum(v in S for S in X)==p.get(v,0)<=k[v] for v in V)
used=set(); r=Counter()
for u,v,i in PRE:
    assert (u,v) in R-used
    used.add((u,v)); r.update((u,v)); add((u,v),i)
assert all(r[v]>=p.get(v,0) for v in V)
h={v:max(0,T-2*D[v]-r[v]) for v in V}
assert h=={v:int(v in {5,6,12,13}) for v in V}
assert all((u in SIDE)!=(v in SIDE) and h[u] and h[v] and (u,v) in R-used and i in (tones-K[u]-K[v]) and len(tones-K[u]-K[v])>=max(h[u],h[v]) for u,v,i in FAC)
assert Counter(w for u,v,_ in FAC for w in (u,v))=={w:d for w,d in h.items() if d}
for u,v,i in FAC:
    add((u,v),i); used.add((u,v))
E=sorted(R-used); delta=max(Counter(w for e in E for w in e).values())
assert delta==8 and len(E)==62
for e,i in solve(E).items():add(e,i)
assert len(P)+len(E)+len(used)==120
print('verified full coloring: triples/first reserve/factor/final/max residual degree',16,len(PRE),len(FAC),len(E),delta)
