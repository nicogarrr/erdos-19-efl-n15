from collections import Counter
from itertools import combinations,permutations
from pathlib import Path
V=range(8);E=list(combinations(V,2));T=list(combinations(V,3));I={t:i for i,t in enumerate(T)};Q=((0,1),(2,3),(4,5),(6,7));TN={t:frozenset(combinations(t,2)) for t in T}
def move(t,p):return tuple(sorted(p[x] for x in t))
def mt(t,p):return tuple(sorted(move(e,p) for e in t))
def expect():
 D=set();F=[e for e in E if 0 not in e and e not in Q];MM=[t for t in combinations(F,3) if len({x for e in t for x in e})==6];G=[p for p in permutations(V) if p[0]==0 and mt(Q,p)==Q]
 for a in MM:
  if a!=min(mt(a,p) for p in G):continue
  H=[p for p in G if mt(a,p)==a]
  for b in MM:
   if set(a)&set(b) or b!=min(mt(b,p) for p in H):continue
   K=[p for p in H if mt(b,p)==b];mark=set(Q+a+b);allowed=[t for t in T if not TN[t]&mark]
   prefix=tuple(sum(1<<x for x in e) for e in a+b)
   for q in range(3):
    for x in combinations(allowed,q):
     if len(frozenset().union(*(TN[t] for t in x)))!=3*q:continue
     mm=min(sum(1<<I[move(t,p)] for t in x) for p in K);D.add((mm,)+prefix)
 return D
def inc(m):return tuple(v for v in V if m>>v&1)
D=expect();C0=Counter()
for line in Path('W433.witness').read_text().splitlines():
 *t,S,C,R=line.split();t=tuple(map(int,t));D.remove(t);m,*fb=t;F=tuple(map(inc,fb[:3]));G=tuple(map(inc,fb[3:]));x,y,z=map(int,S);assert x!=y and 0 not in Q[x] and not set(Q[y])&set(G[z]);P=[u for i,u in enumerate(T) if m>>i&1];o=frozenset().union(*(TN[u] for u in P));mark=set(Q+F+G);assert len(o)==3*len(P) and not o&mark
 L=[e for i,e in enumerate(Q) if i not in (x,y)]+list(F)+[e for i,e in enumerate(G) if i!=z]+P+[e for e in E if e not in mark and e not in o];assert len(C)==len(L) and len(set(C[:2]))==2 and len(set(C[2:5]))==3 and len(set(C[5:7]))==2
 U=[set() for i in V]
 for e,c in zip(L,C):
  assert c in '01234567'
  for i in e:assert c not in U[i];U[i].add(c)
 assert len(R)==8 and R[0]=='-' and R.count('-')==4;used=Counter(C[:7]);
 for i,c in enumerate(R):
  if c=='-':continue
  assert c in '01234567' and c not in U[i];used[c]+=1
 assert len(used)>=7 and max(used.values())<=4;C0[len(P)]+=1
assert not D
print('W433 independent PASS',sum(C0.values()),dict(sorted(C0.items())))
