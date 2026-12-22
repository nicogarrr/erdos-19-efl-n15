#!/usr/bin/env python3
"""Literal producer controls for EFL(15) max5/F3 disjoint; not a census."""
from collections import Counter, defaultdict, deque
from itertools import combinations, product
from random import Random

A, B, C = tuple(range(5)), tuple(range(5, 10)), tuple(range(10, 15))
PAL = set(range(15))
AB = set(product(A, B)); AC = set(product(A, C)); BC = set(product(B, C))


def adj(E):
    d = defaultdict(set)
    for u, v in sorted(E):
        d[u].add(v)
    return d


def matching(E, old=()):
    """Maximum matching by augmenting; all previously covered vertices stay covered."""
    J = adj(E)
    match = {v: u for u, v in old}
    def dfs(u, vis):
        for v in sorted(J[u] - vis):
            vis.add(v)
            if v not in match or dfs(match[v], vis):
                match[v] = u
                return True
        return False
    for u in sorted(set(J) - set(match.values())):
        dfs(u, set())
    return {(u, v) for v, u in match.items()}


def fmt_edges(E):
    return sorted(tuple(e) for e in E)


def degrees(E):
    return Counter(v for e in E for v in e)


def reference(E):
    """BKW Theorem 3 proof: first vertices see higher, second see lower."""
    if not E:
        return {}
    U, V = {u for u, _ in E}, {v for _, v in E}
    left_big = len(U) >= len(V)
    F = E if left_big else {(v, u) for u, v in E}
    J = adj(F)
    for n in range(1, len(J)+1):
        X = next((set(SS) for SS in combinations(sorted(J), n)
                  if len(set().union(*(J[u] for u in SS))) <= n), None)
        if X is not None:
            break
    M = matching({(u,v) for u,v in F if u in X})
    assert len(M) == len(X)
    if not left_big:
        M = {(v,u) for u,v in M}
    ref = reference(E-M)
    c = max(ref.values(), default=0)+1 if left_big else min(ref.values(), default=0)-1
    ref.update(dict.fromkeys(M, c))
    d = degrees(E)
    assert all(seen(ref,e) < max(d[e[0]], d[e[1]]) for e in ref)
    return ref


def seen(ref, e):
    u, v = e
    return sum((x == u and k > ref[e]) or (y == v and k < ref[e])
               for (x,y), k in ref.items())


def bkw(E, colors_at, stats, reference_override=None):
    L = {e: PAL - colors_at[e[0]] - colors_at[e[1]] for e in E}
    ref = reference(E) if reference_override is None else reference_override
    assert set(ref) == E
    assert all(len({ref[e] for e in E if v in e}) == d for v,d in degrees(E).items())
    assert all(seen(ref,e)<len(L[e]) for e in E)
    stats['literal edge inequalities'] += len(E)
    for c in sorted(PAL):
        eligible = {e for e in L if c in L[e]}
        opts = defaultdict(list)
        for u,v in sorted(eligible, key=ref.get):
            opts[u].append(v)
        queue = deque(sorted(opts))
        M = {}
        while queue:
            u = queue.popleft()
            if not opts[u]: continue
            v = opts[u].pop()  # first side prefers larger reference colors
            if v not in M or ref[u,v] < ref[M[v],v]:
                if v in M: queue.append(M[v])
                M[v] = u
            else:
                queue.append(u)
        MM = {(u,v) for v,u in M.items()}
        for e in eligible - MM:
            assert any((e[0]==f[0] and ref[f]>ref[e]) or (e[1]==f[1] and ref[f]<ref[e]) for f in MM)
            L[e].remove(c)
        for u,v in MM:
            assert c not in colors_at[u] and c not in colors_at[v]
            colors_at[u].add(c); colors_at[v].add(c)
            del L[u,v]
    assert not L
    return {e for e in E}


def triples_color(T, colors_at):
    nbr = {e:{f for f in T if e!=f and set(e)&set(f)} for e in T}
    col = {}
    def recurse():
        if len(col)==len(T): return True
        e = max((f for f in T if f not in col), key=lambda f:(len({col[g] for g in nbr[f] if g in col}),len(nbr[f]),f))
        for c in sorted(set(range(3,15))-{col[g] for g in nbr[e] if g in col}):
            col[e]=c
            if recurse(): return True
            del col[e]
        return False
    assert recurse()
    for e,c in col.items():
        for v in e:
            assert c not in colors_at[v]
            colors_at[v].add(c)


