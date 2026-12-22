from itertools import product, permutations, combinations
from collections import Counter
P=list(permutations(range(3)))
S=set()
for grid in product(range(-1,3), repeat=9):
    if all(len([x for x in a if x>=0])==len({x for x in a if x>=0}) for a in (*[grid[i:i+3] for i in range(0,9,3)],*[grid[i::3] for i in range(3)])):
        S.add(frozenset((i//3,i%3,x) for i,x in enumerate(grid) if x>=0))
assert len(S)==11776
R=[]
while S:
    t=next(iter(S)); R.append(t)
    images={frozenset((a[x[i]],b[x[j]],c[x[k]]) for x in t) for (i,j,k) in P for a,b,c in product(P,repeat=3)}
    assert images <= S
    S.difference_update(images)
assert Counter(map(len,R))==dict(enumerate((1,1,2,5,8,9,7,4,1,1)))

def cpoly(n,E,maxe):
 if len(E)>sum(maxe):return {}
 d={ (0,)*n:1 }
 for i,j in E:
  out=Counter()
  for z,c in d.items():
   for v,s in ((i,-1),(j,1)):
    if c and z[v]<maxe[v]: out[z[:v]+(z[v]+1,)+z[v+1:]]+=s*c
  d={z:c for z,c in out.items() if c}
 return d

fail=Counter(); boosts=Counter()
for T in sorted(R,key=lambda x:(len(x),tuple(sorted(x)))):
 if not 4<=len(T)<=6:continue
 S=sorted(T); n=len(S)
 E=[(i,j) for i in range(n) for j in range(i+1,n) if any(a==b for a,b in zip(S[i],S[j]))]
 if cpoly(n,E,[2]*n):
  continue
 boost=[k for k in range(n) if cpoly(n,E,[3 if i==k else 2 for i in range(n)])]
 pasch=[tuple(X) for X in combinations(range(n),4) if all(x in E for x in combinations(X,2))]
 assert len(pasch)==1 and all(k in boost for k in pasch[0]), (S,boost,pasch)
 fail[n]+=1; boosts[n]+=len(boost)
assert fail=={4:1,5:2,6:1} and boosts=={4:4,5:8,6:4}
print('PASS: every orbit for 4<=T<=6 is AT-certified with lists 3, or with one any Pasch triple list at least 4')
