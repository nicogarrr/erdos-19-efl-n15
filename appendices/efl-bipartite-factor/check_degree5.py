"""Finite controls for the degree-five completion."""
from collections import Counter
from itertools import combinations, permutations

import networkx as nx
from check_degree3 import solve


def triples(n):
    if n == 12:
        return [L for a,b in [(1,4),(2,7)] for x in range(13)
                if 12 not in (L:=tuple(sorted((x,(x+a)%13,(x+b)%13))))]
    m=n//3
    qs=next(q for q in permutations(range(m),5) if len({(v-p)%m for p,v in enumerate(q)})==5)
    return [(x,m+(x+p)%m,2*m+(x+q)%m) for p,q in enumerate(qs) for x in range(m)]


def two_factor(E):
    D=nx.Graph();n=len(E);D.add_nodes_from(range(2*n))
    for C in nx.connected_components(E):
        for a,b in nx.eulerian_circuit(E.subgraph(C)):
            D.add_edge(a,n+b)
    M = nx.bipartite.maximum_matching(D,top_nodes=range(n))
    assert len(M)==2*n
    P = nx.Graph();P.add_nodes_from(E)
    P.add_edges_from((u,M[u]-n) for u in range(n))
    assert {d for _,d in P.degree}=={2}
    return P


def lists_on_cycle(L):
    n=len(L)
    if any(L[i]!=L[(i-1)%n] for i in range(n)):
        i=next(i for i in range(n) if L[i]-L[(i-1)%n]); out=[-1]*n
        out[i]=min(L[i]-L[(i-1)%n]);
        for j in range(1,n):
            at=(i+j)%n; out[at]=min(L[at]-{out[(at-1)%n]})
        assert out[i]!=out[(i-1)%n]
        return out
    assert len(L[0])>=3 or n%2==0, 'identical two-lists on an odd cycle'
    a,b,*tail=sorted(L[0]); out=[a if i%2==0 else b for i in range(n)]
    if n%2: out[-1]=tail[0]
    return out


def replay(n):
    T=triples(n)
    assert Counter(v for L in T for v in L)==dict.fromkeys(range(n),5)
    P=Counter(e for L in T for e in combinations(L,2))
    assert set(P.values())=={1}
    E=nx.Graph();E.add_nodes_from(range(n));E.add_edges_from(e for e in combinations(range(n),2) if e not in P)
    assert {d for _,d in E.degree}=={n-11}
    old=[set() for _ in range(n)]
    def add(L,c):
        for v in L:
            assert c not in old[v];old[v].add(c)
    for L,c in zip(T,solve(T,range(12))): add(L,c)
    match=[]; odd=0
    if n==12:
        F=list(E.edges)
        for a,b in F: add((a,b),min(set(range(12))-old[a]-old[b]))
    else:
        if n%2==0:
            match=nx.max_weight_matching(E,maxcardinality=True)
            assert len(match)==n//2
        R=E.copy(); R.remove_edges_from(match)
        S=two_factor(R); F=list(S.edges)
        for C in nx.connected_components(S):
            cyc=[(a,b) for a,b in nx.eulerian_circuit(S.subgraph(C))]
            assert len(C)==len(cyc)
            odd+=len(C)%2
            L=[set(range(12))-old[a]-old[b] for a,b in cyc]
            assert all(len(cs)>=2 for cs in L)
            assert len(C)%2==0 or len(L[0])>=3 or any(cs!=L[0] for cs in L)
            for e,c in zip(cyc,lists_on_cycle(L)): add(e,c)
    E.remove_edges_from(F)
    if n>12: assert {d for _,d in E.degree}=={n-13}
    rest=sorted(tuple(sorted(e)) for e in E.edges)
    for e,c in zip(rest,solve(rest,range(12,n))): add(e,c)
    assert len(P)+len(F)+len(rest)==n*(n-1)//2
    assert all(max(cs,default=-1)<n for cs in old)
    print('n, triples, preliminary matching, odd factor cycles, reserved pairs, residual pairs:',
          n,len(T),len(match),odd,len(F),len(rest))

if __name__=='__main__':
    for n in (12,15,18,21,24): replay(n)
