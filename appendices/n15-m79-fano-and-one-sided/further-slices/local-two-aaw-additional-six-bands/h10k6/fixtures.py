from itertools import combinations,product
from collections import Counter
import random,json
A=set(range(7));W=set(range(7,15));P=list(combinations(sorted(W),2));rng=random.Random(107443)

def fixtures():
  for p in [0,1]:
   for pf in [(4,4,1,1),(4,3,2,1),(4,2,2,2),(3,3,2,2),(3,3,3,1)]:
    lim=Counter()
    for e0,e1 in combinations(list(combinations(range(pf.count(4),7),2)),2):
     for c0,c1 in [(7,7),(7,8),(7,12),(9,14)]:
      if c0==c1 and set(e0)&set(e1):continue
      I=Counter(e0+e1);kind='A' if set(e0)&set(e1) else 'W' if c0==c1 else 'D';tag=(kind,tuple(I[a] for a in range(4)),sorted(I[a] for a in range(4,7)).__repr__());
      if lim[tag]>=3:continue
      E=[(*e0,c0),(*e1,c1)];avoid={a:{t[2] for t in E if a in t[:2]} for a in A}
      PA=[t for t in combinations(sorted(A),3) if not any(set(e[:2])<=set(t) for e in E)]
      for k in range(40):
       pure=rng.choice(PA if p else list(combinations(sorted(W),3)));used=set(combinations(pure,2)) if not p else set();S=[]
       for a,s in enumerate(pf):
        free=W-avoid[a]
        for j in range(s):
         v=[x for x in P if set(x)<=free and x not in used]
         if not v:break
         edge=rng.choice(v);S.append((a,*edge));free-=set(edge);used.add(edge)
       if len(S)==10:
        lim[tag]+=1;yield dict(id=f'{p}-{pf[0]}{pf[1]}{pf[2]}{pf[3]}-'+''.join(map(str,e0+e1))+f'-{c0}-{c1}',p=p,kind=kind,triples=sorted([*E,*S,pure]));break
def directed():
 for r,R in enumerate(combinations(range(11,15),3)):
  ex=[(4,5,7),(4,6,8)];m=[(0,7,8),(0,9,11),(0,10,12),(1,9,10),(1,7,13),(1,8,14),(2,7,9),(2,8,10),(3,7,10),(3,8,9)]
  yield dict(id=f'dir-{r}',p=0,kind='A',triples=sorted([*ex,*m,R]))
if __name__=='__main__':
  for f in (*fixtures(),*directed()):print(json.dumps(f,separators=(',',':')))
