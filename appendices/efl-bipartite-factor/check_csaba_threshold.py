"""Replay for the Csaba bound. Supply the published companion check_bipartite_factor.py."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import isqrt

from check_bipartite_factor import exp_greater_than, list_color


def crossing_bound(n, d):
    # Smallest b >= 0 with sqrt(d ln(2n)) < b + 1/2.
    def above(b):
        return exp_greater_than(Fraction((2*b+1)**2, 4*d), 2*n)
    lo, hi = -1, 1
    while not above(hi):
        lo, hi = hi, 2*hi
    while hi-lo > 1:
        b = (lo+hi)//2
        if above(b):
            hi = b
        else:
            lo = b
    return d+hi


def certificate(s):
    n, d = 18*s, 3*s
    m, t, k = n//2, 3*d-2, d-2
    M = crossing_bound(n, d)
    assert m >= 2*M
    cap = (m-M+isqrt(m*(m-2*M)))//2
    q = 2*k-m+M
    assert cap >= k and (q <= 0 or 4*k*m >= (M+2*k)**2)
    assert n < 4*M+2*k

    P = set()
    old = [set() for _ in range(n)]
    for i in range(1, s+1):
        for x in range(n):
            line = tuple(sorted((x, (x+2*i-1) % n, (x+4*s+4*i) % n)))
            pairs = set(combinations(line, 2))
            assert len(pairs) == 3 and not pairs & P
            P |= pairs
            blocked = set.union(*(old[v] for v in line))
            assert len(blocked) <= t-1
            c = next(c for c in range(t) if c not in blocked)
            for v in line:
                old[v].add(c)
    assert len(P) == 3*n*s
    assert all(len(cs) == d for cs in old)
    assert all((v, v+1) in P for v in range(n-1))
    assert Counter(v for a,b in P if (b-a)%2 for v in (a,b)) == dict.fromkeys(range(n),4*s)
    left = range(0,n,2)
    shifts = [j for j in range(1,n,2) if (0,j) not in P][:k]
    assert len(shifts) == k
    key = {(u,(u+j)%n):i for i,j in enumerate(shifts) for u in left}
    assert len(key) == m*k
    assert all(tuple(sorted(e)) not in P for e in key)
    assert Counter(v for e in key for v in e) == dict.fromkeys(range(n),k)
    lists = {e:set(range(t))-old[e[0]]-old[e[1]] for e in key}
    assert all(len(cs) >= k for cs in lists.values())
    out = list_color(left,key,lists,t)
    assert out.keys() == key.keys()
    for (a,b),c in out.items():
        assert c not in old[a] and c not in old[b]
        old[a].add(c)
        old[b].add(c)
        P.add(tuple(sorted((a,b))))
    D = Counter(v for e in combinations(range(n),2) if e not in P for v in e)
    assert D == dict.fromkeys(range(n),n-t-1)
    print('s n d M k Csaba elementary_threshold triples factor_edges residual:',
          s,n,d,M,k,cap,4*M+2*k,n*s,len(out),n-t-1)


if __name__ == '__main__':
    certificate(9)
    certificate(20)
