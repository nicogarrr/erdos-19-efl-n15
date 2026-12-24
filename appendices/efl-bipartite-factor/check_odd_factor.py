"""Test of odd-order reserved-color repair. Needs NetworkX 3.4.2."""
from collections import Counter
from itertools import combinations
from fractions import Fraction
from random import Random

import networkx as nx
from check_bipartite_factor import exp_greater_than


def parameters(n, d):
    assert n % 2 and d >= 3
    m = n // 2
    t = 3*d - (d % 2)
    k = t-2*d
    ell = next(a for a in range(1, k+1, 2) if 3*a >= k-1)
    q = 1
    while not exp_greater_than(Fraction((2*q+1)**2, 4*d), 2*n):
        q += 1
    M = 1+d+k//2+q
    assert 3*ell >= k-1 and n-3*ell >= max(4*d+2,k)
    assert n*d > 3*(3*d-2)*(ell-1)
    assert m-M >= k and 4*(k-1)*m >= (M+2*k-1)**2
    return m,t,k,ell,M


def color_factor(F, L, t, rnd, attempts=30):
    # Extra constructive test for these examples. The proof uses BKW instead.
    incident = [set() for _ in range(1+max(v for e in F for v in e))]
    for i,(u,v) in enumerate(F):
        incident[u].add(i); incident[v].add(i)
    lists = [sum(1<<c for c in cs) for cs in L]
    for _ in range(attempts):
        avail = lists.copy()
        bins = [set() for _ in range(t+1)]
        for i,colors in enumerate(avail): bins[colors.bit_count()].add(i)
        out = [-1]*len(F)
        for _ in F:
            j = next(j for j,B in enumerate(bins) if B)
            if j == 0: break
            i = bins[j].pop()
            colors = [c for c in range(t) if avail[i]&(1<<c)]
            c = rnd.choice(colors); out[i] = c
            u,v = F[i]; bit = 1<<c
            for w in incident[u] | incident[v]:
                if out[w] >= 0 or not avail[w]&bit: continue
                b = avail[w].bit_count(); bins[b].remove(w)
                avail[w] ^= bit; bins[b-1].add(w)
        if min(out) >= 0: return out
    raise RuntimeError('greedy replay could not produce an explicit list coloring')


def replay(n,s, full_coloring=True):
    d = 3*s
    m,t,k,ell,M = parameters(n,d)
    R = Random(326711)
    T = [tuple(sorted((x,(x+2*i-1)%n,(x+4*s+4*i)%n)))
         for i in range(1,s+1) for x in range(n)]
    count = Counter(v for L in T for v in L)
    assert count == dict.fromkeys(range(n),d)
    pairs = Counter(e for L in T for e in combinations(L,2))
    assert set(pairs.values()) == {1} and all((v,v+1) in pairs for v in range(n-1))
    P = set(pairs)
    A,C = set(),set()
    for L in T:
        if not A.intersection(L):
            A.update(L); C.add(L)
            if len(C) == ell: break
    assert len(C) == ell and len(A) == 3*ell
    W = set(range(n)) - A
    old = [set() for _ in range(n)]
    for L in T:
        b = set.union(*(old[v] for v in L))
        c = 0 if L in C else next(c for c in range(1,t) if c not in b)
        assert c not in b
        for v in L: old[v].add(c)
    assert all(len(cs) == d for cs in old)
    H = nx.Graph()
    H.add_nodes_from(W)
    H.add_edges_from(e for e in combinations(sorted(W),2) if e not in P)
    Q = {tuple(sorted(e)) for e in nx.max_weight_matching(H,maxcardinality=True)}
    assert len(Q) == len(W)//2 and Counter(v for e in Q for v in e) == dict.fromkeys(W,1)
    for v in W:
        assert 0 not in old[v]; old[v].add(0)
    assert not Q & P
    P |= Q
    A, W = sorted(A), sorted(W)
    low = set(A[:k-1]); high = set(W[:k]); blocks = []
    for group in (A[k-1:], W[k:]):
        assert len(group)%2 == 0
        blocks.extend(zip(group[::2],group[1::2]))
    for a,b in blocks:
        (a,b) = (b,a) if R.randrange(2) else (a,b)
        low.add(a); high.add(b)
    assert len(low) == m and len(high) == m+1 and low|high == set(range(n))
    assert len(high.intersection(W))-len(low.intersection(W)) == k
    D = dict.fromkeys(A,k) | dict.fromkeys(W,k-1)
    need = sum(D[v] for v in high)
    assert need == sum(D[v] for v in low)
    forbidden = Counter(v for a,b in P if (a in high)!=(b in high) for v in (a,b))
    assert max(forbidden.values()) <= M
    N = nx.DiGraph()
    N.add_edges_from((n,u,{'capacity':D[u]}) for u in sorted(low))
    N.add_edges_from((v,n+1,{'capacity':D[v]}) for v in sorted(high))
    N.add_edges_from((u,v,{'capacity':1}) for u in sorted(low) for v in sorted(high) if tuple(sorted((u,v))) not in P)
    val,f = nx.maximum_flow(N,n,n+1,flow_func=nx.algorithms.flow.preflow_push)
    assert val == need
    F = [(u,v) for u in sorted(low) for v in sorted(high) if f[u].get(v,0)]
    assert Counter(v for e in F for v in e) == D
    L = [set(range(t)) - old[u] - old[v] for u,v in F]
    assert all(len(cs) >= max(D[u],D[v]) for (u,v),cs in zip(F,L))
    if full_coloring:
        for (u,v),cs,c in zip(F,L,color_factor(F,L,t,R)):
            assert c in cs and c not in old[u] and c not in old[v]
            old[u].add(c); old[v].add(c)
    P.update(tuple(sorted(e)) for e in F)
    rem = Counter(v for e in combinations(range(n),2) if e not in P for v in e)
    assert rem == dict.fromkeys(range(n),n-t-1)
    print('n,d,t,k,ell,M,cut-slack,matching,factor,residual,list-colored',
          n,d,t,k,ell,M,4*(k-1)*m-(M+2*k-1)**2,len(Q),len(F),n-t-1,full_coloring, flush=True)

if __name__ == '__main__':
    replay(179,7)
    replay(203,8)
    replay(1029,49)
