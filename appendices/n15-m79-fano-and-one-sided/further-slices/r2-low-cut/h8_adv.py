from search_h11k6 import *
from itertools import permutations

def pure(rng,T,p,q):
 out=list(T);D={e for t in out for e in combinations(t,2)}
 for r,n in ((A,p),(W,q)):
  ls=[u for u in combinations(r,3) if not any(e in D for e in combinations(u,2))];
  for i in range(n):
   if not ls:return None
   u=rng.choice(ls);out.append(u);ls=[t for t in ls if len(set(u)&set(t))<=1]
 return out

def h8_variants(T):
 H=[t for t in T if t[0]<7 and t[1]>=7];E=[t for t in T if t[1]<7 and t[2]>=7];Q=[t for t in T if t[0]>=7];P=[sum(t[0]==a for t in H) for a in A];pr=''.join(map(str,P)); assert pr in ('2221100','3211100','4111100')
 ww={e[2] for e in E}; pw=set(v for u in Q for v in u);ds={w:sum(w in t for t in H) for w in W}; b=sum(d>=2 for d in ds.values());assert b>=3
 directed=b==3 and all(w not in ww for w in W if ds[w]<=1)
 R1=[w for w in W if w not in ww and (not directed or ds[w]==1)];R2=[w for w in W if w not in ww and (w in pw)==(len(Q)>=2)];assert R1 and R2
 for e,f in (E,E[::-1]):
  if pr=='4111100':
   op=[t for t in H if t[0]==0 and not (ww&set(t))]
   DF=[((e,u),(f,v)) for u,v in permutations(op,2)]
  else:
   if pr=='2221100':rows=[a for a in range(3) if a not in e]
   elif all(0 in g for g in E):rows=[1] if 1 not in e else []
   else:rows=[0] if 0 not in e else []
   DF=[((e,u),(f,)) for u in H if u[0] in rows and e[2] not in u]
  for F in DF:
   for x,y in product(R1,R2):
    if x==y:continue
    yield F,((5,x),(6,y)),directed

def test(T,all_plans=False):
 ct=Counter()
 for F,R,directed in h8_variants(T):
  ok=matching(T,F,R);ct['tested']+=1
  if ok:ct['pass']+=1
  else:ct['negative']+=1
  if ok and not all_plans:return True,ct
 return bool(ct['pass']),ct

if __name__=='__main__':
 rng=random.Random(997);P=['2221100','3211100','4111100'];ct=Counter();seen=set()
 for i in range(int(sys.argv[1])):
  p=i%4;q=3-p;s=P[(i//4)%3]
  while True:
   g=gen(rng,tuple(map(int,s)));a=pure(rng,g,p,q)
   if a is not None:break
  ok,c=test(a,all_plans=i<800 or i%20==9);k=(s,p,int(ok),int(bool(c['negative'])));ct[k]+=1
  if (not ok or c['negative']) and k not in seen:
   seen.add(k); print(json.dumps(dict(id=f'h8k3-adverse-{i}',triples=a,stats=dict(c))),flush=True)
 print(sorted(ct.items()),file=sys.stderr)
