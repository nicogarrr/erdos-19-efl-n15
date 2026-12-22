#!/usr/bin/env python3
"""F3 interior and private-triple certificates, stdlib only. Run with Python 3.10+.

Assumption: all lines touching at least one exterior, and all private triples,
are properly colored, and no such line touching an interior uses an anchor.
The three anchor quintets are colored with distinct anchor colors.
Run without -O. The accompanying proof gives the analytic precoloring construction for every T; this script verifies its finite private-core and polynomial claims.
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


def triples(mask):
    return [x for i, x in enumerate(T) if mask >> i & 1]


def transversal_mask(ts):
    return sum(1 << I[x] for x in ts)


def triples_edges(ts):
    return {frozenset((i,j)) for i,j in combinations(range(len(ts)),2)
            if any(a==b for a,b in zip(ts[i],ts[j]))}


def private_degrees(ts):
    return Counter(3*g+i for x in ts for g,i in enumerate(x))


def free_private_pairs(ts):
    removed = {e for x in ts for e in combinations((x[0],3+x[1],6+x[2]),2)}
    return set(CROSS)-removed


def free_cross_triangles(ts):
    f = free_private_pairs(ts)
    return [x for x in T if set(combinations((x[0],3+x[1],6+x[2]),2)) <= f]


def verify_modular_partition():
    full = [(i,j,(i+j)%3) for i,j in product(range(3),repeat=2)]
    cover = {(a,b,x[a],x[b]):x for a,b in GROUPS for x in full}
    fake = [(0,0,1),(1,1,0),(2,2,2)]
    assert all(sorted(x[i] for x in fake)==[0,1,2] for i in range(3))
    reached = [cover[a,b,x[a],x[b]] for x in fake for a,b in GROUPS]
    assert sorted(reached)==sorted(full)
    partition = [{i for i,(a,b,c) in enumerate(full) if (a-b)%3==r} for r in range(3)]
    assert all(len(s)==3 for s in partition)
    assert triples_edges(full)=={frozenset((i,j)) for a,b in GROUPS for i in partition[a] for j in partition[b]}
    for ts in (full, [x for x in full if x != (0,0,0)]):
        d = private_degrees(ts)
        assert sorted(d.values()) in ([3]*9,[2]*3+[3]*6)
        assert free_cross_triangles(ts)==([] if len(ts)==9 else [(0,0,0)])
    return transversal_mask(full)


def verify_reserve_patterns():
    # Central triple in the double Pasch. A vertex with r=3 has all three
    # singleton exterior lines; r=2 has one singleton; r=1 has none.
    allowed = ((),(0,),(1,),(2,),(0,1,2))
    size_to_r = {0:1,1:2,3:3}
    cases = 0
    for cells in product(allowed,repeat=3):
        singletons = [c for c in cells if len(c)==1]
        if len(set(singletons))!=len(singletons):
            continue  # Two other-exterior lines would own the same pair.
        r_total = sum(size_to_r[len(c)] for c in cells)
        plans = []
        for p in product(*[c+(-1,) for c in cells]):
            used = {i for i in p if i!=-1}
            if len(used)==sum(i!=-1 for i in p):
                plans.append((p,max(0,len(used)-1)))
        assert any(s+t>=r_total-5 and all(x==-1 or y==-1 or x!=y for x,y in zip(p,q))
                   for p,s in plans for q,t in plans), cells
        cases += 1
    # T=8. Assign each of the free pairs xy, xz, yz a possible exterior
    # common to its line or -1. Two sharing a row force all three in that row.
    for xy,xz,yz in product(range(-1,3),repeat=3):
        cp = (xy,xz,yz)
        if any(cp.count(i)==2 for i in range(3)):
            continue
        a = set(range(3))-{xy,xz}
        b = set(range(3))-{xy,yz}
        assert any(i!=j for i in a for j in b)
    return cases


def verify_upper_private(reps):
    fulls = [m for m in private_systems((1<<len(T))-1) if m.bit_count()==9]
    assert len(fulls)==12
    assert sum(m.bit_count()==9 for m in reps)==1
    modular = verify_modular_partition()
    assert modular in fulls
    high = [m for m in reps if m.bit_count()>=7]
    assert set(high)=={305418,2656417,2656529,2664705,2664609,22102794}
    assert {m for m in high if any((m & ~f)==0 for f in fulls)}=={305418,2656417,2664609,22102794}
    assert private_polynomial(2664705, first_boost=True)
    dp = triples(2656529)
    assert dp[0]==(0,0,0) and sorted(private_degrees(dp).values())==[2]*6+[3]*3
    assert all(private_degrees(dp)[v]==3 for v in (0,3,6))
    assert not free_cross_triangles(dp)
    E = triples_edges(dp)
    A,B = (1,5,6),(2,3,4)
    expected = {frozenset((0,i)) for i in range(1,7)}
    expected |= {frozenset(e) for side in (A,B) for e in combinations(side,2)}
    expected |= {frozenset(e) for e in zip(A,B)}
    assert E==expected
    c = verify_reserve_patterns()
    print(f'PASS T>=7: all six private orbits, Latin and prism reductions, modular nine-pair cover, {c} reserve patterns.')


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
    verify_upper_private(reps)


if __name__ == '__main__':
    main()
