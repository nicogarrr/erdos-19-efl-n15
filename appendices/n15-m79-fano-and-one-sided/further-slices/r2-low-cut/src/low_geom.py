from integrated_h7 import *
from whi import geom

def normqs():
 from itertools import permutations
 # Efficient exact q=8 via recursively choosing disjoint pair masks.
 from wq5 import P,T,B,K
 X=[sum(1<<j for j,b in enumerate(B) if i<j and not b&B[i]) for i in range(len(T))]
 def go(t,F):
  if len(t)==8:yield t;return
  while F.bit_count()>=8-len(t):
   b=F&-F;F-=b;i=b.bit_length()-1;yield from go((*t,i),F&X[i])
 rem=set(go((),(1<<56)-1));n=len(rem)
 while rem:
  G=min(rem);H=tuple(T[i] for i in G);rem.difference_update(tuple(sorted(K[tuple(sorted(p[v] for v in t))] for t in H)) for p in permutations(range(8)));yield H
 print('q8 labeled',n,file=sys.stderr)

def lowgen(seed,n):
 rng=random.Random(seed);Qs={i:[] for i in range(2,9)}
 for H in [*geom(2),*normqs()]:Qs[len(H)].append(H)
 profiles=['0000000','1000000','1100000','2000000','1110000','2100000','3000000'];types='awd';fail=Counter()
 for profile in profiles:
  h=sum(map(int,profile))
  for p in range(11-h-8,min(7,11-h-2)+1):
   if p==7:continue
   q=11-h-p
   for ty in types:
    if p==6 and ty!='a':continue
    for j in range(n):
     for rep in range(400):
      p0=rng.sample(list(W),8);H=rng.choice(Qs[q]);H=[tuple(sorted(p0[v] for v in t)) for t in H];shadow={e for t in H for e in combinations(t,2)};free=set(combinations(sorted(W),2))-shadow
      pairs=list(combinations(sorted(A),2));ab=rng.choice(pairs);cd=rng.choice([e for e in pairs if e!=ab and bool(set(e)&set(ab))==(ty=='a')]);w=rng.choice(sorted(W));z=w if ty=='w' else rng.choice(sorted(W-{w}));B=[(*ab,w),(*cd,z)];taken=set();ok=True
      for a,k in enumerate(map(int,profile)):
       bad={t[2] for t in B[:2] if a in t[:2]}
       for nn in range(k):
        opts=[t for t in sorted(free-taken) if not bad.intersection(t)]
        if not opts:ok=False;break
        t=rng.choice(opts);B.append((a,*t));taken.add(t);bad.update(t)
       if not ok:break
      if not ok:continue
      out=pure(rng,B,p,0)
      if out is None:continue
      break
     else:fail[profile,p,ty]+=1;continue
     yield dict(id=f'hle3-{profile}-{p}-{ty}-{j:03d}',triples=out+H)
 print('FAILGEN',dict(fail),file=sys.stderr)
if __name__=='__main__':
 expect=int(sys.argv[1]);c=Counter()
 for d in lowgen(8755,expect):
  print(json.dumps(d,separators=(',',':')));c[d['id'].rsplit('-',1)[0]]+=1
 print('samples',sum(c.values()),'subcells',len(c),file=sys.stderr)
