from itertools import combinations,permutations
V=range(8);P=list(combinations(V,2));T=list(combinations(V,3));I={t:i for i,t in enumerate(T)};J={p:i for i,p in enumerate(P)};B=[sum(1<<J[p] for p in combinations(t,2)) for t in T]

def all_topologies():
 seen=set();perms=list(permutations(V))
 for k in range(4):
  for t in combinations(range(len(T)),k):
   if t in seen or any(B[a]&B[b] for a,b in combinations(t,2)):continue
   seen.update(tuple(sorted(I[tuple(sorted(s[i] for i in T[j]))] for j in t)) for s in perms)
   yield tuple(T[i] for i in t)

def domain():
 for j,t in enumerate(all_topologies()):
  owned=set(p for l in t for p in combinations(l,2));L=sorted(set(t)|(set(P)-owned))
  for pair in combinations([p for p in P if p not in owned],2):
   if set(pair[0])&set(pair[1]):continue
   yield dict(id=f'w{j}-'+''.join(str(i) for e in pair for i in e),pure=t,marked=pair,lines=L)
