from itertools import permutations,product
from collections import defaultdict,Counter
from functools import lru_cache
import sys,time,json
def mask(i):return 1<<i
def groups(c,n):
  signatures=[tuple(sorted(s.bit_count() for s in c if s>>i&1)) for i in range(n)]
  g=defaultdict(list)
  for i,sig in enumerate(signatures):g[sig].append(i)
  return [g[s] for s in sorted(g)]
@lru_cache(None)
def pi_maps(group_tuple):
  m=len([i for g in group_tuple for i in g])
  dest=[]
  j=0
  for g in group_tuple:
    dest.append(tuple(range(j,j+len(g)))); j+=len(g)
  out=[]
  for ps in product(*(permutations(x) for x in dest)):
    pi=[0]*m
    for g,p in zip(group_tuple,ps):
      for i,z in zip(g,p):pi[i]=1<<z
    vals=[0]*(1<<m)
    for s in range(1,len(vals)):
      bit=s&-s; vals[s]=vals[s^bit]|pi[bit.bit_length()-1]
    out.append(vals)
  return out
def canon(c,n):
  sig=tuple(tuple(g) for g in groups(c,n))
  return min(tuple(sorted(mp[s] for s in c)) for mp in pi_maps(sig))
def ext(c,n):
  full=(1<<n)-1; new=1<<n
  def rec(i,used,rs):
    if i==len(c):
      left=full^used; j=left
      while True:
        yield tuple(sorted(rs+[new|1<<k for k in range(n) if j>>k&1]))
        if j==0:break
        j=(j-1)&left
    else:
      s=c[i]
      yield from rec(i+1,used,rs+[s])
      if not s&used:
        yield from rec(i+1,used|s,rs+[s|new])
  yield from rec(0,0,[])
def get(n):
  C={()}
  for k in range(n):
    D=set(); raw=0; rawtemplates=set()
    for c in sorted(C):
      for d in ext(c,k):
        raw+=1
        rawtemplates.add(d)
    for d in rawtemplates:D.add(canon(d,k+1))
    C=D
    print('level',k+1,'augmentation',raw,'distinct augmented',len(rawtemplates),'orbits',len(C),flush=True)
  return sorted(C)
def stabilizer(c,n):
  G=tuple(tuple(g) for g in groups(c,n))
  for ps in product(*(permutations(x) for x in G)):
    pi=[0]*n
    for g,p in zip(G,ps):
      for i,z in zip(g,p):pi[i]=z
    if tuple(sorted(sum(1<<pi[i] for i in range(n) if s>>i&1) for s in c))==c:yield tuple(pi)
def iterpatterns(C,n,maxline=6):
  for c in C:
    d=[sum(s>>i&1 for s in c) for i in range(n)]
    if max(d)>maxline:continue
    lo=[max(0,3-x) for x in d]; rem=15-len(c)-sum(lo)
    if rem<0:continue
    stab=list(stabilizer(c,n))
    def rec(i,left,ls):
      if i==n:
        a=tuple(ls); support=len(c)+sum(a)
        if support<11:return
        sz=tuple(x+y for x,y in zip(a,d))
        if max(sz)<4:return
        if any(tuple(a[pi[j]] for j in range(n))<a for pi in stab):return
        yield c,a,sz,support
      else:
        for x in range(lo[i],min(lo[i]+left,maxline-d[i])+1):
          yield from rec(i+1,left-(x-lo[i]),ls+[x])
    yield from rec(0,rem,[])
if __name__=='__main__':
  c=get(7); counts=Counter(); joint=Counter(); target=0
  pth=sys.argv[1]
  with open(pth,'w') as f:
    for s,a,sz,support in iterpatterns(c,7):
      counts[(max(sz),support)]+=1
      joint[tuple(sorted(sz))]+=1
      if max(sz)==4:
        target+=1
        f.write('7 %d %s %s\n'%(len(s),' '.join(map(str,s)),' '.join(map(str,a))))
  print('counts maxsize/support',sorted(counts.items()))
  print('total',sum(counts.values()),'mixed max4 target',target)
  print('size histogram',sorted(joint.items()))
