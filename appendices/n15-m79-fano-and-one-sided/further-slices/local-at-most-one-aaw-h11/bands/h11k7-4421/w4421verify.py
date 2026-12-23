from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
V=range(8)
U=((0,1),(2,3),(4,5),(6,7))
VV=[((0,3),(1,2),(4,7),(5,6)),((0,7),(1,2),(3,4),(5,6))]
Pairs=list(combinations(V,2));Tris=list(combinations(V,3));Rank={S:i for i,S in enumerate(Tris)}
Pa={x:set(combinations(x,2)) for x in Tris}
def move(t,p):return tuple(sorted(p[x] for x in t))
def expected():
 D=set()
 for tag,U2 in enumerate(VV):
  G=[p for p in permutations(V) if {move(e,p) for e in U}==set(U) and {move(e,p) for e in U2}==set(U2)]
  free=[e for e in Pairs if e not in U+U2]
  for J in combinations(free,3):
   for j in range(3):
    double=J[:j]+J[j+1:];single=J[j]
    if set(double[0])&set(double[1]):continue
    extra=double+(single,)
    orbit=lambda p:tuple(sorted(move(x,p) for x in double))+(move(single,p),)
    if extra!=min(orbit(p) for p in G):continue
    pre=set(U+U2+extra);potential=[x for x in Tris if not Pa[x]&pre]
    fun=[[1<<Rank[move(x,p)] for x in potential]+list(p) for p in G if orbit(p)==extra]
    pl=[Pa[x] for x in potential];cut=len(potential);e,f,z=[sum(1<<v for v in x) for x in extra]
    for q in range(3):
     for indices in combinations(range(cut),q):
      if len(set().union(*(pl[i] for i in indices)))!=3*q:continue
      trans=[(sum(m[j] for j in indices),m[cut:]) for m in fun]
      D.add((tag,min(x for x,_ in trans),q,8,e,f,z))
      if q<=1:
       for contact in V:
        x,c=min((x,p[contact]) for x,p in trans)
        D.add((tag,x,q,c,e,f,z))
 return D
def verify():
 want=expected();count=Counter()
 for L in Path('W4421.witness').read_text().splitlines():
  tag,t,q,w,e,f,z,hue_order,C,R=L.split();tag,t,q,w,e,f,z=map(int,(tag,t,q,w,e,f,z));want.remove((tag,t,q,w,e,f,z));extra=tuple(tuple(v for v in V if x>>v&1) for x in (e,f,z));assert all(len(x)==2 for x in extra);u,v,x,y=map(int,hue_order);assert u!=x and v!=y
  U2=VV[tag];assert not set(U[u])&set(U2[v]) and not set(U[x])&set(U2[y]);assert w not in U[u]+U2[v]
  assert not set(extra[0])&set(extra[1])
  retained=[e for i,e in enumerate(U) if i not in (u,x)]+[e for i,e in enumerate(U2) if i not in (v,y)];P=[e for i,e in enumerate(Tris) if t>>i&1];owned=set().union(*(Pa[x] for x in P));assert len(P)==q and len(owned)==3*q and not owned&set(U+U2+extra)
  lines=retained+list(extra)+P+[e for e in Pairs if e not in owned and e not in U+U2+extra];assert len(lines)==len(C);assert C[0]!=C[1] and C[2]!=C[3] and C[4]!=C[5]
  used=[set() for v in V];count_c=Counter(C[:7]);only_R=set();assert len(R)==8 and (w==8 or R[w]=='-')
  for e,c in zip(lines,C):
   assert c in '01234567'
   for v in e:assert c not in used[v];used[v].add(c)
  for v,c in enumerate(R):
   if c=='-':continue
   assert c in '01234567' and c not in used[v] and (w<8 or v not in extra[2]);count_c[c]+=1;only_R.add(c)
  assert max(count_c.values())<=4
  assert len(R)-R.count('-')==3 and len(count_c)>=7 and (only_R|{C[6]})!={C[6]}
  count[int(w<8),q]+=1
 assert not want
 print('W independent literal domain and incidence PASS',sum(count.values()),dict(sorted(count.items())))
if __name__=='__main__':verify()
