from itertools import product,combinations,permutations
from pathlib import Path
from collections import Counter
from pysat.solvers import Cadical195
import json,sys
from wcheck import F,i
from helpers import mc,deg
from literal import lines,verify
A=set(range(7));W=set(range(7,15));U={3,4,5,6}

def cmatch(U,G):
 U=sorted(U);vw=sorted({w for a,w in G});r=next((list(zip(U,L)) for L in permutations(vw,len(U)) if all(t in G for t in zip(U,L))),None);assert r is not None;return r

def produce(rec):
 L=lines(rec['triples']);T=[tuple(x) for x in rec['triples']];E=[x for x in T if len(set(x)&A)==2];H=[x for x in T if len(set(x)&A)==1];G={x for x in L if len(x)==2 and x[0] in A and x[1] in W};Acore={x for x in L if len(x)==2 and set(x)<=A};Wcore={x for x in L if len(x)==2 and set(x)<=W};r=[[t for t in H if t[0]==a] for a in range(3)];I=Counter(a for e in E for a in e[:2]);assert list(map(len,r))==[4,4,3] and len(E)==2
 if I[2]:
  z=next(a for a in sorted(U) if I[a]==1);s=next(h for h,e in enumerate(E) if z not in e[:2]);do=False
 else:
  z=next(a for a in sorted(U) if I[a]==1 and a not in E[0][:2]);s=0;do=True
 options=[[p for p in product(*r[:2]) if not set(p[0])&set(p[1]) and not(set(p[0])|set(p[1]))&set(e)] for e in E]
 for k,m in product(*options):
  if set(k)&set(m):continue
  H0=sorted(set(H)-set(k+m));rows=[[t for t in H0 if t[0]==a] for a in range(3)];blocks=[set().union(*(set(x) for x in (e,*p))) for e,p in zip(E,(k,m))]
  for f in F:
   C=lambda p:f[i[(p[-2]-7,p[-1]-7)]]
   if any(len(set(map(C,row)))!=len(row) for row in rows) or C(k[0])==C(k[1]):continue
   pair=tuple(sorted((2,z)));MA=Acore-{pair} if do else Acore;sp=(k,m)[s]
   eligible=[sorted(w for w in x[1:] if (z,w) in G) for x in sp];fore=[(z,ws[0],C(x)) for x,ws in zip(sp,eligible) if ws];assert len(fore)==2
   if not do:fore=fore[:1]
   XC={(a,w):h for a,w,h in fore};ur=U-{z};ban=[set() for _ in A]
   for a,w,h in fore:ban[a].add(h)
   for a in ur:ban[a].add(7)
   for a,w,v in H0:ban[a].add(C((w,v)))
   AA=sorted(MA);cards=[[8*j+h+1 for h in range(8)] for j in range(len(AA))];cl=list(cards)
   for row in cards:cl.extend((-a,-b) for a,b in combinations(row,2))
   for j,n in combinations(range(len(AA)),2):
    if set(AA[j])&set(AA[n]):cl.extend((-a,-b) for a,b in zip(cards[j],cards[n]))
   cl.extend([-cards[j][h]] for j,(a,b) in enumerate(AA) for h in ban[a]|ban[b]);
   with Cadical195(bootstrap_with=cl) as sol:
    assert sol.solve();AC={AA[(c-1)//8]:(c-1)%8 for c in sol.get_model() if c>0}
   Ht=G-set(XC);spec={}
   for g in range(2):
    u=(U-blocks[g])-({z} if do and g==s else set());avail={p for p in Ht if not set(p)&blocks[g]};mm=cmatch(u,avail);Ht-=set(mm);spec.update({t:8+g for t in (E[g],*(k,m)[g],*mm)})
   R=cmatch(ur,Ht);Ht-=set(R);assert max(deg(Ht).values(),default=0)<=5;HH=sorted(Ht);fin={**AC,**{p:C(p) for p in [*Wcore,*H0]},**XC,**spec,**{p:7 for p in R},**dict(zip(HH,[10+c for c in mc(HH,5)]))};
   if do:assert pair in Acore;fin[pair]=8+s
   w=dict(id=rec['id'],colours=[fin[t] for t in L],transferred_A_pair=pair if do else None,foreign_reserves=fore,common_reserves=R);verify(rec,w);return w
 raise AssertionError('no factorization')
if __name__=='__main__':
 for l in Path(sys.argv[1]).read_text().splitlines():print(json.dumps(produce(json.loads(l)),separators=(',',':')))
