#!/usr/bin/env python3
"""F3 interior and private-triple certificates, stdlib only. Run with Python 3.10+.

Assumption: all lines touching at least one exterior, and all private triples,
are properly colored, and no such line touching an interior uses an anchor.
The three anchor quintets are colored with distinct anchor colors.
The private-triple certificates, combined with the separate analytic one-reserved-color construction, prove this assumption for T<=6.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product

P = tuple(permutations(range(3)))
T = tuple(product(range(3), repeat=3))
I = {t: i for i, t in enumerate(T)}
GROUPS = ((0, 1), (0, 2), (1, 2))
CROSS = tuple((3*a+i, 3*b+j) for a, b in GROUPS for i, j in product(range(3), repeat=2))
INCOMPAT = tuple(sum(1 << j for j, b in enumerate(T) if sum(x == y for x, y in zip(a, b)) >= 2) for a in T)
AT_EXPONENTS = (4,2,4,4,5,3,5,5,5,0,4,3,3,4,5,4,4,5,2,2,4,4,5,2,2,5,4)


def private_systems(left, chosen=0):
    yield chosen
    while left:
        least = left & -left
        left ^= least
        yield from private_systems(left & ~INCOMPAT[least.bit_length()-1], chosen | least)


def canonical_representatives():
    todo = set(private_systems((1 << len(T))-1))
    assert len(todo) == 11776
    representatives = []
    while todo:
        m = min(todo)
        representatives.append(m)
        ts = [a for i, a in enumerate(T) if m >> i & 1]
        for g in P:
            for p in product(P, repeat=3):
                image = sum(1 << I[tuple(p[i][a[g[i]]] for i in range(3))] for a in ts)
                todo.discard(image)
    assert len(representatives) == 39
    return representatives


def anchor_matchings(m):
    return {(a*3+i, b*3+p[i]) for (a, b), p in zip(GROUPS, m) for i in range(3)}


def residual_graph(mask, m):
    """Full universal residual, including all nine possible j-to-private pairs."""
    t = Counter()
    deleted = set(anchor_matchings(m))
    for i, a in enumerate(T):
        if mask >> i & 1:
            vs = tuple(3*j+v for j, v in enumerate(a))
            t.update(vs)
            deleted.update(combinations(vs, 2))
    ans = {e: 6-t[e[0]]-t[e[1]] for e in CROSS if e not in deleted}
    ans.update({(v, 9+v//3): 6-t[v] for v in range(9)})
    assert min(ans.values()) > 0
    return ans


def peel(lists):
    lists = lists.copy()
    order = []
    while lists:
        d = Counter(v for e in lists for v in e)
        e = next((e for e, k in lists.items() if k >= d[e[0]] + d[e[1]] - 1), None)
        if e is None:
            return None
        del lists[e]
        order.append(e)
    return order


@lru_cache(None)
def signed_permutations(n):
    return tuple((p, (-1)**sum(p[i] > p[j] for i in range(n) for j in range(i+1,n))) for p in permutations(range(n)))


def coefficient(edges, exponents):
    """Coefficient in product_v prod_{i<j, edges incident at v} (X_j-X_i)."""
    incident = [[] for _ in range(12)]
    for i, (u, v) in enumerate(edges):
        incident[u].append((i,v))
        incident[v].append((i,u))
    assert sum(exponents) == sum(len(a)*(len(a)-1)//2 for a in incident)
    candidates = []
    for a in incident:
        candidates.append([(p,s) for p,s in signed_permutations(len(a)) if all(0 <= exponents[i]-r < len(incident[w]) for (i,w),r in zip(a,p))])
    bound = [-1]*len(edges)

    def visit(left):
        if not left:
            return 1
        # Choose the vertex with fewest remaining consistent ranks.
        v,opts = min(((v, [(p,s) for p,s in candidates[v] if all(bound[i]==-1 or exponents[i]-bound[i]==r for (i,w),r in zip(incident[v],p))]) for v in left), key=lambda x:len(x[1]))
        free = [j for j,(i,w) in enumerate(incident[v]) if bound[i]==-1]
        future = left - {v}
        ans = 0
        for p,s in opts:
            for j in free:
                bound[incident[v][j][0]] = p[j]
            ans += s*visit(future)
        for j in free:
            bound[incident[v][j][0]] = -1
        return ans

    return visit(set(range(12)))


def private_polynomial(mask, first_boost=False):
    ts = [x for i, x in enumerate(T) if mask >> i & 1]
    n = len(ts)
    limits = (3 if first_boost else 2,) + (2,)*(n-1) if n else ()
    terms = {(0,)*n: 1}
    for i, j in combinations(range(n), 2):
        if not any(a == b for a, b in zip(ts[i], ts[j])):
            continue
        nxt = Counter()
        for powers, c in terms.items():
            for v, sign in ((i, -1), (j, 1)):
                if powers[v] < limits[v]:
                    new = powers[:v] + (powers[v]+1,) + powers[v+1:]
                    nxt[new] += c*sign
        terms = {powers: c for powers, c in nxt.items() if c}
    return terms


def main():
    reps = canonical_representatives()
    counts = Counter(m.bit_count() for m in reps)
    assert [counts[i] for i in range(10)] == [1,1,2,5,8,9,7,4,1,1]
    cases = 0
    for m in reps:
        if m == 0:
            continue
        assert any(peel(residual_graph(m, p)) is not None for p in product(P, repeat=3)), m
        cases += 1
    assert cases == 38
    g = residual_graph(0, (P[0],)*3)
    assert len(g) == 27 and len(AT_EXPONENTS) == len(g)
    assert all(0 <= r < l for r,l in zip(AT_EXPONENTS,g.values()))
    c = coefficient(tuple(g), AT_EXPONENTS)
    assert c == 3, c
    small = [m for m in reps if m.bit_count() <= 6]
    exceptions = [m for m in small if not private_polynomial(m)]
    assert len(small) == 33
    assert set(exceptions) == {5137,5393,344336,272482}, exceptions
    assert all(private_polynomial(m, first_boost=True) for m in exceptions)
    print('PASS interior: 11776 labeled systems; 39 orbits; 38 greedy certificates; empty mask coefficient +3.')
    print('PASS private T<=6: 33 orbits; 29 with 3-lists; 4 with a 4-list in their first triple and 3-lists elsewhere.')


if __name__ == '__main__':
    main()
