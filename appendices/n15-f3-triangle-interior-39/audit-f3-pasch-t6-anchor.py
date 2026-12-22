from itertools import product, permutations, combinations
from collections import Counter
P=list(permutations(range(3)))
# In each group 0 and 1 occur in the Pasch, and 2 does not.
T0=[{a,3+b,6+c} for a,b,c in [(0,0,0),(0,1,1),(1,0,1),(1,1,0)]]
G=((0,3,6),(0,6,3),(3,6,0))

def certificate(forbidden):
 for perms in product(P,repeat=3):
  used={(j+i,k+p[i]) for (j,k,a),p in zip(G,perms) for i in range(3) if ((j+i),a) not in forbidden and ((k+p[i]),a) not in forbidden}
  R={e:6-D[e[0]]-D[e[1]] for e in E if e not in used}
  R.update({(v,9+v//3):6-D[v] for v in range(9)})
  while R:
   S=Counter(x for e in R for x in e)
   dele=[e for e,l in R.items() if l>=S[e[0]]+S[e[1]]-1]
   if not dele:break
   for e in dele:del R[e]
  if not R:return perms
 return None

extras=[set(p) for p in product(range(3),range(3,6),range(6,9)) if all(len(set(p)&s)<2 for s in T0)]
count=0
for t,u in combinations(extras,2):
 if len(t&u)>1: continue
 count+=1
 T=T0+[t,u]
 D=[sum(v in q for q in T) for v in range(9)]
 E=[(j+i,k+l) for j,k,_ in G for i,l in product(range(3),repeat=2) if not any({j+i,k+l}<=s for s in T)]
 for v in set.union(*T0):
  for a in range(0,9,3):
   if a==v//3*3:continue
   assert certificate({(v,a)}),(t,u,v,a)
   for w in (2,5,8):
    if w//3 in (a//3,v//3):continue
    assert certificate({(v,a),(w,a)}),(t,u,v,w,a)
assert count==12
print('PASS: all Pasch plus two triples, 12×24 anchoring restrictions')
