from itertools import combinations,permutations
from collections import Counter
V=range(8)
Q=((0,1),(2,3),(4,5),(6,7));E=list(combinations(V,2));T=list(combinations(V,3));EI={e:i for i,e in enumerate(E)};TI={t:i for i,t in enumerate(T)};Te=[sum(1<<EI[e] for e in combinations(t,2)) for t in T]
def img(t,p):return tuple(sorted(p[v] for v in t))
def timg(t,p):return tuple(sorted(img(e,p) for e in t))
G=[p for p in permutations(V) if p[0]==0 and timg(Q,p)==Q]
assert len(G)==48
F=[e for e in E if 0 not in e and e not in Q];MM=[t for t in combinations(F,3) if len(set().union(*(set(e) for e in t)))==6]
def domain():
 for A in MM:
  if A!=min(timg(A,p) for p in G):continue
  G1=[p for p in G if timg(A,p)==A]
  for B in MM:
   if set(A)&set(B) or B!=min(timg(B,p) for p in G1):continue
   G2=[p for p in G1 if timg(B,p)==B];U=[1<<i for i,e in enumerate(T) if not set(combinations(e,2))&set(Q+A+B)]
   ids=[i for i in range(len(T)) if 1<<i in U];P=[0]+U+[1<<i|1<<j for i,j in combinations(ids,2) if not Te[i]&Te[j]]
   maps=[[1<<TI[img(t,p)] for t in T] for p in G2];M=list(map(lambda e:sum(1<<v for v in e),A+B))
   for p in P:
    if p==min(sum(m[i] for i in ids if p>>i&1) for m in maps):yield p,*M
if __name__=='__main__':
 D=list(domain());open('W433.domain','w').writelines(' '.join(map(str,x))+'\n' for x in D);print('W433 domain',len(D),Counter(x[0].bit_count() for x in D))