def run(T, stats):
    assert T <= set(product(A,B,C))
    assert all(len({(e[i],e[j]) for e in T})==len(T) for i,j in combinations(range(3),2))
    t=degrees(T)
    G=BC-{(b,c) for a,b,c in T}
    EAB=AB-{(a,b) for a,b,c in T}
    EAC=AC-{(a,c) for a,b,c in T}
    Z={a for a in A if t[a]==0}
    O={a for a in A if t[a]==1}
    Q={a for a in A if t[a]==2}
    assert len(G)==25-len(T)
    low=Z|O
    seed={(b,c) for b,c in zip(B,C) if t[b]==0 or t[c]==0}
    N=matching(G,seed)
    assert all(v in {x for e in N for x in e} for v in B+C if t[v]==0)
    E1={e for e in EAB if e[0] in low}
    E2={e for e in EAC if e[0] in low}
    if Z or Q:
        S={v for e in N for v in e}
        E1={e for e in E1 if e[1] in S}
        E2={e for e in E2 if e[1] in S}
    P1=matching(E1); P2=matching(E2)
    if len(P1)!=len(low) or len(P2)!=len(low):
        assert len(O)==5 and not Z and not Q
        if len(P2)!=5:
            stats['exception_swapped']+=1
            return run({(a,c-5,b+5) for a,b,c in T},stats)
        a=next(iter(set(A)-{u for u,v in P1}))
        c0=next(c for u,b,c in T if u==a)
        N=matching({(b,c) for b,c in G if c!=c0})
        assert len(N)==4
        stats['exception']+=1
    S={v for e in N for v in e}
    assert not (Z or Q) or all(v in S for a,v in P1|P2)
    H=(EAB-P1)|(EAC-P2)
    p={v for a,v in P1|P2}
    safe={v for v in S if v not in p or not any((a,v) in H for a in Q)}
    M=matching({(a,v) for (a,v) in H if a in Z and v in safe})
    assert len(M)==len(Z)
    if len(Z):
        stats['BKW reinsert']+=1
        stats['BKW reinsert size '+str(len(M))]+=1
        if Q and 2*(len(N)-len(low)) < len(Z):
            stats['safe companion repair']+=1
    if Q and not Z and len(O)==len(N): stats['tight cover case']+=1
    colors_at={v:{v//5} for v in range(15)}
    triples_color(T,colors_at)
    for b,c in N:
        assert 0 not in colors_at[b]|colors_at[c]
        colors_at[b].add(0); colors_at[c].add(0)
    bkw(G-N, colors_at, stats)
    assert all(len(colors_at[v])==6 and (0 in colors_at[v]) == (v in S) for v in B+C)
    for P, color in ((P1,2),(P2,1)):
        for a,v in P:
            assert color not in colors_at[a]|colors_at[v]
            colors_at[a].add(color); colors_at[v].add(color)
    d=degrees(H)
    d0=degrees(H-M)
    MV={v for a,v in M}
    for a,v in H:
        L=len(PAL-colors_at[a]-colors_at[v])
        if a not in Z:
            assert L>=max(d[a],d[v])
        if (a,v) in M:
            assert L>=8
        elif v in MV:
            assert L>max(d0[a],d0[v])
        else:
            assert L>=max(d0[a],d0[v])
    ref=reference(H-M)
    ref.update(dict.fromkeys(M,min(ref.values(),default=0)-1))
    bkw(H, colors_at, stats, ref)
    assert all(len(colors_at[v])==11-t[v] for v in range(15))
    stats['spaces']+=1
    stats['zero-count '+str(len(Z))]+=1


def fixtures(seed):
    rng=Random(seed)
    cyclic={(a,b,10+(a+b-5)%5) for a,b in product(A,B)}
    yield set()
    yield cyclic
    concentrated={e for e in cyclic if e[1]==5}
    yield concentrated
    yield {e for e in cyclic if e[2]==10}
    yield {e for e in concentrated if e[0]!=0}|{e for e in cyclic if e[0]==0 and e[1] in {5,6}}
    for counts in product(range(6), repeat=5):
        if counts != tuple(sorted(counts)): continue
        for _ in range(3):
            yield {e for a,n in zip(A,counts) for e in rng.sample(sorted(e for e in cyclic if e[0]==a),n)}
    for _ in range(350):
        E=list(product(A,B,C)); rng.shuffle(E)
        T=set(); seen_pairs=set(); limit=rng.randrange(26)
        for e in E:
            if len(T)>=limit: break
            pairs=set(combinations(e,2))
            if not pairs&seen_pairs:
                seen_pairs|=pairs; T.add(e)
        yield T


if __name__=='__main__':
    stats=Counter()
    for T in fixtures(20261222):
        run(T,stats)
    for k,v in sorted(stats.items()): print(f'{k}: {v}')
    assert all(stats[k] for k in ('exception','exception_swapped','tight cover case','safe companion repair','BKW reinsert'))
    print('PASS: chosen fixtures and seeded partial Latin rectangles only; not a census.')
