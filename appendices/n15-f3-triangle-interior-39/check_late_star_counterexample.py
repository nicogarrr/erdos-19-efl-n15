# Exact witness. Points 0..8 private, 9..11 intersections, 12,13,14 exterior.
from itertools import combinations
A,B,C=12,13,14
L=[]
for i in range(3):
 L.append((tuple(v for v in range(9) if v%3==i)+tuple(9+j for j in range(3) if i!=j),12+i))
for u,v in combinations(range(9),2):
 if u%3!=v%3: L.append(((u,v),(u+v)%9))
for v in range(9):
 L.extend([((v,9+v%3),2*v%9),((v,A),(2*v+3)%9),((v,B),13 if v==6 else (2*v+6)%9)])
L.extend([((A,B),9),((A,C),10),((B,C),11),((A,9),12),((A,10),13),((A,11),11),((B,9),10),((B,10),0),((B,11),14)])
seen=[set() for i in range(15)]; covered=set()
for line,color in L:
 for pair in combinations(sorted(line),2):
  assert pair not in covered; covered.add(pair)
 for v in line:
  assert color not in seen[v], (v,line,color); seen[v].add(color)
remaining=set(combinations(range(15),2))-covered
assert remaining=={(v,C) for v in range(12)}
union=set().union(*(set(range(15))-seen[C]-seen[v] for v in range(9)))
assert union=={0,9,12,13,14}
print('proper prep, 12 late pairs; 9 private leaves with union',sorted(union))
