from itertools import combinations,product
from random import Random
from collections import Counter
import f3_all_T_verify as th
R=Random(261223)
V=set(range(15)); E={12,13,14}; B=set(range(9)); J={9,10,11}; IN=V-E
QUINTS=[frozenset(range(3*i,3*i+3))|(J-{9+i}) for i in range(3)]
PAIRS={frozenset(p) for p in combinations(V,2)}
def tpnts(t): return frozenset((t[0],3+t[1],6+t[2]))
def order_key(x): return (len(x),sorted(x))

def generate(tm, p_select, force_three_exterior=False):
 T=list(map(tpnts,tm)); long=QUINTS+T
 used={frozenset(p) for l in long for p in combinations(l,2)}
 if force_three_exterior:
  l=frozenset(E|{0}); p={frozenset(x) for x in combinations(l,2)};assert not p&used
  used|=p;long.append(l)
 all_long=[]
 for n in (3,4):
  for el in combinations(V,n):
   l=frozenset(el)
   if l&E:
    p=frozenset(frozenset(x) for x in combinations(l,2));
    if not p&used:all_long.append((l,p))
 R.shuffle(all_long)
 for l,p in all_long:
  if not p&used and R.random()<p_select:long.append(l);used|=p
 return long+sorted(PAIRS-used,key=order_key)

def assign_distinct_row(es,lis):
 m={}
 def augment(e,seen):
  for c in sorted(lis[e]):
   if c in seen:continue
   seen.add(c)
   if c not in m or augment(m[c],seen):m[c]=e;return True
  return False
 for e in es:
  if not augment(e,set()):raise AssertionError(('Hall failed',[(x,lis[x]) for x in es]))
 return {e:c for c,e in m.items()}

def bcolor(es,lists):
 es=tuple(es); g={u:{v for v in es if u!=v and u&v} for u in es}; ls={e:set(lists[e]) for e in es}; ans={}
 def rec():
  if len(ans)==len(es):return True
  e=min((e for e in es if e not in ans),key=lambda e:len(ls[e]));
  for c in sorted(ls[e]):
   ans[e]=c; undo=[u for u in g[e] if u not in ans and c in ls[u]]
   for u in undo:ls[u].remove(c)
   if rec():return True
   for u in undo:ls[u].add(c)
   ans.pop(e)
  return False
 if not rec():raise AssertionError(('no list coloring',es,lists))
 return ans

def full(tm,mask,lines):
 ext={l for l in lines if l&E and l&IN}; ES={v:{l for l in ext if v in l} for v in IN}; T=list(map(tpnts,tm)); C={l:i for i,l in enumerate(QUINTS)}
 C.update({l:i for i,l in enumerate(l for l in lines if l<=E)})
 nonan=set(range(3,15)); pre={}; k=0
 def reserve(L,c):
  for x,y in combinations(L,2):assert not x&y
  for l in L:assert l in ext and len(l&E)==1 and l not in pre
  pre.update({l:c for l in L})
 if mask in {5137,5393,344336,272482,2664705}:
  k=1; Q=T[0]
  if all(len(ES[v])==3 for v in Q):
   v,w,_=sorted(Q); l,m=next((l,m) for l in ES[v] for m in ES[w] if not l&m and len(l)<=3);reserve((l,m),14)
 elif mask==2656529:
  k=2; Q=T[0]; r=sum(len(ES[v]) for v in Q)
  opts=[]
  for plan in product(*[(None,)+tuple(l for l in ES[v] if len(l&E)==1) for v in sorted(Q)]):
   L=[l for l in plan if l]
   if all(not l&m for l,m in combinations(L,2)):opts.append((L,max(0,len(L)-1)))
  (L,a),(M,b)=next(((L,a),(M,b)) for L,a in opts for M,b in opts if a+b>=r-5 and not set(L)&set(M));reserve(L,14);reserve(M,13)
 elif mask in {2664609,22102794}:
  k=3
  for i,S in enumerate(map(tpnts,((0,0,1),(1,1,0),(2,2,2)))):
   opts=[tuple(l for l in ES[v] if len(l&E)==1 and len(l&B)==1) for v in sorted(S) if len(ES[v])==3]
   L=next(L for L in product(*opts) if all(not l&m for l,m in combinations(L,2)));reserve(L,14-i)
 C.update(pre)
 longs={l for l in ext if len(l)>2 and l not in C}; multis=sorted((l for l in longs if len(l&E)>1),key=order_key)
 if k<=1: order=multis+sorted(longs-set(multis),key=lambda l:(-len(l),sorted(l)))
 else:
  rest=longs.copy(); elim=[]
  while rest-set(multis):
   l=next((l for l in rest-set(multis) if sum(bool(l&m) for m in rest-{l})<12-k),None);assert l is not None, (mask,rest)
   rest.remove(l);elim.append(l)
  order=multis+elim[::-1]
 def seen(l): return {c for m,c in C.items() if m&l}
 for l in order:C[l]=min(set(range(3,15-k))-seen(l))
 for v in E:
  row=[l for l in ext if v in l and l not in C]; lits={l:nonan-seen(l) for l in row}; C.update(assign_distinct_row(row,lits))
 tlist={l:nonan-seen(l) for l in T}
 assert all(len(li)>=3 for li in tlist.values())
 if mask in {5137,5393,344336,272482,2664705}:assert len(tlist[T[0]])>=4
 if mask==2656529:assert len(tlist[T[0]])>=7
 if mask in {2664609,22102794}:assert all(len(li)>=4 for li in tlist.values())
 C.update(bcolor(T,tlist))
 # First choose a greedily certifiable matching for the *actual* residual; T0 may use full list backtracking.
 remaining=set(lines)-C.keys()
 for ms in product(th.P,repeat=3):
  mat={frozenset((a*3+i,b*3+p[i])):3-a-b for (a,b),p in zip(th.GROUPS,ms) for i in range(3)}
  ac={l:c for l,c in mat.items() if l in remaining}
  todo=remaining-ac.keys(); size={(tuple(sorted(l))):len(nonan-seen(l)) for l in todo}; order=th.peel(size)
  if order is not None or mask==0:
   C.update(ac)
   if order is None:C.update(bcolor(todo,{l:nonan-seen(l) for l in todo}))
   else:
    for e in reversed(order):
     l=frozenset(e);C[l]=min(nonan-seen(l))
   break
 else:raise AssertionError(('no matching',mask,lines))
 assert C.keys()==set(lines)
 assert all(C[u]!=C[v] or not u&v for u,v in combinations(C,2))
 assert Counter(frozenset(p) for l in lines for p in combinations(l,2))==dict.fromkeys(PAIRS,1)
 return len([l for l in lines if len(l)>2 and l&E])

if __name__=='__main__':
 out=Counter()
 for m in th.canonical_representatives():
  tm=th.triples(m)
  if m in {2664609,22102794}:
   tm=[(a,b,(a+b)%3) for a,b in product(range(3),repeat=2) if m==22102794 or (a,b)!=(0,0)]
  for case in range(100):
   p=(R.random()**3 if case>1 else 0.0); n=full(tm,m,generate(tm,p,force_three_exterior=(case==1)));out[m.bit_count(),n]+=1
 print('PASS',sum(out.values()),'actual colorings of 39 sampled private cores; not an exterior census.')
 print('By T:', [(t,sum(x for (s,e),x in out.items() if s==t),min(e for s,e in out if s==t),max(e for s,e in out if s==t)) for t in range(10)])
