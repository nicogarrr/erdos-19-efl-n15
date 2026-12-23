#!/usr/bin/env python3
"""Finite AT list-colouring certificates for non-peelable <=12-edge even leaves.
Original H-high degrees: either all 4 with <=6 highs, or one 6 and <=3 fours.
Low vertices have original degree 2. Cores are marked, not fully nonisomorphic.
Vandermonde factors per vertex compute actual polynomial coefficients exactly.
No external dependency; seeded search finds monomials, exact signed summation
certifies them. See PURE-DENSE-T31.md for core generation and Hall exceptions.
"""
import itertools as I, random, functools, json
R=random.Random(63148)
P={n:list(I.permutations(range(n))) for n in range(7)}
def sign(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
S={n:[(p,sign(p)) for p in P[n]] for n in P}

def graph_orbits(n,fixed_center=False):
 E=list(I.combinations(range(n),2)); em={e:i for i,e in enumerate(E)}
 maps=[]
 for i in range(int(fixed_center),n-1):
  p=list(range(n));p[i],p[i+1]=p[i+1],p[i]
  maps.append([em[tuple(sorted([p[a],p[b]]))] for a,b in E])
 seen=set();reps=[]
 for v in range(1<<len(E)):
  if v in seen:continue
  q=[v];seen.add(v)
  for w in q:
   for mp in maps:
    x=sum(1<<mp[i] for i in range(len(E)) if (w>>i)&1)
    if x not in seen:seen.add(x);q.append(x)
  reps.append([e for i,e in enumerate(E) if(v>>i)&1])
 assert len(seen)==1<<len(E)
 return reps

def links(d):
 """All loopless multigraphs with given degree sequence, no quotient needed."""
 n=len(d)
 if not sum(d):yield [];return
 if sum(d)%2 or max(d)*2>sum(d):return
 a=next(i for i,v in enumerate(d) if v)
 rest=[i for i in range(a+1,n) if d[i]]
 if not rest:return
 def opts(i,left,ts):
  if i==len(rest):
   if left==0:yield ts
   return
  b=rest[i]
  for j in range(min(left,d[b])+1):yield from opts(i+1,left-j,ts+[j])
 for counts in opts(0,d[a],[]):
  dd=d[:];dd[a]=0;L=[]
  for b,j in zip(rest,counts):dd[b]-=j;L.extend([(a,b)]*j)
  for tail in links(dd):yield L+tail

def core_data(H,L,n,dang,one6):
 E=H+[(a,n+i) for i,(a,b) in enumerate(L)]+[(b,n+i) for i,(a,b) in enumerate(L)]+[(0,n+len(L)+j) for j in range(dang)]
 V=[[] for i in range(n+len(L)+dang)];g=([6]+[4]*(n-1) if one6 else [4]*n)+[2]*(len(L)+dang)
 cap=[(g[a]+g[b])//2 for a,b in E]
 for i,(a,b) in enumerate(E):V[a].append(i);V[b].append(i)
 assert all(len(V[a])+len(V[b])>cap[i]+2 for i,(a,b) in enumerate(E))
 assert len(E)<=12 and all(len(V[v])<=g[v] for v in range(len(V)))
 return E,V,cap

def coefficient(V,m,target):
 assigned=set();vals=[-1]*m
 def walk():
  if len(assigned)==len(V):return 1
  v=max((v for v in range(len(V)) if v not in assigned),key=lambda v:(sum(vals[e]!=-1 for e in V[v]),-len(V[v])))
  fixed=[target[e]-vals[e] if vals[e]>=0 else -1 for e in V[v]]
  assigned.add(v);total=0
  for p,sg in S[len(V[v])]:
   if any(f!=-1 and f!=a for f,a in zip(fixed,p)):continue
   if any(vals[e]==-1 and a>target[e] for e,a in zip(V[v],p)):continue
   fresh=[(e,a) for e,a in zip(V[v],p) if vals[e]==-1]
   for e,a in fresh:vals[e]=a
   total+=sg*walk()
   for e,_ in fresh:vals[e]=-1
  assigned.remove(v)
  return total
 return walk()

def find_certificate(V,cap):
 m=len(cap)
 def candidate():
  seen=set();vals=[-1]*m;exp=[0]*m
  def walk():
   if len(seen)==len(V):return tuple(exp)
   v=max((v for v in range(len(V)) if v not in seen),key=lambda v:(sum(vals[e]!=-1 for e in V[v]),len(V[v])))
   seen.add(v);pp=P[len(V[v])][:];R.shuffle(pp)
   for p in pp:
    if any((vals[e] if vals[e]>=0 else 0)+a>cap[e] for e,a in zip(V[v],p)):continue
    fresh=[]
    for e,a in zip(V[v],p):
     if vals[e]==-1:vals[e]=a;fresh.append(e)
     else:exp[e]=vals[e]+a
    res=walk()
    if res is not None:return res
    for e in fresh:vals[e]=-1
   seen.remove(v);return None
  return walk()
 for _ in range(100):
  c=candidate()
  if c is None:return None
  assert sum(c)==sum(len(x)*(len(x)-1)//2 for x in V)
  assert all(0<=a<=b for a,b in zip(c,cap))
  k=coefficient(V,m,c)
  if k:return c,k
 return None

def ordinary_cores():
 for n in range(2,7):
  for H in graph_orbits(n):
   dh=[sum(v in e for e in H) for v in range(n)]
   if max(dh)>4:continue
   for d in I.product(*[(3,4) if x==3 else (4,) for x in dh]):
    if any(d[a]+d[b]<7 for a,b in H):continue
    dd=[x-y for x,y in zip(d,dh)]
    if len(H)+sum(dd)>12:continue
    for L in links(dd):yield n,H,L,0

def one6_cores():
 for n in range(1,5):
  for H in graph_orbits(n,True):
   dh=[sum(v in e for e in H) for v in range(n)]
   for dc in (5,6):
    for d4 in I.product(*[(3,4) if x==3 else (4,) for x in dh[1:]]):
     d=[dc]+list(d4);g=[6]+[4]*(n-1)
     if any(d[a]+d[b]<(g[a]+g[b])//2+3 for a,b in H):continue
     dd=[x-y for x,y in zip(d,dh)]
     for dang in (range(dd[0]+1) if dc==6 else (0,)):
      ddd=dd[:];ddd[0]-=dang
      if len(H)+sum(dd)>12:continue
      for L in links(ddd):yield n,H,L,dang

def main():
 total=[0,0];proved=[0,0];exceptions=[]
 for i,gen in enumerate((ordinary_cores,one6_cores)):
  for n,H,L,dang in gen():
   one6=bool(i);E,V,cap=core_data(H,L,n,dang,one6)
   total[i]+=1
   # These two literal cores are treated by the geometric Hall argument.
   hall=one6 and not H and (n==1 and not L and dang==6 or n==2 and L==[(0,1)]*4 and dang==2)
   if hall:
    exceptions.append((n,H,L,dang));p=None
   else:
    p=find_certificate(V,cap);assert p is not None,(n,H,L,dang)
    proved[i]+=1
   row=dict(kind='one6' if one6 else 'ordinary',high_n=n,internal_edges=H,links=L,dangling_center=dang,edges=E,caps=cap,exponents=p[0] if p else None,coefficient=p[1] if p else None,hall=hall)
   print(json.dumps(row,separators=(',',':'),sort_keys=True))
 assert total==[44,36] and proved==[44,34] and len(exceptions)==2
 print('PASS ordinary=44/44 one6_AT=34/36 one6_Hall=2/36')
if __name__=='__main__':main()
