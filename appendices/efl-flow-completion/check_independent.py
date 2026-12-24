from itertools import combinations
from random import Random
import networkx as nx


def test(n, cls, rng):
    t=len(cls); V=set(range(n)); a=[]; P=set(combinations(range(n),2)); lost=[0]*n
    for C in cls:
        S=set()
        for L in C:
            assert len(L)>=3 and set(L)<=V and not(set(L)&S)
            S.update(L)
            for u,v in combinations(L,2):
                P.remove(tuple(sorted((u,v)))); lost[u]+=1; lost[v]+=1
        a.append(S)
    W=[V-x for x in a]; k={v:max(0,t-lost[v]) for v in V}; D=sum(k.values()); G=nx.DiGraph()
    G.add_node('s',demand=-D); G.add_node('z',demand=D)
    for v,q in k.items():
        G.add_edge('s',v,capacity=q,weight=0)
    for i,F in enumerate(W):
        j=n+i; G.add_edge(j,'z',capacity=max(0,len(F)-t),weight=0)
        for v in F:
            G.add_edge(v,j,capacity=1,weight=rng.randrange(1,50))
    try: _,flow=nx.network_simplex(G)
    except nx.NetworkXUnfeasible: return None
    old=P.copy(); ixs=list(range(t)); rng.shuffle(ixs); covered={v:0 for v in V}; anticip=0; already=0; over=0
    out={}
    for i in ixs:
        req={v for v in V if flow[v].get(n+i,0)}; X={v for v in req if covered[v]<k[v]}; already+=len(req-X)
        if not X: continue
        H=nx.Graph(); H.add_nodes_from(W[i]); H.add_weighted_edges_from((u,v,int(u in X)+int(v in X)) for u,v in P if u in W[i] and v in W[i] and (u in X or v in X))
        M=nx.max_weight_matching(H); endpoints={v for e in M for v in e}; assert X<=endpoints
        assert all(v not in a[i] for v in endpoints)
        for v in endpoints:
            if v not in X and covered[v]<k[v]: anticip+=1
            if covered[v]>=k[v]: over+=1
            covered[v]+=1
        for u,v in M:
            e=tuple(sorted((u,v))); P.remove(e); out[e]=i
    assert all(covered[v]>=k[v] for v in V)
    assert all(sum(v in e for e in P)<=n-t-1 for v in V)
    omitted={e for e in old if rng.randrange(3)==0}; kept=P-omitted
    assert all(sum(v in e for e in kept)<=n-t-1 for v in V)
    assert len(out)==len(old-P)
    return anticip,already,over

rng=Random(12079)
C=[[] for i in range(8)]
for x in range(43): C[7 if x==42 else x%7].append((x,(x+1)%43,(x+3)%43))
cycle=[test(43,C,rng) for _ in range(12)]; assert all(c is not None for c in cycle)
print('43-cycle across 12 independent allocations and orderings:',[sum(row[i] for row in cycle) for i in range(3)])
for t in range(7,15): assert test(14,[[(x,(x+1)%7,(x+3)%7)] for x in range(7)]+[[] for i in range(t-7)],rng) is None
print('Fano+7: every t=7..14 rejected independently')
acc=[0,0,0]; feasible=0; no=0
for y in range(320):
    n=rng.randrange(5,55); t=rng.randrange(n); used=set(); C=[]
    for i in range(t):
        W=set(range(n)); C.append([])
        for _ in range(rng.randrange(4)):
            if len(W)<3: break
            L=tuple(sorted(rng.sample(sorted(W),rng.randrange(3,min(6,len(W))+1)))); e=set(combinations(L,2))
            if used&e: continue
            used|=e; W.difference_update(L); C[-1].append(L)
    ans=test(n,C,rng)
    if ans is None: no+=1
    else:
        feasible+=1
        for i,m in enumerate(ans): acc[i]+=m
print('random cases:',feasible,no,'advance, fulfilled skips, excess:',acc); assert feasible and no and min(acc)>0
for d in range(3,2001):
    t=3*d-2
    for n in (9*d-3,9*d-2,10*d+5,20*d+1):
        assert (n-3*((n*d+3*t-1)//(3*t)))*d>=t*(t-d)
print('integer rounding check of regular sufficient bound: 7992 checks')
