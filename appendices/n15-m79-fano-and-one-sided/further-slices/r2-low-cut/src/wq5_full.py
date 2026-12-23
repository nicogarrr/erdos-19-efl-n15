import json,sys
from collections import Counter
from itertools import combinations,permutations
P=tuple(combinations(range(8),2));T=tuple(combinations(range(8),3));J={t:i for i,t in enumerate(P)};K={t:i for i,t in enumerate(T)};B=[sum(1<<J[p] for p in combinations(t,2)) for t in T]

def geometries(m):
 seen=set();perms=list(permutations(range(8)))
 labeled=0
 for H in combinations(range(len(T)),m):
  if H in seen or any(B[u]&B[v] for u,v in combinations(H,2)):continue
  orbit={tuple(sorted(K[tuple(sorted(s[i] for i in T[j]))] for j in H)) for s in perms};labeled+=len(orbit);seen.update(orbit);yield tuple(T[i] for i in H)
 print(f'labeled q{m} {labeled}',file=sys.stderr)

def domain(H):
 used={p for t in H for p in combinations(t,2)};free=tuple(t for t in P if t not in used);L=sorted(set(free)|set(H));I={t:i for i,t in enumerate(L)};ST={I[t]:set(t) for t in free};free=tuple(sorted(ST))
 def gen():
  for S in combinations(free,5):
   for r in combinations(S,3):
    if len(ST[r[0]]|ST[r[1]]|ST[r[2]])!=6:continue
    d=tuple(v for v in S if v not in r)
    if ST[d[0]]&ST[d[1]]:continue
    yield (*combinations(r,2),d)
 return L,gen()

def test(H,bank,sat):
 L,D=domain(H);bank=list(bank);C={g:0 for g in combinations(range(len(L)),2)}
 def add(f,k):
  assert len(f)==len(L) and all(0<=c<8 for c in f) and len({(v,c) for t,c in zip(L,f) for v in t})==sum(map(len,L))
  for i,j in C:
   if f[i]!=f[j]:C[i,j]|=1<<k
 for k,f in enumerate(bank):add(f,k)
 n=0
 for g in D:
  n+=1
  if C[g[0]]&C[g[1]]&C[g[2]]&C[g[3]]:continue
  if not sat:raise ValueError(('miss',H,g))
  f=sat(L,g)
  if f is None:raise ValueError(('UNSAT',H,g))
  assert all(f[i]!=f[j] for i,j in g);add(f,len(bank));bank.append(f)
 return n,bank

def cyclic(H):
 t,u=H;a=next(iter(set(t)&set(u)));b,c=sorted(set(t)-{a});e,f=sorted(set(u)-{a});L,D=domain(H);bank=[];P0=tuple(t for t in L if len(t)==2);g0=tuple(D);seen=set();C={g:0 for g in combinations(range(len(L)),2)}
 for s in permutations(range(8)):
  def col(v,w):
   v,w=s[v],s[w];return w if v==7 else v if w==7 else 4*(v+w)%7
  hue=col(e,f)
  if hue not in {col(a,b),col(a,c)}:continue
  row=tuple(col(*z) if len(z)==2 else 7 if z==t else hue for z in L)
  if row in seen:continue
  seen.add(row);bank.append(row);k=len(bank)-1
  for i,j in C:
   if row[i]!=row[j]:C[i,j]|=1<<k
 bad=[g for g in g0 if not (C[g[0]]&C[g[1]]&C[g[2]]&C[g[3]])]
 if bad:raise ValueError(('cyclic misses',len(bad),H,[tuple(tuple(L[i] for i in x) for x in g) for g in bad[:10]]))
 n,_=test(H,bank,False)
 from whi import run
 _,extra=run(H,bank,None)
 return n,len(bank),dict(extra)

if __name__=='__main__':
 mode=sys.argv[1]
 if mode=='produce':
  from wstress import search_colors
  for H in geometries(5):
   n,bank=test(H,[],search_colors);print(json.dumps(dict(pure=H,bank=bank,checked=n),separators=(',',':')),flush=True)
 else:
  allrows={tuple(map(tuple,d['pure'])):d for fn in sys.argv[2:] for d in map(json.loads,open(fn))};n=0;s=0
  for q in range(6):
   for H in geometries(q):
    d=allrows.pop(H);k,_=test(H,d['bank'],False);assert k==d['checked'];print(q,H,k,len(d['bank']));n+=k;s+=len(d['bank'])
    if q==2 and set(H[0])&set(H[1]):print('cyclic constrained:',cyclic(H))
  assert not allrows;print('total',n,s)
