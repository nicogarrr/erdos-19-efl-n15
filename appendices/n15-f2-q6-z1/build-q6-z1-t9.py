from itertools import *
W=list(combinations(range(5),2)); perms=list(permutations(range(5)))

def labs(edges):
 def rec(arr, seen, j, contact):
  if len(arr)==len(edges):yield tuple(arr),tuple(contact); return
  a,b=edges[len(arr)]; mask=(1<<a)|(1<<b)
  for c in range(min(4,seen+1)):
   if j[c]<2 and contact[c]&mask==0:
    j[c]+=1;contact[c]|=mask;arr.append(c)
    yield from rec(arr,max(seen,c+1),j,contact)
    arr.pop();contact[c]^=mask;j[c]-=1
 yield from rec([],0,[0]*4,[0]*4)
from itertools import *
from collections import Counter
A=set(range(4)); B=set(range(4,8)); U=set(range(8,13)); x=13;y=14
ALL=range(15); Ed=list(combinations(ALL,2)); E={p:1<<i for i,p in enumerate(Ed)}
def m(L):return sum(E[p] for p in combinations(sorted(L),2))
anchor=[tuple(sorted(A|{x})),tuple(sorted(B|{x}))];am=sum(map(m,anchor)); types=list(combinations(range(14),3))
def triples(cands,k,mu,cur):
 if not k:
  yield tuple(cur);return
 if len(cands)<k:return
 for i,(T,mt) in enumerate(cands[:len(cands)-k+1]):
  cur.append(T)
  yield from triples([(L,ml) for L,ml in cands[i+1:] if mt&ml==0],k-1,mu|mt,cur)
  cur.pop()

def cases():
 for u in [5,6]:
  used=set()
  for C in combinations(W,u):
   H=set(W)-set(C)
   for X in combinations(range(5),3) if u==5 else [()]:
    if not set(combinations(X,2))<=H:continue
    if (C,X) in used: continue
    for p in perms: used.add((tuple(sorted(tuple(sorted((p[a],p[b]))) for a,b in C)),tuple(sorted(p[x] for x in X))))
    L=list(labs(C))
    for (a,_),(b,_) in product(L,repeat=2):
     if len(set(zip(a,b)))!=u:continue
     Q=[(pa,pb+4,w+8,v+8) for pa,pb,(w,v) in zip(a,b,C)]
     if X:Q.append(tuple(w+8 for w in X)+(x,))
     qm=sum(map(m,Q)); mu=am|qm; F=[(T,m(T)) for T in types if m(T)&mu==0]
     tt=[(T,mt) for T,mt in F if min(T) in A and T[1] in B and T[2] in U]; nt=[(T,mt) for T,mt in F if (T,mt) not in tt]
     for k in range(3 if u==5 else 5):
      for N in triples(nt,k,0,[]):
       mn=sum(map(m,N)); F2=[(T,mt) for T,mt in tt if mt&mn==0]
       for T in triples(F2,9-k,0,[]): yield (u,Q,N,T)
import json
P=(1<<15)-1

def pair_colours(long, colors, pairs, nlimit=10000):
 occupied=[0]*15
 for L,c in zip(long,colors):
  for p in L: occupied[p]|=1<<c

 # Paint y by a matching of its 14 leaf lists.
 owner=[None]*15
 def aug(p,seen):
  for c in range(15):
   if occupied[p]>>c&1 or seen[c]:continue
   seen[c]=1
   if owner[c] is None or aug(owner[c],seen):owner[c]=p;return True
  return False
 for p in sorted(range(14),key=lambda p:-occupied[p].bit_count()):
  if not aug(p,[0]*15):return None,0
 fixed={}
 for c,p in enumerate(owner):
  if p is not None:fixed[p,14]=c;occupied[p]|=1<<c;occupied[14]|=1<<c
 pp=tuple(e for e in pairs if 14 not in e)
 cyc=[0];sol={}
 def solve(remaining):
  cyc[0]+=1
  if cyc[0]>nlimit:return False
  if not remaining:return True
  pick=None;maxkey=None
  for a,b in remaining:
   L=P&~(occupied[a]|occupied[b]); n=L.bit_count()
   if not n:return False
   key=(-n,occupied[a].bit_count()+occupied[b].bit_count())
   if maxkey is None or key>maxkey:pick=(a,b); LL=L;maxkey=key
  a,b=pick; nxt=tuple(e for e in remaining if e!=pick)
  while LL:
   bit=LL&-LL;LL^=bit
   occupied[a]|=bit;occupied[b]|=bit;sol[pick]=bit.bit_length()-1
   if solve(nxt):return True
   occupied[a]^=bit;occupied[b]^=bit
  return False
 if not solve(pp):return None,cyc[0]
 return {**fixed,**sol},cyc[0]

def task(u,Q,N,T):
 long=anchor+Q+list(N+T); used=sum(map(m,long));pairs=tuple(e for e in Ed if not E[e]&used)
 e=tuple((i,j) for i,j in combinations(range(2,len(long)),2) if not set(long[i])&set(long[j]))
 for (a,b),(c,d) in combinations(e,2):
  if len({a,b,c,d})!=4:continue
  col=[]
  for i in range(len(long)):
   col.append(col[a] if i==b else col[c] if i==d else len(set(col)))
  found,n=pair_colours(long,col,pairs)
  if found is not None:return [u,sorted(tuple(L) for L in long),sorted([sorted(L),C] for L,C in zip(long,col))+sorted([e,C] for e,C in found.items())],n
 raise RuntimeError((u,Q,N,T))
if __name__=='__main__':
 rows=[];ncs=Counter();maxn=0
 for row in cases():
  sol,n=task(*row); rows.append(sol); ncs[row[0],len(row[2])]+=1;maxn=max(maxn,n)
 print(ncs, 'rows',len(rows),'maxnodes among successes',maxn)
 with open('q6-z1-t9-colourings.json','w') as f:json.dump(rows,f,separators=(',',':'));f.write('\n')
