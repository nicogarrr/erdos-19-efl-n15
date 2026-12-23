#!/usr/bin/env python3
"""Independent counts for <=6 long lines on 15 points.
Enumerate shared-point incidence collections by pair-mask disjointness.
Use orbit BFS under adjacent transpositions, then Burnside's lemma on
private-count additions. Does not solve or check any line colouring."""
from itertools import combinations, permutations
from math import factorial

expected = [(1, 1, 1), (1, 1, 13), (2, 2, 66), (9, 5, 282),
            (97, 16, 1425), (2625, 72, 10244), (185521, 592, 103093)]

print("n=0 labelledC=1 isoC=1 patterns=1")
grand_total = 1
for n in range(1, 7):
    pmask = {p: 1 << i for i, p in enumerate(combinations(range(n), 2))}
    subs = [(sum(1 << i for i in s), sum(pmask[p] for p in combinations(s, 2)))
            for k in range(2, n+1) for s in combinations(range(n), k)]
    coll = set()

    def gen(start, used, ls):
        key = tuple(sorted(ls))
        assert key not in coll
        coll.add(key)
        for j in range(start, len(subs)):
            b, p = subs[j]
            if not p & used:
                gen(j+1, used | p, ls+[b])

    gen(0, 0, [])
    allcount = len(coll)
    swaps = []
    for i in range(n-1):
        swaps.append([b ^ ((1<<i)|(1<<(i+1)))
                      if ((b>>i)^(b>>(i+1)))&1 else b
                      for b in range(1<<n)])
    perm_tables = []
    for pi in permutations(range(n)):
        tab = [sum(1<<pi[i] for i in range(n) if b>>i&1)
               for b in range(1<<n)]
        cycles = []
        saw = set()
        for i in range(n):
            if i in saw:
                continue
            j = i
            k = 0
            while j not in saw:
                saw.add(j)
                k += 1
                j = pi[j]
            cycles.append(k)
        perm_tables.append((tab, cycles))

    orbit_count = 0
    total = 0
    while coll:
        c = coll.pop()
        queue = [c]
        orbit_size = 1
        while queue:
            d = queue.pop()
            for sw in swaps:
                e = tuple(sorted(sw[b] for b in d))
                if e in coll:
                    coll.remove(e)
                    queue.append(e)
                    orbit_size += 1
        orbit_count += 1
        deg = [sum(b>>i&1 for b in c) for i in range(n)]
        rem = 15-len(c)-sum(max(0, 3-d) for d in deg)
        stab = 0
        fixed = 0
        for tab, cy in perm_tables:
            if tuple(sorted(tab[b] for b in c)) != c:
                continue
            stab += 1
            if rem < 0:
                continue
            # Fixed nonnegative additions constant on each cycle.
            # Coefficient of x^s in prod(1-x^k)^(-1), summed over s<=rem.
            dp = [0]*(rem+1)
            dp[0] = 1
            for k in cy:
                for s in range(k, rem+1):
                    dp[s] += dp[s-k]
            fixed += sum(dp)
        assert stab*orbit_size == factorial(n)
        assert fixed % stab == 0
        total += fixed//stab
    assert (allcount, orbit_count, total) == expected[n]
    grand_total += total
    print(f"n={n} labelledC={allcount} isoC={orbit_count} patterns={total}")
assert grand_total == 115124
print("PASS total patterns=115124; denominator only, not colouring")
