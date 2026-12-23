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

U={4,5,6}

def assembly(rec):
 T=[tuple(t) for t in rec['triples']];L=lines(T);E=[t for t in T if len(set(t)&A)==2];H=[t for t in T if len(set(t)&A)==1];At=[t for t in T if set(t)<=A];Wt=[t for t in T if set(t)<=W];assert len(E)==2 and len(H)==10 and len(At)+len(Wt)==1
 rows=[[t for t in H if t[0]==a] for a in range(4)];p=tuple(map(len,rows));EI=Counter(a for e in E for a in e[:2]);quad=p[0]==4
 G={l for l in L if len(l)==2 and l[0] in A and l[1] in W};AC=sorted([l for l in L if set(l)<=A]);Wcore=[l for l in L if len(l)==2 and set(l)<=W];free=W-set(v for t in Wt for v in t);opts=[];sing=[a for a in range(4) if p[a]==1 and not EI[a]]
 if p==(4,4,1,1):opts=[((0,1),(0,1))]
 if p==(4,3,2,1):
  j=1 if EI[1]<2 else 2
  opts=[((0,), (0,j)),((0,j),(0,))]
 if p==(4,2,2,2):opts=[((0,),(0,))]
 if p==(3,3,2,2):
  for x,y in product(range(4),repeat=2):
   if x!=y:
    q=[(n-(a==x)-(a==y) if n else 1) for a,n in enumerate((*p,0,0,0))]
    if all(s<=2+EI[a] for a,s in enumerate(q)) and sorted(q,reverse=True) in ([2,2,2,2,1,1,1],[3,2,2,1,1,1,1]):opts.append(((x,),(y,)))
 if p==(3,3,3,1):
  if any(EI[a] for a in range(3)):
   for a,b in permutations(range(3),2):
    if EI[3-a-b]:opts.append(((a,),(b,)))
  else:
   for a in range(3):
    b,c=sorted(set(range(3))-{a});opts.extend([((a,),(b,c)),((b,c),(a,))])
 found=None
 for z in opts:
  O=[[m for m in product(*(rows[a] for a in ids)) if len(set(v for t in (E[s],*m) for v in t))==3*(1+len(m))] for s,ids in enumerate(z)]
  found=next(((f,g) for f,g in product(*O) if not set(f)&set(g)),None)
  if found:break
 if not found:
  assert p==(3,3,3,1) and not any(EI[a] for a in range(3));return solve(rec)
 lift=list(found)
 if (quad and len(lift[0])>len(lift[1])) or (not quad and len(lift[1])>len(lift[0])) or (p==(4,4,1,1) and len(sing)==1 and len(U-set(E[0]))>len(U-set(E[1]))):E.reverse();lift.reverse()
 S=[(e,*m) for e,m in zip(E,lift)];ban=[set(v for t in x for v in t) for x in S];H0=sorted(set(H)-set(lift[0])-set(lift[1]));target=None
 if quad:
  if len(sing)==2:extra=([sing[0]],[sing[1]])
  else:extra=(sing,[])
  G1=G
  for j in range(2):
   T1={v for v in W if deg(G1)[v]==6 and (j==1 or v in ban[1])};m=matching({t for t in G1 if not set(t)&ban[j]},set(extra[j])|(U-ban[j]),T1,A-ban[j]);assert m is not None
   if j==0:Ms=[m]
   else:Ms.append(m)
   G1=G1-set(m)
  R=matching({t for t in G1 if t[1] in free},U,set(),U);assert R is not None;G1-=set(R)
 else:
  low={w for w in W if deg(G)[w]>=6};R0=[]
  if len(low)==4:
   target=min(low&free);a=min(a for a in U if (a,target) in G);R0=[(a,target)]
  R=matching({t for t in G if t[1] in free and t[1]!=target},U-{a for a,w in R0},set(),U-{a for a,w in R0});assert R is not None;R+=R0;G1=G-set(R)
  Ms=[]
  for j in range(2):
   ds=deg(G1);req={v for v in A|W if ds[v]>=7 or (ds[v]==6 and (j==1 or v in ban[1]))};assert not req&ban[j]
   m=matching({t for t in G1 if not set(t)&ban[j]},req&A,req&W,A-ban[j]);assert m is not None;Ms.append(m);G1-=set(m)
 assert max(deg(G1).values(),default=0)<=5
 slots=[[t for t in H0 if t[0]==a] for a in range(4)];tables=[[8*j+c+1 for c in range(8)] for j in range(len(AC))];cl=list(tables)
 for t in tables:cl.extend((-x,-y) for x,y in combinations(t,2))
 for j,k in combinations(range(len(AC)),2):
  if set(AC[j])&set(AC[k]):cl.extend((-x,-y) for x,y in zip(tables[j],tables[k]))
 for f in F:
  hue=lambda t:f[ind[t[-2:]]]
  if any(len(set(map(hue,s)))!=len(s) for s in slots):continue
  if sorted(map(len,slots),reverse=True)==[2,2,2,2] and max(Counter(map(hue,H0)).values())>3:continue
  banned=[set(map(hue,s)) for s in slots]+[{7} for _ in U];cp=[-tables[k][h] for k,t in enumerate(AC) for h in set().union(*(banned[a] for a in t))]
  with Cadical195(bootstrap_with=cl) as sol:
   assert sol.solve(assumptions=cp);C={AC[(i-1)//8]:(i-1)%8 for i in sol.get_model() if i>0}
  C.update({t:hue(t) for t in [*Wcore,*H0]});C.update({t:7 for t in [*Wt,*R]});C.update({t:8 for t in [*S[0],*Ms[0]]});C.update({t:9 for t in [*S[1],*Ms[1]]});G1=sorted(G1);C.update(zip(G1,[10+x for x in mc(G1,5)]));w=dict(id=rec['id'],colours=[C[t] for t in L],target=target);verify(rec,w);return w
 raise AssertionError('no ordinary factorization')
if __name__=='__main__':
 for l in Path(sys.argv[1]).read_text().splitlines():print(json.dumps(assembly(json.loads(l)),separators=(',',':')))
