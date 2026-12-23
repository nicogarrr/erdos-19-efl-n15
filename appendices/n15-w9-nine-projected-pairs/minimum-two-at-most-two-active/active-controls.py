#!/usr/bin/env python3
"""Numerical controls for the local list comparison in addendum-active.md."""
from itertools import product

# An empty row may have up to three saturated columns removed. A remaining
# low column is protected by alpha and then delta<=2; highs have s>=3.
empty=0
for delta,s,b in product(range(4),range(2,6),range(7)):
    if s==2 and delta==3:
        continue
    eps=int(s==2)
    L=6+s+eps-delta
    assert L>=9-delta and L>=6-b
    empty+=1

# Targeted low y has s=2,b=4, with one remaining nonempty row.
# For Q=1 the singleton beta is already unavailable at its row.
target=0
for p in range(1,4):
    for Q in range(p,2*p+1):
        loss=0 if Q==1 else 1
        L=8-p-loss
        assert L>=9-p-Q and L>=1
        target+=1

assert 8-1-1 < 9-1-1
print(f'PASS: {empty} empty-row tuples and {target} targeted nonempty tuples; negative control without beta overlap fails as intended')
