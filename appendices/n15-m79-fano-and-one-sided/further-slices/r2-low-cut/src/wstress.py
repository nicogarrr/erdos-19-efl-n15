import sys,json
from itertools import combinations
from pathlib import Path
from pysat.solvers import Cadical195

def search_colors(lines,forced):
 V=[[8*i+c+1 for c in range(8)] for i in range(len(lines))]; CN=list(V)
 for b in V:CN.extend((-a,-b) for a,b in combinations(b,2))
 C={tuple(sorted((a,b))) for a,b in forced}
 for i,j in combinations(range(len(lines)),2):
  if (i,j) in C or not set(lines[i]).isdisjoint(lines[j]):CN.extend((-a,-b) for a,b in zip(V[i],V[j]))
 root=min(range(8), key=lambda v:(-sum(v in t for t in lines),v)); CN.extend((V[i][k],) for k,i in enumerate(i for i,t in enumerate(lines) if root in t))
 with Cadical195(bootstrap_with=CN) as s:
  if s.solve():return [(x-1)%8 for x in s.get_model() if x>0]
 return None

def run(bankfile,skip=False):
 data=[json.loads(x) for x in Path(bankfile).read_text().splitlines()]; P=list(combinations(range(8),2)); assert len(data)==14
 for row in data:
  geom=tuple(map(tuple,row['pure']));H={p for t in geom for p in combinations(t,2)}; pairs=[p for p in P if p not in H];L=sorted((*geom,*pairs));idx={t:i for i,t in enumerate(L)}
  bank=[tuple(c) for c in row['bank']]
  def validate(c):
   assert len(c)==len(L) and all(0<=k<8 for k in c) and all(c[i]!=c[j] or set(x).isdisjoint(y) for (i,x),(j,y) in combinations(enumerate(L),2))
  for c in bank:validate(c)
  groups=[]
  for a,b in combinations(pairs,2):
   if len(set(a+b))!=4:continue
   i,j=idx[a],idx[b];g=((1<<i)|(1<<j),i,j);groups.append(g)
  ok=[sum(1<<s for s,c in enumerate(bank) if c[i]!=c[j]) for _,i,j in groups]; initial=list(ok); n=0;neg=0; misses=0;first=None;unsat=[]
  for i,(g,a,b) in enumerate(groups):
   for j in range(i+1,len(groups)):
    h,c,d=groups[j];
    if g&h:continue
    ij=ok[i]&ok[j]; fij=initial[i]&initial[j]
    for k in range(j+1,len(groups)):
     u,e,f=groups[k]
     if u&(g|h):continue
     n+=1
     if not fij&initial[k]:
      misses+=1
      if not first:first=[(L[a],L[b]),(L[c],L[d]),(L[e],L[f])]
     if ij&ok[k]:continue
     if skip:neg+=1;continue
     C=search_colors(L,[(a,b),(c,d),(e,f)])
     if C is None:
      neg+=1
      if len(unsat)<10:unsat.append([(L[a],L[b]),(L[c],L[d]),(L[e],L[f])]);continue
     validate(C); assert C[a]!=C[b] and C[c]!=C[d] and C[e]!=C[f]
     z=1<<len(bank);bank.append(C)
     for ii,(_,s,t) in enumerate(groups):
      if C[s]!=C[t]:ok[ii]|=z
     ij=ok[i]&ok[j]
  print(json.dumps(dict(pure=geom,source=len(row['bank']),extra=len(bank)-len(row['bank']),checked=n,old_miss=misses,unsat=neg,first_miss=first,bad=unsat,bank=bank),separators=(',',':')),flush=True)
if __name__=='__main__':run(sys.argv[1],len(sys.argv)>2)
