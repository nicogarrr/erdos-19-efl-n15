#!/usr/bin/env python3
from itertools import combinations,combinations_with_replacement,permutations
from collections import Counter,defaultdict
from math import comb
from verify_one_sided import literal_domain,bits,lines,proper,print_orbit


def A():
 V=tuple(range(7));E,T,own,levels=literal_domain(7,list,4);I={t:i for i,t in enumerate(T)}
 KINDS=((2,2,2,2,1,1,1),(3,2,2,1,1,1,1),(3,3,1,1,1,1,1),(4,2,1,1,1,1,1))
 table=defaultdict(list)
 def move(G,p):return tuple(sorted(tuple(sorted(p[i] for i in g)) for g in G))
 for l in open('h9k4_A.tsv'):
  k,g,s,n,C=l.split();K=tuple(map(int,k));G=tuple(tuple(map(int,a)) for a in g.split('.'))
  assert K in KINDS and len(G)==3 and all(len(a)==2 for a in G)
  table[K,G].append((int(s),int(n),list(map(int,C))))
 total=0
 for K in KINDS:
  perm=[p for p in permutations(V) if tuple(K[v] for v in p)==K];temp=set()
  for G in combinations_with_replacement(combinations(V,2),3):
   count=Counter(v for g in G for v in g)
   if all(count[v]<=K[v] for v in V):temp.add(min(move(G,p) for p in perm))
  n=0
  for G in temp:
   legal={s for lv in levels for s in lv if all(sum(T[i]>>v&1 for i in bits(s))>=K[v]-2 for v in V)}
   if K==KINDS[0] and {4,5,6}<={v for g in G for v in g}:legal-=levels[1]
   auto=[p for p in perm if move(G,p)==G];ban=[0]*7
   for i,g in enumerate(G):
    for v in g:ban[v]|=1<<i
   j=3
   for v in V:
    for _ in range(K[v]-ban[v].bit_count()):ban[v]|=1<<j;j+=1
   assert j==8
   for s,L,C in table.pop((K,G)):
    orbit,_=print_orbit(s,T,I,auto);assert len(orbit)==L and orbit<=legal;legal-=orbit
    for u,v in zip(proper(lines(s,0,T,E,own),C,7),ban):assert not u&v
    n+=1
   assert not legal
  total+=n;print('A PASS',K,len(temp),'templates',n,flush=True)
 assert not table;print('A totals',total,flush=True)


def W(q):
 E,T,own,levels=literal_domain(8,sorted,4);I={t:i for i,t in enumerate(T)};EI={e:i for i,e in enumerate(E)};EE=list(map(bits,E));perm=list(permutations(range(8)))
 def reserves(U,mc):
  match={}
  def aug(c,seen):
   for v,u in enumerate(U):
    if u>>c&1 or v in seen:continue
    seen.add(v)
    if v not in match or aug(match[v],seen):match[v]=c;return True
   return False
  for c in set(range(8))-mc.keys():assert aug(c,set())
  for c,n in mc.items():
   if len(match)==2:break
   if n==1:aug(c,set())
  assert len(match)==2
 D=defaultdict(lambda:defaultdict(list));nw=no=np=0
 for row in open(f'h9k4_W{q}_trial.tsv'):
  q0,h,s,m,n,C=row.split();q0,h,s,m,n=map(int,(q0,h,s,m,n));assert (q0,h,s.bit_count(),m.bit_count())==(q,9,q,9);L=lines(s,m,T,E,own);w=None
  if C!='-':
   C=list(map(int,C));U=proper(L,C,8);mc=Counter(C[:h]);assert len(mc) in (6,7) and max(mc.values())==2
   reserves(U,mc);w=sum(1<<(9*i+j) for i,j in combinations(range(9),2) if C[i]==C[j]);nw+=1
  D[s][m].append((n,w))
 V=tuple(range(9))
 for s,r in D.items():
  os,au=print_orbit(s,T,I,perm);assert os<=levels[q];levels[q]-=os
  ea=[tuple(1<<EI[(1<<p[a])|(1<<p[b])] for a,b in EE) for p in au];seen=bytearray(1<<25);t=0
  for m,v0 in r.items():
   n=v0[0][0];w=[x for nn,x in v0];assert all(nn==n for nn,x in v0)
   if w==[None]:w=[]
   else:assert None not in w and len(w)==len(set(w))
   idx=bits(m);L=[E[i] for i in idx];F={(i,j):1<<(9*i+j) for i,j in combinations(V,2) if not L[i]&L[j]}
   ee=[((1<<i)|(1<<j),f) for (i,j),f in F.items()];tt=[];qq=[]
   for i,j,k in combinations(V,3):
    a,b,c=F.get((i,j),0),F.get((i,k),0),F.get((j,k),0)
    if not a or not b or not c:continue
    z0=a|b|c;S=(1<<i)|(1<<j)|(1<<k);tt.append((S,z0))
    for l in range(k+1,9):
     a,b,c=F.get((i,l),0),F.get((j,l),0),F.get((k,l),0)
     if a and b and c:qq.append((S|(1<<l),z0|a|b|c))
   def chk(f):
    nonlocal np
    np+=1;assert any(not x&f for x in w)
   for j,(P,p) in enumerate(ee):
    for k in range(j+1,len(ee)):
     Q,z0=ee[k]
     if P&Q:continue
     J=P|Q
     for S,r0 in tt:
      if not S&J:chk(p|z0|r0)
     for l in range(k+1,len(ee)):
      W0,r0=ee[l]
      if W0&J:continue
      H=J|W0
      for i in range(l+1,len(ee)):
       Z,f=ee[i]
       if not H&Z:chk(p|z0|r0|f)
   for j,(S,t0) in enumerate(tt):
    for P,p in tt[j+1:]:
     if not S&P:chk(t0|p)
   for S,t0 in qq:
    for P,p in ee:
     if not S&P:chk(t0|p)
   oi={sum(a[i] for i in idx) for a in ea};assert len(oi)==n
   for x in oi:
    j=x>>3;b=1<<(x&7);assert not seen[j]&b;seen[j]|=b
   no+=1;t+=n
  assert t==comb(28-3*q,9)
 assert not levels[q];print('W PASS',q,no,'orbits',nw,'witnesses',np,'row patterns',flush=True)

if __name__=='__main__':
 if not __debug__:raise SystemExit('run without -O')
 if __import__('sys').argv[1]=='A':A()
 else:W(int(__import__('sys').argv[1]))
