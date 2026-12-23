from itertools import combinations as C, permutations as P
from collections import Counter
import pathlib
p=pathlib.Path('.worktmp/r2-acommon-dfalse')
V=range(7)
E=[sum(1<<v for v in x) for x in C(V,2)]
Q=(3,5) # 01,02
T=[sum(1<<v for v in x) for x in C(V,3) if 3 not in x and not any(set(y)<=set(x) for y in [(0,1),(0,2)])]
rows=[list(map(int,l.split())) for l in (p/'orbits.tsv').read_text().splitlines()]
assert len(rows)==11
covered=set();counts=Counter()
for i,row in enumerate(rows):
 j,n,weight,*B,e,f=row
 assert i==j and len(B)==n and (e,f)==Q and all(x in T for x in B)
 images=set()
 for perm in P(V):
  if perm[0]!=0 or perm[3]!=3 or {perm[1],perm[2]}!={1,2}:continue
  images.add(tuple(sorted(sum(1<<perm[v] for v in V if x>>v&1) for x in B)))
 assert len(images)==weight and covered.isdisjoint(images)
 covered.update(images)
for n in range(3):
 for B in C(T,n):
  if any((a&b).bit_count()>1 for a,b in C(B,2)):continue
  key=tuple(sorted(B));assert key in covered;covered.remove(key);counts[n]+=1
assert not covered
assert counts=={0:1,1:13,2:36}
print('PASS independent normalized fixed-Q A8 orbit check 11 reps; 50 labelled',dict(counts))
