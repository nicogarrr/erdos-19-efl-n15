from itertools import combinations,permutations
S='3221111';V=range(7);P=list(combinations(V,2));S3=[[]]+[list(c) for c in combinations(V,3)];I=0
SY=[p for p in permutations(V) if p[0]==0 and p[3]==3 and all(S[a]==S[p[a]] for a in V)]
for t in S3:
 for p,q in combinations(P,2):
  if not any(0 in e for e in (p,q)) or set(p)<=set(t) or set(q)<=set(t):continue
  r=(tuple(t),p,q);imgs=[]
  for x in SY:
   f,g=sorted(tuple(sorted(x[i] for i in e)) for e in (p,q));imgs.append((tuple(sorted(x[i] for i in t)),f,g))
  if r!=min(imgs):continue
  print(I,S,bool(t)*1,*([sum(1<<a for a in t)] if t else []),sum(1<<a for a in p),sum(1<<a for a in q),len(SY));I+=1
