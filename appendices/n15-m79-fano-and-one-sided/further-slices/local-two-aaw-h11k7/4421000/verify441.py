from itertools import combinations
import json,sys
E=set(combinations(range(8),2))
def cross(X,Y):
 return {tuple(sorted((x,y))) for x,y in combinations(X|Y,2) if x in X and y in Y or x in Y and y in X}
M=[frozenset(S) for S in combinations(sorted(E),4) if len(set().union(*map(set,S)))==8]
X=frozenset(((0,1),(2,3),(4,5),(6,7)))
# Degree 2 and alternating; no common edge. Independent classification by connected sizes.
def components(F):
 def reach(v):
  S={v}
  while True:
   Z=S|{y for a,b in F for x,y in ((a,b),(b,a)) if x in S}
   if S==Z:return S
   S=Z
 todo=set(range(8)); sizes=[]
 while todo:
  R=reach(min(todo));sizes.append(len(R));todo-=R
 return tuple(sorted(sizes))
assert len(M)==105
Y=[frozenset(x) for x in (((1,2),(3,4),(5,6),(0,7)),((1,2),(0,3),(5,6),(4,7)))]
assert {components(X|y) for y in M if not X&y}=={(8,),(4,4)}
assert [components(X|y) for y in Y]==[(8,),(4,4)]
R=[json.loads(l) for l in open(sys.argv[1])];assert len(R)==128
for i,r in enumerate(R):
 z,rem=divmod(i,64);a,b=divmod(rem,8);assert (r['i'],r['orbit'],r['contacts'])==(i,z,[a,b]);
 H=lambda t:[(x,y) for x in X for y in Y[z] if not set(x)&set(y) and t not in x+y]
 n=sum(1 for (x,y) in H(a) for (u,v) in H(b) if x!=u and y!=v)
 t=tuple(map(tuple,r['marks']));assert ((t[0],t[1]) in H(a) and (t[2],t[3]) in H(b) and t[0]!=t[2] and t[1]!=t[3]);assert n==r['choices'] and n>0
print('PASS 128 contact cells, two alternating cycle types; minimum',min(r['choices'] for r in R))
