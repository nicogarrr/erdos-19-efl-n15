#!/usr/bin/env python3
# Run: python3 build-q45-z1.py Q out.jsonl.gz [u_min u_max]
from itertools import combinations,permutations,product
from collections import Counter
A,B,U=tuple(range(4)),tuple(range(4,8)),tuple(range(8,13));x=13;y=14
W5=tuple(combinations(U,2));P5=tuple(dict(zip(U,p)) for p in permutations(U));types=tuple(combinations(range(14),3))
E=tuple(combinations(range(15),2)); P={p:1<<i for i,p in enumerate(E)}
def m(L):return sum(P[z] for z in combinations(sorted(L),2))
anchors=(A+(x,),B+(x,));am=sum(map(m,anchors))
def move(q,p):return tuple(sorted(p[w] for w in q))

def proj():
 for u in range(QCOUNT+1):
  if u+3*(QCOUNT-u)>10 or not UMIN<=u<=UMAX:continue
  seen=set()
  for C in combinations(W5,u):
   n=QCOUNT-u
   for ts in combinations((*combinations(U,3),*combinations(U,4)),n):
    subs=[m(q) for q in C+ts];S=sum(subs)
    if S!=(__import__('functools').reduce(int.__or__,subs,0)):continue
    for roles in product(*[(0,1,2) if len(q)==3 else (3,) for q in ts]):
     D=tuple(sorted(zip(ts,roles)))
     if (C,D) in seen:continue
     for p in P5:seen.add((tuple(sorted(move(q,p) for q in C)),tuple(sorted((move(q,p),r) for q,r in D))))
     yield u,C,D

def labs(C):
 def rec(i,seen,v,prev):
  if i==len(C):yield prev; return
  mask=sum(1<<w for w in C[i])
  for k in range(min(4,seen+1)):
   if v[k]&mask:continue
   v[k]|=mask
   yield from rec(i+1,max(seen,k+1),v,prev+(k,))
   v[k]^=mask
 yield from rec(0,0,[0]*4,())

def bases():
 for u,C,D in proj():
  for a,b in product(labs(C+tuple(q for q,r in D if r==0)),labs(C+tuple(q for q,r in D if r==1))):
   if len(set(zip(a[:u],b[:u])))!=u:continue
   ai=iter(a[u:]); bi=iter(b[u:]); Q=[(i,j+4,w,v) for i,j,(w,v) in zip(a,b,C)]+[tuple(sorted(q+((next(ai),) if r==0 else (next(bi)+4,) if r==1 else (x,) if r==2 else ()))) for q,r in D]
   sm=am;ok=True
   for L in Q:
    lm=m(L)
    if lm&sm:ok=False;break
    sm|=lm
   if ok:yield u,tuple(Q),tuple(r for q,r in D),sm,10-u-sum(len(q)*(len(q)-1)//2 for q,r in D)

def choose(candidates,n,previous=()):
 if not n:yield previous;return
 for i,(t,p) in enumerate(candidates[:max(0,len(candidates)-n+1)]):
  yield from choose(tuple((v,q) for v,q in candidates[i+1:] if not p&q),n-1,previous+(t,))

def cases():
 for u,Q,D,sm,rem in bases():
  F=[(t,m(t)) for t in types if not (m(t)&sm)]; T=[(t,p) for t,p in F if t[0] in A and t[1] in B and t[2] in U];N=[(t,p) for t,p in F if (t,p) not in T]
  for k in range(rem+1):
   for notr in choose(N,k):
    nn=sum(map(m,notr));T2=[(t,p) for t,p in T if not nn&p]
    for tr in choose(T2,TCOUNT-k):yield u,Q,notr,tr,D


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
   L=((1<<15)-1)&~(occupied[a]|occupied[b]); n=L.bit_count()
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


import json,gzip
ncs=Counter(); nsol=Counter()

def match(edges,k, used=0, rows=()):
 if k==0:yield rows;return
 for i,(a,b) in enumerate(edges):
  m=(1<<a)|(1<<b)
  if not used&m:yield from match(edges[i+1:],k-1,used|m,rows+((a,b),))

def solve(Q,N,T):
 long=anchors+Q+N+T; used=sum(map(m,long));pp=tuple(e for e in E if P[e]&used==0)
 sm=tuple(sum(1<<w for w in L) for L in long)
 ed=tuple((i,j) for i,j in combinations(range(2,len(long)),2) if sm[i]&sm[j]==0)
 for k,paired in enumerate(match(ed,max(0,len(long)-15)),1):
  prev={b:a for a,b in paired};col=[]
  col=[];n=0
  for i in range(len(long)):
   if i in prev:col.append(col[prev[i]])
   else:col.append(n);n+=1
  found,n=pair_colours(long,col,pp,2000)
  if found is not None:
   nsol[k,n]+=1
   return [sorted(tuple(L) for L in long),sorted([L,c] for L,c in zip(long,col))+sorted([e,c] for e,c in found.items())]
 raise AssertionError(long)

if __name__=='__main__':
 import io,sys
 QCOUNT=int(sys.argv[1]); TCOUNT=int(sys.argv[5]) if len(sys.argv)>5 else 21-2*QCOUNT; UMIN=int(sys.argv[3]) if len(sys.argv)>3 else 0; UMAX=int(sys.argv[4]) if len(sys.argv)>4 else QCOUNT
 with open(sys.argv[2], 'wb') as raw,gzip.GzipFile(filename='',fileobj=raw,mode='wb',compresslevel=1,mtime=0) as z,io.TextIOWrapper(z) as out:
  for u,Q,N,T,D in cases():
   ncs[u,len(N)]+=1; out.write(json.dumps(solve(Q,N,T),separators=(',',':'))+'\n')
 print('counts',sum(ncs.values()), sorted(ncs.items()),sorted(nsol.items())[:20],len(nsol))
