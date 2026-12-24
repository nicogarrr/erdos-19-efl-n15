"""Worked examples for the regular degree-four completion."""
from collections import Counter
from itertools import combinations
import networkx as nx
from check_degree3 import solve


def triples(n):
    if n==9:
        return sorted({tuple(sorted((3*i+j,3*((i+a)%3)+(j+b)%3,3*((i+2*a)%3)+(j+2*b)%3)))
                       for a,b in [(0,1),(1,0),(1,1),(1,2)] for i in range(3) for j in range(3)})
    return [tuple(sorted(((x+a)%n for a in (0,1,3)))) for x in range(n)]+[(x,x+n//3,x+2*n//3) for x in range(n//3)]


def replay(n):
    T=triples(n)
    assert Counter(v for L in T for v in L)==dict.fromkeys(range(n),4)
    P=Counter(e for L in T for e in combinations(L,2))
    assert set(P.values())=={1}
    H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(e for e in combinations(range(n),2) if e not in P)
    assert {d for _,d in H.degree}=={n-9}
    old=[set() for _ in range(n)]
    def use(L,c):
        for v in L:
            assert c not in old[v];old[v].add(c)
    for L,c in zip(T,solve(T,range(9))): use(L,c)
    spent=[]
    if n>9:
        if n%2:
            def free(a,b):return set(range(9))-old[a]-old[b]
            u,v=next(e for e in H.edges if len(free(*e))>=2)
            if n==15:
                Q=nx.max_weight_matching(H.subgraph(set(H)-{u}),maxcardinality=True)
                assert 2*len(Q)==n-1
                w=next(next(a for a in e if a!=v) for e in Q if v in e)
                Q={e for e in Q if v not in e}
            else:
                w=next(w for w in H[v] if w!=u)
                Q=nx.max_weight_matching(H.subgraph(set(H)-{u,v,w}),maxcardinality=True)
            use((v,w),min(free(v,w)));use((u,v),min(free(u,v)))
            spent=[(v,w),(u,v)]
        else:
            Q=nx.max_weight_matching(H,maxcardinality=True)
        for a,b in Q: use((a,b),min(set(range(9))-old[a]-old[b]))
        spent.extend(Q)
        assert set(v for e in spent for v in e)==set(range(n))
    H.remove_edges_from(spent)
    if n>9: assert max(dict(H.degree).values())<=n-10
    F=sorted(tuple(sorted(e)) for e in H.edges)
    for e,c in zip(F,solve(F,range(9,n))): use(e,c)
    assert len(P)+len(F)+len(spent)==n*(n-1)//2
    print('n, triples, reserved, residual:',n,len(T),len(spent),len(F))

if __name__=='__main__':
    for n in (9,12,15,18,21):replay(n)
