from itertools import combinations,permutations
V=range(7);P=list(combinations(V,2));T=list(combinations(V,3));I={t:i for i,t in enumerate(T)};J={p:i for i,p in enumerate(P)};B=[sum(1<<J[p] for p in combinations(t,2)) for t in T];
S=[(0,*p) for p in permutations(range(1,7))];M=[tuple(I[tuple(sorted(s[i] for i in t))] for t in T) for s in S];E=[tuple(J[tuple(sorted(s[i] for i in p))] for p in P) for s in S];
n=0
for k in range(4):
 seen=set()
 for t in combinations(range(len(T)),k):
  if t in seen or any(B[a]&B[b] for a,b in combinations(t,2)):continue
  ts=[tuple(sorted(m[i] for i in t)) for m in M];seen.update(ts);aut=[e for z,e in zip(ts,E) if z==t];b=sum(B[i] for i in t);done=set()
  for a,c in combinations((i for i in range(len(P)) if not b>>i&1),2):
   if (a,c) in done:continue
   done.update(tuple(sorted((f[a],f[c]))) for f in aut)
   print(n,'2111111',k,*[sum(1<<v for v in T[i]) for i in t],sum(1<<v for v in P[a]),sum(1<<v for v in P[c]),len(aut));n+=1
