from itertools import combinations,product,permutations
from pathlib import Path
from collections import Counter
from pysat.solvers import Cadical195
import json,sys
from helpers import mc,deg
from literal import lines,verify,solve
A=set(range(7));W=set(range(7,15));U={3,4,5,6};P=list(combinations(sorted(W),2));ind={p:i for i,p in enumerate(P)};F=set()
for x in permutations(range(1,8)):
 l=(0,*x);d={};F.add(tuple(d.setdefault(l[u-7]^l[v-7],len(d)) for u,v in P))
F=sorted(F);assert len(F)==30

def matching(G,ar,wr,aa):
 lists={a:sorted(w for b,w in G if a==b) for a in aa};aa=sorted(aa,key=lambda a:(a not in ar,len(lists[a]),a))
 def dfs(j,taken,need,out):
  if len(need)>len(aa)-j:return None
  if j==len(aa):return out if not need else None
  a=aa[j]
  if a not in ar and (m:=dfs(j+1,taken,need,out)) is not None:return m
  for b in lists[a]:
   if b not in taken and (m:=dfs(j+1,taken|{b},need-{b},out+[(a,b)])) is not None:return m
  return None
 return dfs(0,set(),set(wr),[])

def assembly(rec):
 T=[tuple(t) for t in rec['triples']];L=lines(T);E=[t for t in T if len(set(t)&A)==2];H=[t for t in T if len(set(t)&A)==1];At=[t for t in T if set(t)<=A];Wt=[t for t in T if set(t)<=W];assert len(E)==2 and len(H)==10 and len(At)+len(Wt)==1
 rows=[[t for t in H if t[0]==a] for a in range(3)];assert sorted(map(len,rows),reverse=True) in ([4,4,2],[4,3,3]);EI=Counter(a for e in E for a in e[:2]);quad=len(rows[1])==4
 G={p for p in L if len(p)==2 and p[0] in A and p[1] in W};AC=sorted([p for p in L if set(p)<=A]);Wcore=[p for p in L if len(p)==2 and set(p)<=W]
 opt=[]
 if quad:opts=[((0,1),(0,1))]
 elif any(EI[a] for a in (1,2)):
  opts=[]
  for retained in [i for i in (1,2) if EI[i]]:
   j=3-retained
   for s in range(2):
    if j not in E[s][:2]:opts += [((0,), (0,j))] if s==1 else [((0,j),(0,))]
 else:opts=[((0,1),(0,2)),((0,2),(0,1))]
 for poss in opts:
  O=[[m for m in product(*(rows[a] for a in ids)) if len(set(v for t in (E[s],*m) for v in t))==3*(1+len(m))] for s,ids in enumerate(poss)]
  for f,g in product(*O):
   if set(f)&set(g):continue
   opt=[f,g];break
  if opt:break
 if not opt:
  assert not quad and not any(EI[a] for a in (1,2));return solve(rec)
 if len(opt[0])>len(opt[1]):E.reverse();opt.reverse()
 S=[(e,*m) for e,m in zip(E,opt)];ban=[set(v for l in s for v in l) for s in S];H0=sorted(set(H)-set(opt[0])-set(opt[1]));quad9=next(t for t in opt[1] if t[0]==0);W6={w for w in W if deg(G)[w]==6};assert len(W6)<=2
 e8=matching({t for t in G if not set(t)&ban[0]},U-ban[0],W6&set(quad9),A-ban[0]);assert e8 is not None;G0=G-set(e8)
 e9=matching({t for t in G0 if not set(t)&ban[1]},U-ban[1],{w for w in W if deg(G0)[w]==6},A-ban[1]);assert e9 is not None;G1=G0-set(e9)
 z=next((a for a in sorted(U) if EI[a]==1),None)
 if z is None:z=next(a for a in sorted(U) if EI[a]==2)
 m=next((t,w) for j in range(2) if EI[z]==2 or z not in E[j][:2] for t in opt[j] for w in t[1:] if (z,w) in G1);RC=(z,m[1]);G1.remove(RC)
 freeW=W-set(v for t in Wt for v in t);R=matching({t for t in G1 if t[1] in freeW},U-{z},set(),U-{z});assert R is not None;G1-=set(R);assert max(deg(G1).values(),default=0)<=5
 slots=[[t for t in H0 if t[0]==a] for a in range(3)];tables=[[8*j+c+1 for c in range(8)] for j in range(len(AC))];cl=list(tables)
 for t in tables:cl.extend((-x,-y) for x,y in combinations(t,2))
 for i,j in combinations(range(len(AC)),2):
  if set(AC[i])&set(AC[j]):cl.extend((-x,-y) for x,y in zip(tables[i],tables[j]))
 for f in F:
  hue=lambda t:f[ind[t[-2:]]]
  if any(len(set(map(hue,s)))!=len(s) for s in slots):continue
  banned=[set() for _ in A]
  for a,w in R:banned[a].add(7)
  banned[z].add(hue(m[0]));
  for a,w,v in H0:banned[a].add(hue((w,v)))
  cp=[-tables[k][h] for k,t in enumerate(AC) for h in set().union(*(banned[a] for a in t))]
  with Cadical195(bootstrap_with=cl) as sol:
   assert sol.solve(assumptions=cp);C={AC[(i-1)//8]:(i-1)%8 for i in sol.get_model() if i>0}
  C.update({t:hue(t) for t in [*Wcore,*H0]});C.update({t:7 for t in [*Wt,*R]});C[RC]=hue(m[0]);C.update({t:8 for t in [*S[0],*e8]});C.update({t:9 for t in [*S[1],*e9]});G1=sorted(G1);C.update(zip(G1,[10+x for x in mc(G1,5)]));w=dict(id=rec['id'],colours=[C[t] for t in L],foreign=RC,local_branch='quad' if quad else 'one-extra' if len(S[0])+len(S[1])==5 else 'two-extra');verify(rec,w);return w
 raise AssertionError('no ordinary factorization')
if __name__=='__main__':
 for l in Path(sys.argv[1]).read_text().splitlines():print(json.dumps(assembly(json.loads(l)),separators=(',',':')))
