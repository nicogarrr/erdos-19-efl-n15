from itertools import combinations,product
from collections import Counter
import random,json
A=set(range(7));W=set(range(7,15));P=list(combinations(sorted(W),2));rng=random.Random(801211)

def pure(v,n,used):
 out=[];used=set(used)
 for _ in range(n):
  choices=[q for q in combinations(sorted(v),3) if not any(p in used for p in combinations(q,2))]
  if not choices:break
  q=rng.choice(choices);out.append(q);used.update(combinations(q,2))
 return out

def controls():
 for p in range(5):
  q=4-p;lim=Counter()
  for e,f in combinations(list(combinations(sorted(A),2)),2):
   for c,d in [(7,7),(7,8),(7,13),(8,9)]:
    if c==d and set(e)&set(f):continue
    E=[(*e,c),(*f,d)];J=Counter(e+f);k='A' if set(e)&set(f) else 'W' if c==d else 'D';key=(k,J[0],tuple(sorted(J[a] for a in range(1,7))))
    if lim[key]>=5:continue
    for _ in range(30):
     aa=pure(A,p,[e,f]);ww=pure(W,q,[])
     if len(aa)!=p or len(ww)!=q:continue
     used={x for t in ww for x in combinations(t,2)};H=[]
     for a in range(6):
      B=W-{t[2] for t in E if a in t[:2]}
      for _ in range(2 if a==0 else 1):
       opts=[x for x in P if x not in used and set(x)<=B]
       if not opts:break
       x=rng.choice(opts);used.add(x);B-=set(x);H.append((a,*x))
     if len(H)!=7:continue
     lim[key]+=1;yield dict(id=f'{p}-'+''.join(map(str,e+f))+f'-{c}-{d}',p=p,kind=k,triples=sorted(H+E+aa+ww));break

def hard():
 H=[(0,7,9),(0,8,12),(1,7,8),(2,7,10),(3,7,11),(4,8,13),(5,8,14)]
 for e,f in product(combinations((4,5,6),2),combinations((2,3,6),2)):
  E=[(*e,7),(*f,8)]
  for p in range(5):
   while True:
    aa=pure(A,p,[e,f]);
    if len(aa)==p:break
   ww=[(9,10,11),(9,12,13),(10,12,14),(11,13,14)][:4-p]
   yield dict(id='hard-'+''.join(map(str,e+f))+f'-{p}',p=p,kind='A' if set(e)&set(f) else 'D',triples=sorted(H+E+aa+ww))
if __name__=='__main__':
 for r in (*controls(),*hard()):print(json.dumps(r,separators=(',',':')))
