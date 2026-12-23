from itertools import combinations
from collections import Counter
from wq5 import P,T,geometries
from whi678 import geom

def group_patterns(M,profile):
 k=sum(profile)
 for s in combinations(M,k):
  if profile==(3,) and len(set(sum(s,())))!=6:continue
  if profile==(2,) and len(set(sum(s,())))!=4:continue
  if profile==(2,1) and all(set(a)&set(b) for a,b in combinations(s,2)):continue
  yield sum(1<<x for x in set(sum(s,())))

def groups(data,threshold):
 for k, t in data:
  if k<=threshold:yield t

def subs(n):return [sum(1<<x for x in S) for S in combinations(range(8),n)]
BASE=255
profiles=[(),(1,),(1,1),(2,),(1,1,1),(2,1),(3,)]
S={v:subs(v) for v in range(4,8)}
Q= [*geometries(2),*geometries(3),*geometries(4),*geometries(5),*geom(6)]
counts=Counter();groups=Counter()
for prof in profiles:
 h=sum(prof);v=7-len(prof)
 for H in Q:
  q=len(H);p=11-h-q
  if not 0<=p<=6:continue
  owned={e for t in H for e in combinations(t,2)};M=[e for e in P if e not in owned];rich=sum(1<<w for w in {v for t in H for v in t})
  for mark in set(group_patterns(M,prof)):
   for C in (subs(2) if p==6 else subs(1)+subs(2)):
    W7=BASE&~(mark|C)
    for D in ([False,True] if prof and prof[0]>=2 else [False]):
     force7=(prof==(3,) and p==6 and not D)
     nr=v-1 if q>=3 else (4 if v==6 else 1)
     for J in S[v]:
      if (J&C).bit_count()==C.bit_count():continue
      if (W7&~J).bit_count()>(1 if D else 2):continue
      if (J&rich).bit_count()<nr:continue
      if force7 and not J&~rich:continue
      break
     else:raise Exception(('bad selector',prof,H,mark,C,D))
     counts[h]+=1;groups[(h,v,q)]+=1
print('selector states',sorted(counts.items()),'total',sum(counts.values()))
print('breakdown',sorted(groups.items()))
