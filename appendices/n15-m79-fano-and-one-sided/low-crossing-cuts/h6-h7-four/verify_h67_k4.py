#!/usr/bin/env python3
from itertools import combinations,combinations_with_replacement,permutations
from collections import Counter,defaultdict
from math import comb
from verify_one_sided import literal_domain,bits,lines,proper,print_orbit


def A():
 V=tuple(range(7));E,T,own,levels=literal_domain(7,list,6);I={t:i for i,t in enumerate(T)}
 KINDS=((3,2,2,1,1,1,1),(3,3,1,1,1,1,1),(4,2,1,1,1,1,1))
 table=defaultdict(list)
 def move(G,p):return tuple(sorted(tuple(sorted(p[i] for i in g)) for g in G))
 for l in open('h67k4_A.tsv'):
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


def W():
 E,T,own,levels=literal_domain(8,sorted,7);I={t:i for i,t in enumerate(T)};EI={e:i for i,e in enumerate(E)};EE=list(map(bits,E));perm=list(permutations(range(8)))
 def reserved(U,mark,want):
  owner={}
  def aug(c,seen):
   for v,u in enumerate(U):
    if u>>c&1 or v in seen:continue
    seen.add(v)
    if v not in owner or aug(owner[v],seen):owner[v]=c;return True
   return False
  for c in set(range(8))-mark.keys():assert aug(c,set())
  for c,n in mark.items():
   if len(owner)==want:break
   if n==1:aug(c,set())
  assert len(owner)==want
 repair=defaultdict(list)
 for l in open('h67k4_repairs.tsv'):
  q,s,m,C,x=l.split();q,s,m=map(int,(q,s,m));assert q==s.bit_count() and m.bit_count()==7
  c=list(map(int,C));U=proper(lines(s,m,T,E,own),c,8);mc=Counter(c[:7]);assert sorted(mc.values())==[1]*5+[2]
  cc=[int(x[i]) for i in range(0,len(x),2)];vs=[int(x[i]) for i in range(1,len(x),2)];assert len(x)==8 and len(set(cc))==len(set(vs))==4 and all(0<=i<8 for i in cc+vs)
  assert all(not U[v]>>a&1 for a,v in zip(cc,vs)) and set(range(8))-mc.keys()<=set(cc) and all(mc[a]<=1 for a in cc)
  pair,=tuple((i,j) for i,j in combinations(range(7),2) if c[i]==c[j]);repair[q,s,m].append(pair)
 def check(m,rc):
  D={(i,j) for i,j in combinations(range(7),2) if not m[i]&m[j]};V=set(range(7))
  for k,arg in [(3,(3,)),(4,(2,)),(3,(2,2))]:
   for g in combinations(range(7),k):
    f=set(combinations(g,2))
    if not f<=D:continue
    for a in combinations(sorted(V-set(g)),arg[0]):
     e=set(combinations(a,2))
     if not e<=D:continue
     if len(arg)==1:assert any(x not in f|e for x in rc)
     else:
      for b in combinations(sorted(V-set(g)-set(a)),2):
       e1=set(combinations(b,2))
       if e1<=D:assert any(x not in f|e|e1 for x in rc)
 table=defaultdict(lambda:defaultdict(list));nfail=0;ct=Counter()
 for l in open('h67k4_W.tsv'):
  q,h,s,m,n,C=l.split();q,h,s,m,n=map(int,(q,h,s,m,n));assert s.bit_count()==q and m.bit_count()==h and (h==7 or (h==6 and q>=1)) and h+q<=13
  L=lines(s,m,T,E,own)
  if C=='-':assert h==7;check(L[:7],repair.pop((q,s,m)));nfail+=1
  else:
   c=list(map(int,C));mc=Counter(c[:h]);assert len(mc)==h;reserved(proper(L,c,8),mc,11-h);ct[h]+=1
  table[s][h].append((m,n))
 assert not repair
 for s,d in table.items():
  q=s.bit_count();o,auto=print_orbit(s,T,I,perm);assert o<=levels[q];levels[q]-=o
  maps=[tuple(1<<EI[(1<<p[a])|(1<<p[b])] for a,b in EE) for p in auto]
  for h in range(6,8):
   if q+h>13 or q==0 and h==6:continue
   seen=set()
   for m,n in d[h]:
    mark=bits(m);oi={sum(a[i] for i in mark) for a in maps};assert len(oi)==n and not seen&oi;seen|=oi
   assert len(seen)==comb(28-3*q,h)
 assert all(not l for l in levels);print('W PASS',dict(sorted(ct.items())),'base colourings',nfail,'repaired topologies',flush=True)

if __name__=='__main__':
 if not __debug__:raise SystemExit('run without -O')
 A();W()
