from itertools import combinations,product
import json,random,sys
from collections import Counter
A=range(7); W=range(7,15); V=range(15)
def matching(T,F,R):
 G=[[True]*15 for _ in V]
 for t in [*T,*R]:
  for a,w in combinations(t,2):G[a][w]=G[w][a]=False
 z=[set().union(*map(set,X)) for X in F]
 E=[(a,w) for a in A for w in W if G[a][w]]
 D=[-5]*15
 for a,w in E:D[a]+=1;D[w]+=1
 if any(D[v]>sum(v not in R for R in z) for v in V):return False
 op=[[] for _ in V]
 for a,w in E:
  for j in (0,1):
   if a not in z[j] and w not in z[j]:op[a].append((j,a,w));op[w].append((j,a,w))
 all_m=(0,0)
 def search(used=(0,0),taken=frozenset()):
  best=None
  for v in V:
   if D[v]<=0:continue
   cand=[(i,a,w) for i,a,w in op[v] if not (used[i]&((1<<a)|(1<<w))) and (a,w) not in taken]
   if len(cand)<D[v] or len({i for i,a,w in cand})<D[v]:return False
   if best is None or len(cand)<len(best):best=cand
  if best is None:return True
  for i,a,w in best:
   U=list(used);U[i]|=(1<<a)|(1<<w);D[a]-=1;D[w]-=1
   ok=search(U,taken|{(a,w)});D[a]+=1;D[w]+=1
   if ok:return True
  return False
 return search()
def solve(T):
 exc=[t for t in T if t[1]<7]; H=[t for t in T if t[1]>=7]; P=[sum(t[0]==a for t in H) for a in A]; ex=[sum(a in t for t in exc) for a in A]; assert P==sorted(P,reverse=True) and len(exc)==2 and len(H)==11
 rs=[(r,s) for r,s in product(*[[(a,w) for w in W if not any(a in t and w in t for t in exc)] for a in (5,6)]) if r[1]!=s[1]]
 o=[]
 for e in exc:
  cand=[t for t in H if t[0] not in e and P[t[0]]>=2 and e[2] not in t];o.append([(t,) for t in cand]+[(t,u) for t,u in combinations(cand,2) if not set(t)&set(u)])
 ct=Counter()
 for F in product(*o):
  if len(F[0])+len(F[1])<3 or set(F[0])&set(F[1]):continue
  pr=[(1 if not P[a] else P[a]-sum(t[0]==a for X in F for t in X)) for a in A]; prof=''.join(map(str,sorted(pr,reverse=True)))
  if not all(1<=pr[a]<=2+ex[a] for a in A):continue
  if prof not in ('2221111','3211111','2211111','3111111'):continue
  ct['plans']+=1
  for R in rs:
   ct['reservations']+=1
   if matching(T,tuple((e,*f) for e,f in zip(exc,F)),R):return True,dict(ct)
 return False,dict(ct)
def gen(rng,profile):
 while True:
  E=[]; H=[]; support=rng.choices((8,7,6,5),(49,25,20,6))[0]; poolw=rng.sample(list(W),support)
  cand=list(combinations(A,2));q=rng.choices(('a','w','d'),(1,1,1))[0]; a,b=rng.choice(cand); cd=[(c,d) for c,d in cand if (a,b)!=(c,d) and bool({a,b}&{c,d})==(q=='a')]; c,d=rng.choice(cd); w=rng.choice(poolw); z=w if q=='w' else rng.choice([v for v in poolw if v!=w]); E=[(a,b,w),(c,d,z)];
  if any(profile[v]==4 for e in E for v in e[:2]):continue
  Wpairs=set();
  for a,p in enumerate(profile):
   used={w for t in E if a in t[:2] for w in t[2:]};
   for i in range(p):
    choices=[z for z in combinations(sorted(set(poolw)-used),2) if z not in Wpairs];
    if not choices:break
    s,t=rng.choice(choices);H.append((a,s,t));Wpairs.add((s,t));used|={s,t};
  if len(H)==sum(profile):return H+E
if __name__=='__main__':
 rng=random.Random(17); misses=Counter(); occ=set();lim=int(sys.argv[1]); cases=['4321100','4222100','3322100','3222200']
 for i in range(lim):
  p=cases[i%len(cases)];T=gen(rng,tuple(map(int,p)));ok,ct=solve(T)
  if not ok:
   misses[p]+=1; sig=(p,bool(ct.get('plans')))
   if sig not in occ or lim<1000:
    occ.add(sig);print(json.dumps(dict(id=f'neg-{p}-{i}',triples=T,checks=ct)),flush=True)
 print(dict(misses),file=sys.stderr)
