from collections import Counter, deque
from fractions import Fraction
from itertools import combinations


def exp_greater_than(q, z):
    """Compare exp(q)>z using rational brackets, with no floating point."""
    assert q >= 0 and z > 1
    if q == 0:
        return False
    lower = term = Fraction(1)
    for j in range(1, 2000):
        term *= q / j
        lower += term
        if lower > z:
            return True
        if j + 2 > q:
            upper = lower + term * q / (j + 1) / (1 - q / (j + 2))
            if upper <= z:
                return False
    raise ArithmeticError('comparison not resolved')


def threshold_passes(n, d):
    assert n % 2 == 0 and d >= 3
    H = (n - 6*d + 4) // 4
    return H >= 0 and exp_greater_than(Fraction((2*H+1)**2, 4*d), 2*n)


def improvements(d):
    return [n for n in range(6*d-4, 9*d-3, 2)
            if n*d % 3 == 0 and threshold_passes(n, d)]


def stable_matching(left, eligible, key):
    choices = {u: deque(sorted((e for e in eligible if e[0] == u),
                               key=key.__getitem__, reverse=True)) for u in left}
    free = deque(u for u in left if choices[u])
    at_right = {}
    while free:
        u = free.popleft()
        if not choices[u]:
            continue
        e = choices[u].popleft()
        v = e[1]
        old = at_right.get(v)
        if old is None or key[e] < key[old]:
            at_right[v] = e
            if old is not None:
                free.append(old[0])
        else:
            free.append(u)
    return set(at_right.values())


def list_color(left, key, lists, t):
    """Implement Galvin's kernel argument using a stable matching per color."""
    available = set(key)
    out = {}
    for c in range(t):
        eligible = {e for e in available if c in lists[e]}
        M = stable_matching(left, eligible, key)
        assert len({e[0] for e in M}) == len(M) == len({e[1] for e in M})
        a = {e[0]: e for e in M}
        b = {e[1]: e for e in M}
        for e in eligible-M:
            u, v = e
            assert ((u in a and key[a[u]] > key[e]) or
                    (v in b and key[b[v]] < key[e]))
        out.update((e, c) for e in M)
        available -= M
    assert not available
    return out


def certificate(s):
    n, d = 24*s, 3*s
    t, k = 3*d-2, d-2
    L = [tuple(sorted((x, (x+2*i-1) % n, (x+6*s+4*i) % n)))
         for i in range(1, s+1) for x in range(n)]
    P = set()
    at_v = [set() for _ in range(n)]
    for line in L:
        pairs = set(combinations(line, 2))
        assert len(pairs) == 3 and not P & pairs
        P |= pairs
        blocked = set.union(*(at_v[v] for v in line))
        assert len(blocked) <= 3*(d-1)
        c = next(c for c in range(t) if c not in blocked)
        for v in line:
            at_v[v].add(c)
    assert len(L) == n*s and all(len(cs) == d for cs in at_v)
    assert all(tuple(sorted((v, (v+1) % n))) in P for v in range(n))
    assert threshold_passes(n, d) and n < 9*d-3
    left = list(range(0, n, 2))
    bad = Counter(v for a, b in P if (a-b) % 2 for v in (a,b))
    assert set(bad.values()) == {4*s} and len(bad) == n
    shifts = [j for j in range(1, n, 2) if tuple(sorted((0, j))) not in P][:k]
    assert len(shifts) == k
    key = {(u, (u+j) % n): c for c, j in enumerate(shifts) for u in left}
    assert len(key) == n*k//2
    assert all(tuple(sorted(e)) not in P for e in key)
    assert all(len({e[0] for e in key if key[e] == c}) == n//2
               and len({e[1] for e in key if key[e] == c}) == n//2 for c in range(k))
    lists = {e: set(range(t)) - at_v[e[0]] - at_v[e[1]] for e in key}
    assert all(len(cs) >= k for cs in lists.values())
    out = list_color(left, key, lists, t)
    free_degree = [n-1-2*d]*n
    for (a,b), c in out.items():
        assert c not in at_v[a] and c not in at_v[b]
        at_v[a].add(c); at_v[b].add(c)
        free_degree[a]-=1; free_degree[b]-=1
    assert max(free_degree) == n-t-1
    print('cyclic certificate: n,d,t,k, triples, pairs colored, residual degree =',
          n,d,t,k,len(L),len(out),max(free_degree))


if __name__ == '__main__':
    for d in range(3, 31):
        a = improvements(d)
        if a:
            step = 2 if d % 3 == 0 else 6
            assert a == list(range(a[0],a[-1]+1,step))
            print('d=', d, 'improvement from', a[0], 'through', a[-1], 'step', step)
    assert not any(improvements(d) for d in range(3,10))
    assert improvements(10) == [84]
    for s in (6, 10):
        certificate(s)
