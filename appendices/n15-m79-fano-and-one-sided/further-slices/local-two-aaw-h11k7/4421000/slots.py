from itertools import combinations,permutations
from pysat.solvers import Cadical195
def slotcolours(ordinary,Ia,Iw,empties):
 Wrows=[[t for t in ordinary if t[0]==v] for v in range(7)]; pp=[[8*i+c+1 for c in range(8)] for i in range(len(Ia))];cl=list(pp)
 for a in pp:cl.extend((-x,-y) for x,y in combinations(a,2))
 for i,j in combinations(range(len(Ia)),2):
  if set(Ia[i])&set(Ia[j]):cl.extend((-x,-y) for x,y in zip(pp[i],pp[j]))
 cul=[t for t in Wrows if len(t)>1];seen=set()
 for perm in permutations(range(1,8)):
  labels=dict(zip(range(7,15),(0,*perm)));C=lambda p:(labels[p[0]]^labels[p[1]])-1
  marks=[[C(t[1:]) for t in row] for row in Wrows]
  if any(len(s)!=len(set(s)) for s in marks):continue
  ban=[set(s)|({7} if a in empties else set()) for a,s in enumerate(marks)];key=tuple(tuple(sorted(s)) for s in ban)
  if key in seen:continue
  seen.add(key)
  con=[-a[c] for a,l in zip(pp,Ia) for c in set().union(*(ban[v] for v in l))]
  with Cadical195(bootstrap_with=cl) as sol:
   if not sol.solve(assumptions=con):continue
   cs=[(i-1)%8 for i in sol.get_model() if 0<i<=8*len(Ia)]
  return {**dict(zip(Ia,cs)),**{t:C(t) for t in Iw},**{t:c for row,cc in zip(Wrows,marks) for t,c in zip(row,cc)}}
 return None

