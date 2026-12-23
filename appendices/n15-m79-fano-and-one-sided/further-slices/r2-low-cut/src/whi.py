import json,sys
from collections import Counter
from itertools import combinations,permutations
from wq5 import B,T,P,K

def geom(ql):
 M=[[] for _ in range(8)];C=[sum(1<<j for j,b in enumerate(B) if j>i and not b&B[i]) for i in range(len(T))];perms=tuple(permutations(range(8)));Phi=[tuple(K[tuple(sorted(p[i] for i in t))] for t in T) for p in perms]
 def go(Q,h,c):
  n=len(h)
  if n>=ql:yield h
  if n==Q or c.bit_count()<ql-n:return
  while c:
   b=c&-c;c-=b;i=b.bit_length()-1;yield from go(Q,h+(i,),c&C[i])
 for H in go(7,(),(1<<len(T))-1):
  k=len(H)
  if H in M[k]:continue
  if not M[k]:M[k]=set()
  M[k].update(tuple(sorted(p[j] for j in H)) for p in Phi)
  yield tuple(T[i] for i in H)
 print('labeled',list(map(len,M)),file=sys.stderr)

def checks(H):
 F=tuple(t for t in P if not any(set(t)<=set(h) for h in H));L=sorted((*F,*H));J={t:i for i,t in enumerate(L)};E={J[t]:set(t) for t in F};E=sorted(E.items());
 def tasks():
  yield 'empty',[]
  for d in (2,3,4):
   for M in combinations(E,d):
    if d<=3 and len(set().union(*(v for i,v in M)))==2*d:yield 'single' if d==2 else 'triple',list(combinations((i for i,v in M),2))
    if d==4:
     for k in (1,2,3):
      a,b=M[0],M[k];c,d0=[M[i] for i in (1,2,3) if i!=k]
      if not (a[1]&b[1] or c[1]&d0[1]):yield 'double',[(a[0],b[0]),(c[0],d0[0])]
 return L,tasks()

def run(H,bank,sat):
 L,C=checks(H);bank=list(bank);W={t:0 for t in combinations(range(len(L)),2)}
 def add(r,k):
  assert len(r)==len(L) and all(0<=v<8 for v in r) and len({(v,c) for t,c in zip(L,r) for v in t})==sum(map(len,L));
  for i,j in W:
   if r[i]!=r[j]:W[i,j]|=1<<k
 for k,r in enumerate(bank):add(r,k)
 nc=Counter()
 for name,M in C:
  nc[name]+=1;val=(1<<len(bank))-1
  for pair in M:val &= W[pair]
  if val:continue
  if sat is None:raise RuntimeError(('failure',H,name,M))
  r=sat(L,M)
  if r is None:raise RuntimeError(('UNSAT',H,name,[tuple(L[i] for i in p) for p in M]))
  assert all(r[i]!=r[j] for i,j in M);add(r,len(bank));bank.append(r)
 return bank,nc

if __name__=='__main__':
 mode=sys.argv[1]
 if mode=='produce':
  from wstress import search_colors
  for H in geom(6):
   bank,counts=run(H,[],search_colors);print(json.dumps(dict(pure=H,bank=bank,counts=counts),separators=(',',':')),flush=True)
 else:
  src={tuple(map(tuple,row['pure'])):row for row in map(json.loads,open(sys.argv[2]))};total=Counter();P0=Counter();B0=Counter()
  for H in geom(6):
   row=src.pop(H);bank,counts=run(H,row['bank'],None);assert counts==row['counts'];total.update(counts);P0[len(H)]+=1;B0[len(H)]+=len(bank)
  assert not src;print('orbits=',dict(P0),'witnesses=',dict(B0),'guards=',dict(total))
