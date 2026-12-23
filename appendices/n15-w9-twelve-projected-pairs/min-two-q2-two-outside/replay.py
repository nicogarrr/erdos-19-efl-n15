from itertools import combinations,permutations
from compat import check_compat
Q=((0,1,2,3),(0,4,5,6)); V=set(range(9)); E=frozenset(combinations(range(9),2)); U={1,2,3}; W={4,5,6}; S={7,8}
def pairs(t):return frozenset(combinations(t,2))
def verify(T):
 seen=set(F0)
 for t in T:
  F=pairs(t)
  if F&seen:return False
  seen.update(F)
 return len(seen)==24
F0=pairs(Q[0])|pairs(Q[1]); T=tuple(sorted(tuple(sorted((u,v,s))) for u in U for v in W for s in S))
G=[]
for u in permutations(sorted(U)):
 for w in permutations(sorted(W)):
  for s in permutations(sorted(S)):
   G.extend(((0,)+u+w+s,(0,)+w+u+s))
raw=set()
for ts in combinations(T,4):
 L=E-F0-frozenset().union(*(pairs(t) for t in ts))
 if len(L)!=12:continue
 assert (sum(7 in t for t in ts),sum(8 in t for t in ts)) in {(0,4),(2,2),(4,0),(1,3),(3,1)}
 a={v:sum(v in t for t in ts) for v in V}
 if a[7]==a[8]==2 and all(a[v]>0 for v in U|W):
  assert verify(ts); raw.add(ts)
orig=len(raw); witness=min(raw); orbit_count=roots=0
while raw:
 ts=min(raw); orb={tuple(sorted(tuple(sorted(g[v] for v in t)) for t in ts)) for g in G};assert orb<=raw;raw-=orb
 L=E-F0-frozenset().union(*(pairs(t) for t in ts)); n,f,ex=check_compat(L,2)
 assert n and not f,ex
 orbit_count+=1;roots+=n
 print('orbit',ts,'size',len(orb),'partitions',n)
assert not raw and (orig,orbit_count,roots)==(108,2,117364)
print('total',orig,orbit_count,roots)
assert verify(witness) and not verify(witness[:-1]) and not verify(witness+(witness[0],))
star=frozenset((0,i) for i in range(1,9))
n,f,_=check_compat(star,2)
assert n and f==n
print('controls: actual coverage accepted, omissions/duplicates rejected, star-heavy leave fails required fusions')
