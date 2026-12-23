from itertools import combinations
from pathlib import Path
from pysat.solvers import Cadical195
import json,sys
from helpers import mc,deg
from literal import lines,verify
from w_literal import solve as solve_w, proper as proper_w
A=set(range(7));W=set(range(7,15))

def matching(G,ar,wr,aa):
 lists={a:sorted(w for b,w in G if a==b) for a in aa};aa=sorted(aa,key=lambda a:(a not in ar,len(lists[a]),a))
 def dfs(j,taken,need,out):
  if len(need)>len(aa)-j:return None
  if j==len(aa):return out if not need else None
  a=aa[j]
  if a not in ar and (m:=dfs(j+1,taken,need,out)) is not None:return m
  for b in lists[a]:
   if b not in taken and (m:=dfs(j+1,taken|{b},need-{b},out+[(a,b)])) is not None:return m
  return None
 return dfs(0,set(),set(wr),[])

def produce(rec):
 T=[tuple(t) for t in rec['triples']];L=lines(T);E=[t for t in T if len(set(t)&A)==2];H=[t for t in T if len(set(t)&A)==1];At=[t for t in T if set(t)<=A];Wt=[t for t in T if set(t)<=W];assert len(E)==2 and len(H)==7 and len(At)+len(Wt)==4
 rows=[[t for t in H if t[0]==a] for a in range(7)];assert list(map(len,rows))==[2,1,1,1,1,1,0];Wowned={e for t in Wt for e in combinations(t,2)}
 WL=sorted((set(combinations(sorted(W),2))-Wowned)|set(Wt));R=dict(id=rec['id'],lines=WL,marked=tuple(t[1:] for t in rows[0]));w=solve_w(R);proper_w(R,w);C=dict(zip(WL,w['colours']));ban=[{C[t[1:]] for t in row} for row in rows]
 for h in H:
  C[h]=C.pop(h[1:])
 G={t for t in L if len(t)==2 and t[0] in A and t[1] in W};b=[set(t) for t in E];M=[];d0=deg(G)
 for i in range(2):
  d=deg(G);need={v for v in W if d[v]>=6}
  if i==0:
   if len(need)==6:
    assert not any(d[v]==7 for v in W);need=set(sorted(need)[:3])
   need|={v for v in A-{6} if d[v]>=6}
  if 6 not in b[i]:need.add(6)
  assert not need&b[i]
  m=matching({t for t in G if not set(t)&b[i]},need&A,need&W,A-b[i]);assert m is not None
  G-=set(m);C.update({t:i+8 for t in (E[i],*m)});M.append(m)
 R=next(t for t in sorted(G) if t[0]==6);z=R[1];G.remove(R);free=set(range(8))-{h for t,h in C.items() if z in t and h<8};assert free
 C[R]=min(free);ban[6].add(C[R]);
 AL=[t for t in L if set(t)<=A];card=[[8*i+j+1 for j in range(8)] for i in range(len(AL))];cl=list(card)
 for r in card:cl.extend((-x,-y) for x,y in combinations(r,2))
 for i,j in combinations(range(len(AL)),2):
  if set(AL[i])&set(AL[j]):cl.extend((-x,-y) for x,y in zip(card[i],card[j]))
 cl.extend([-r[h]] for r,t in zip(card,AL) for h in set().union(*(ban[a] for a in t)))
 with Cadical195(bootstrap_with=cl) as sat:
  assert sat.solve();C.update({AL[(i-1)//8]:(i-1)%8 for i in sat.get_model() if i>0})
 assert max(deg(G).values(),default=0)<=5;GG=sorted(G);C.update(zip(GG,[10+x for x in mc(GG,5)]));w=dict(id=rec['id'],colours=[C[t] for t in L],W6plus=sum(d0[w]>=6 for w in W),W7=sum(d0[w]==7 for w in W),special_matchings=M);verify(rec,w);return w
if __name__=='__main__':
 for line in Path(sys.argv[1]).read_text().splitlines():print(json.dumps(produce(json.loads(line)),separators=(',',':')))
