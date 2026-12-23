from itertools import combinations,permutations
import sys
V=range(7);P=list(combinations(V,2));T=list(combinations(V,3));J={e:i for i,e in enumerate(P)};K={e:i for i,e in enumerate(T)};B=[sum(1<<J[e] for e in combinations(t,2)) for t in T];F=[sum(1<<v for v in t) for t in T];G=[sum(1<<v for v in t) for t in P];S=[p for p in permutations(V) if all(sys.argv[1][v]==sys.argv[1][p[v]] for v in V)];U=[tuple(K[tuple(sorted(p[v] for v in t))] for t in T) for p in S];Q=[tuple(J[tuple(sorted(p[v] for v in t))] for t in P) for p in S];OK=[sum(1<<j for j,b in enumerate(B) if i<j and not b&B[i]) for i in range(len(T))]

def gen(n,R,M):
 if len(R)==n:yield R;return
 while M.bit_count()>=n-len(R):
  b=M&-M;M-=b;i=b.bit_length()-1;yield from gen(n,R+(i,),M&OK[i])

id=0
profile=sys.argv[1];mn=int(sys.argv[2]);mx=int(sys.argv[3]);mode=sys.argv[4] if len(sys.argv)>4 else 'any'
for n in range(mn,mx+1):
 seen=set()
 for H in gen(n,(),(1<<len(T))-1):
  if H in seen:continue
  hs=[tuple(sorted(p[i] for i in H)) for p in U];seen.update(hs);aut=[q for h,q in zip(hs,Q) if h==H];used=sum(B[i] for i in H);done=set()
  for i,j in combinations((k for k in range(len(P)) if not used>>k&1),2):
   if (i,j) in done:continue
   if mode=='common' and not (G[i]&G[j]&1):continue
   if mode=='anyexcept' and not ((G[i]|G[j])&1):continue
   if mode=='supported' and not ((G[i]|G[j])&1 or any(F[k]&1 for k in H)):continue
   done.update(tuple(sorted((q[i],q[j]))) for q in aut)
   print(id,profile,n,*(F[i0] for i0 in H),G[i],G[j],len(aut));id+=1
