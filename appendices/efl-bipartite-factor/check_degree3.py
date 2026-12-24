"""Examples of the regular degree-three completion."""
from collections import Counter
from itertools import combinations

import networkx as nx

FANO = [(0,1,2),(0,3,4),(0,5,6),(1,3,5),(1,4,6),(2,3,6),(2,4,5)]


def solve(lines, palette):
    near = [{j for j,L in enumerate(lines) if j!=i and set(e).intersection(L)}
            for i,e in enumerate(lines)]
    out = [-1]*len(lines)

    def search(todo):
        if not todo: return True
        def free(i):
            return set(palette)-{out[j] for j in near[i]}
        i = min(todo,key=lambda j:(len(free(j)),-len(near[j]&todo),j))
        used = {c for c in out if c>=0}; introduced = False
        for c in sorted(free(i)):
            if c not in used:
                if introduced: continue
                introduced = True
            out[i] = c
            if search(todo-{i}): return True
        out[i] = -1
        return False

    assert search(set(range(len(lines))))
    return out


def test(n, blocks, cyclic):
    T, raw = [],[]
    for block in range(blocks):
        T.extend(tuple(7*block+v for v in F) for F in FANO)
        raw.extend(range(7))
    p = 7*blocks
    C = [tuple(sorted(p+(x+a)%cyclic for a in (0,1,3))) for x in range(cyclic)]
    T.extend(C); raw.extend(solve(C,range(6)))
    assert blocks*7+cyclic == n
    assert Counter(v for L in T for v in L)==dict.fromkeys(range(n),3)
    P = Counter(e for L in T for e in combinations(L,2))
    assert set(P.values())=={1}
    H = nx.Graph(); H.add_nodes_from(range(n))
    H.add_edges_from(e for e in combinations(range(n),2) if e not in P)
    at = [set() for _ in range(n)]

    def add(L,c):
        for v in L:
            assert c not in at[v]
            at[v].add(c)

    if blocks and n%2 and n>7:
        u,v,w = 0,7,8
        old = {c for L,c in zip(T,raw) if v in L}
        target = {c for L,c in zip(T,raw) if u in L}
        U = set(range(7))
        perm = dict(zip(sorted(old)+sorted(U-old),sorted(target)+sorted(U-target)))
        stop = 14 if blocks>=2 else n
        raw = [perm[c] if 7<=L[0]<stop else c for L,c in zip(T,raw)]
    for L,c in zip(T,raw): add(L,c)
    t=7 if blocks else 6
    spent=[]
    if blocks and n>7:
        covered=set()
        if n%2:
            assert H.has_edge(u,v) and H.has_edge(u,w)
            c2 = min(set(range(t))-at[u]-at[w]); add((u,w),c2)
            c1 = min(set(range(t))-at[u]-at[v]); add((u,v),c1)
            spent.extend(((u,v),(u,w))); covered.update((u,v,w))
        Q = nx.max_weight_matching(H.subgraph(set(H)-covered),maxcardinality=True)
        assert 2*len(Q)+len(covered)==n
        for a,b in Q:
            c=min(set(range(t))-at[a]-at[b]); add((a,b),c)
            spent.append(tuple(sorted((a,b))))
    H.remove_edges_from(spent)
    M = sorted(tuple(sorted(e)) for e in H.edges())
    got=max((deg for _,deg in H.degree()),default=0)
    if M: assert got<=n-t-1
    for e,c in zip(M,solve(M,range(t,n))): add(e,c)
    assert len(P)+len(spent)+len(M)==n*(n-1)//2
    assert all(max(cs,default=-1)<n for cs in at)
    print('n, STS(7) blocks, triples, reserved pairs, final pairs, max residual:',
          n,blocks,len(T),len(spent),len(M),got)

if __name__=='__main__':
    for row in [(7,1,0),(8,0,8),(14,2,0),(15,1,8),(17,1,10)]: test(*row)
