#!/usr/bin/env python3
from itertools import combinations,permutations
from collections import defaultdict,Counter
from math import comb
from verify_one_sided import literal_domain,bits,lines,proper,print_orbit
from verify_three_repeat import left3


def verify():
 E,T,own,levels=literal_domain(8,sorted,8);I={t:i for i,t in enumerate(T)};EI={e:i for i,e in enumerate(E)};EE=list(map(bits,E));perm=list(permutations(range(8)))
 table=defaultdict(lambda:defaultdict(list));ct=Counter()
 for l in open('h456k3_W0.tsv'):
  q,h,s,m,n,C=l.split();q,h,s,m,n=map(int,(q,h,s,m,n));assert (s.bit_count(),m.bit_count())==(q,h) and 4<=h<=6 and 6<=q+h<=13
  L=lines(s,m,T,E,own);M=L[:h];C=list(map(int,C));U=proper(L,C,8)
  if h==4:assert all(not a&b for a,b in combinations(M,2))
  marked=set(C[:h]);assert len(marked)==h;owner={}
  def aug(c,seen):
   for v,u in enumerate(U):
    if u>>c&1 or v in seen:continue
    seen.add(v)
    if v not in owner or aug(owner[v],seen):owner[v]=c;return True
   return False
  for c in set(range(8))-marked:assert aug(c,set())
  for c in marked:
   if len(owner)==10-h:break
   aug(c,set())
  assert len(owner)==10-h
  table[s][h].append((m,n));ct[h]+=1
 for s,d in table.items():
  q=s.bit_count();o,auto=print_orbit(s,T,I,perm);assert o<=levels[q];levels[q]-=o
  maps=[tuple(1<<EI[(1<<p[a])|(1<<p[b])] for a,b in EE) for p in auto];owned=0
  for i in bits(s):owned|=own[i]
  for h in range(max(4,6-q),min(6,13-q)+1):
   seen=set()
   for m,n in d.get(h,[]):
    assert not owned&m
    mark=bits(m);oi={sum(a[i] for i in mark) for a in maps};assert len(oi)==n and not seen&oi;seen|=oi
   if h==4:
    possible=[i for i in range(28) if not (owned>>i&1)]
    exp={sum(1<<i for i in a) for a in combinations(possible,4) if all(not E[i]&E[j] for i,j in combinations(a,2))}
    assert seen==exp
   else:assert len(seen)==comb(28-3*q,h)
 assert all(not l for l in levels)
 print('W PASS',dict(sorted(ct.items())),sum(ct.values()),'colour witnesses')

if __name__=='__main__':
 if not __debug__:raise SystemExit('run without -O')
 left3('left_k3_cert.tsv')
 verify()
