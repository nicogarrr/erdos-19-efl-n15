#!/usr/bin/env python3
"""Arithmetic and elementary matching controls, independent of the proof."""
from itertools import combinations_with_replacement
from functools import lru_cache

profiles=[]
for D in combinations_with_replacement(range(4),9):
    if sum(D)==24: profiles.append(D)
assert profiles
assert all(sum(d%2 for d in D)>=6 for D in profiles)
print(f'{len(profiles)} numerical subcubic degree profiles sum to 24; none have 0 or 4 odd degrees')

for q in range(2,5):
    t=8-2*q
    m=12+t+q
    for a in (1,2):
        needed=max(0,m-15-(a-1))
        d=4-a
        assert needed<=d and 12-a>=2*d
        print(f't={t} q={q}, alpha blocks={a}: required fusions={needed}; degree lower bound={d}')

def matching_number(n,k):
    # K_{k,n-k}, with a direct exact branch calculation.
    adj=[sum(1<<j for j in range(n) if (i<k)!=(j<k)) for i in range(n)]
    @lru_cache(None)
    def search(S):
        if not S:return 0
        v=S&(-S); T=S^v; L=T&adj[v.bit_length()-1]
        ans=search(T)
        while L:
            w=L&(-L); L^=w
            ans=max(ans,1+search(T^w))
        return ans
    return search((1<<n)-1)

for n,k in ((11,3),(10,2)):
    assert matching_number(n,k)==k
    assert matching_number(n,k-1)==k-1
print('matching controls: sharp positive K_{k,n-k}; lowering degree by one fails the target')
