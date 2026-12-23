#!/usr/bin/env python3
"""Independent arithmetic of lists in the two complete low columns."""
from itertools import product
count=0
for dx in range(7):
 X=set(range(dx))
 for dy in range(7):
  for c in range(max(0,dx+dy-6),min(dx,dy)+1):
   Y=set(range(c))|set(range(dx,dx+dy-c))
   for p in product(range(5),repeat=6):
    if any(p[a]==4 for a in X&Y):continue
    if sum(p[a] for a in X)>12 or sum(p[a] for a in Y)>12 or sum(p[a] for a in X&Y)>5:continue
    Lx=sorted(8-p[a] for a in X); Ly=sorted(8-p[a]-int(a in X) for a in Y)
    assert all(i<=g for i,g in enumerate(Lx,1)) and all(i<=g for i,g in enumerate(Ly,1))
    count+=1
assert any(i>g for i,g in enumerate([8-2-1]*6,1))
print(f'{count} profiles, all Hall bounds passed; negative all-p2 shared profile rejected')
