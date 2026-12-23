import json,sys,random
from pathlib import Path
from collections import Counter
from itertools import combinations,product
from pysat.solvers import Cadical195
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from search_h11k6 import gen
from h8_adv import pure
from wstress import search_colors
A=set(range(7));W=set(range(7,15));V=A|W
ALL=set(combinations(range(15),2))

def gmatch(G,ban,X,Y):
 if (X|Y)&ban:return None
 AA=A-ban;WB=W-ban;opts={a:{w for x,w in G if x==a and w in WB} for a in AA};order=sorted(AA,key=lambda a:(a not in X,len(opts[a]),a))
 def rec(i,used,wait,out):
  if i==len(order):return out if not wait else None
  if len(wait)>len(order)-i:return None
  a=order[i]
  if a not in X:
   m=rec(i+1,used,wait,out)
   if m is not None:return m
  for w in sorted(opts[a]-used,key=lambda w:(w not in wait,w)):
   m=rec(i+1,used|{w},wait-{w},out+[(a,w)])
   if m is not None:return m
  return None
 return rec(0,set(),set(Y),[])

def degrees(E):return Counter(x for e in E for x in e)

def SATlines(G,colors,pre=None):
 graph=sorted(G);X=[[i*colors+j+1 for j in range(colors)] for i,t in enumerate(graph)];CN=list(X)
 for x in X:CN.extend((-a,-b) for a,b in combinations(x,2))
 for i,j in combinations(range(len(graph)),2):
  if set(graph[i])&set(graph[j]):CN.extend((-a,-b) for a,b in zip(X[i],X[j]))
 if pre:
  CN.extend((-x[c],) for t,x in zip(graph,X) for c in set().union(*(pre[a] for a in t)))
 with Cadical195(bootstrap_with=CN) as s:
  if not s.solve():return None
  return {graph[(x-1)//colors]:(x-1)%colors for x in s.get_model() if x>0}

def verify(T,C):
 oc={e for t in T for e in combinations(t,2)}; assert len(oc)==39 and len(T)==13
 assert set(C)==set(T)|(ALL-oc) and len(C)==79 and all(0<=k<15 for k in C.values());assert max(Counter((v,c) for s,c in C.items() for v in s).values())==1

def normal(T):
 H=sorted(t for t in T if t[0] in A and t[1] in W);E=[t for t in T if t[1] in A and t[2] in W];P=[t for t in T if t[2] in A];Q=[t for t in T if t[0] in W];rows=[[] for a in A]
 for t in H:rows[t[0]].append(t)
 prof=''.join(str(len(r)) for r in rows)
 assert prof in ('2221000','3211000','4111000') and len(E)==2 and len(P)+len(Q)==4
 u,v=sorted(E);contacts={u[2],v[2]};ex=set(u[:2])|set(v[:2]);vac={4,5,6};single={a for a in range(4) if len(rows[a])==1 and a not in ex};df=[(),()]
 if prof=='3211000':
  a=1 if all(0 in e[:2] for e in E) else 0
  if a in u[:2]:u,v=v,u
  df[0]=(next(t for t in rows[a] if u[2] not in t),)
 if prof=='4111000':
  m=[t for t in rows[0] if not (contacts&set(t))]; assert len(m)>=2;df[0],df[1]=(m[0],),(m[1],)
 F=[(u,*df[0]),(v,*df[1])];ret=set(H)-set(df[0])-set(df[1]); Wg={t for t in T if set(t)<=W}|{e for e in combinations(sorted(W),2) if not any(set(e)<=set(t) for t in Q)}
 Al=set(P)|{e for e in combinations(sorted(A),2) if not any(set(e)<=set(t) for t in (*E,*P))}
 G={e for e in product(sorted(A),sorted(W)) if not any(set(e)<=set(t) for t in (*H,*E))};D=degrees(G)
 B=[{x for t in f for x in t} for f in F];h7={w for w in W if D[w]==7};h6={w for w in W if D[w]==6};wc=len(h6|h7); nr=[vac-B[0],vac-B[1]];tr=[]
 if prof=='4111000':
  w0=h6&B[1];w1=h6&B[0];assert not h7 and not w0&w1
  for w in sorted(h6-w0-w1):(w0 if len(w0)<3 else w1).add(w)
  for a in sorted(single):(nr[0] if len(nr[0])<3 else nr[1]).add(a)
 elif prof=='3211000':
  e=sorted(h6-B[0]);w0=h7|set(e[:max(0,wc-4)]);w1=None;nr[1]|=single
 else:
  w0=set(sorted(h6)[:3]) if wc==6 else h6|h7;w1=None;nr[0]|=single
 m8=gmatch(G,B[0],nr[0],w0)
 if m8 is None:return 'M8',dict(F=F,demands=[sorted(nr[0]),sorted(w0)])
 G-=set(m8);D1=degrees(G);w1={w for w in W if D1[w]>=6};nr[1]={a for a in nr[1] if a in vac or D1[a]>=6}
 m9=gmatch(G,B[1],nr[1],w1)
 if m9 is None:return 'M9',dict(F=F,M8=m8,demands=[sorted(nr[1]),sorted(w1)])
 G-=set(m9);D2=degrees(G);assert all(D2[a]==6 for a in vac) and max(D2[w] for w in W)<=5 and max(D2[a] for a in A-vac)<=5
 return 'normal',dict(F=F,M8=m8,M9=m9,G=G,AL=Al,WL=sorted(Wg),ret=ret,profile=prof, W6plus=wc)

def produce(T):
 st, Z=normal(T)
 if st!='normal':return st,Z
 F,M8,M9,G,AL,WL,ret,prof=[Z[t] for t in ('F','M8','M9','G','AL','WL','ret','profile')];i={e:j for j,e in enumerate(WL)};c=search_colors(WL,[(i[u[1:]],i[v[1:]]) for u,v in combinations(sorted(ret),2) if u[0]==v[0]])
 if c is None:return 'W',dict(F=F)
 C=dict(zip(WL,c))
 for t in ret:C[t]=C.pop(t[1:])
 for t in F[0][1:]+F[1][1:]:C.pop(t[1:]);
 ban={a:{C[t] for t in ret if t[0]==a} for a in A};helpW={w:set(range(8))-{k for t,k in C.items() if w in t} for w in W};cap=[4-sum(C[t]==k for t in ret) for k in range(8)];rs=[]
 nv={4,5,6}
 if prof=='2221000':
  s=next(t for t in ret if t[0]==3);kd=C[s];a,w=next((a,w) for a,w in sorted(G) if a in nv and w in s[1:]);assert kd not in helpW[w]
  k=min(helpW[w]);rs.append((a,w,k));cap[k]-=1;nv.remove(a)
 for a in sorted(nv):
  b={w for A,w,k in rs};w,k=next((w,k) for A,w in sorted(G) if A==a and w not in b for k in sorted(helpW[w]) if cap[k]>0)
  cap[k]-=1;rs.append((a,w,k))
 for a,w,k in rs:ban[a].add(k);G.remove((a,w));C[a,w]=k
 ca=SATlines(AL,8,ban)
 if ca is None:return 'A',dict(F=F,M=[M8,M9],reserve=rs,marks=sorted((t,C[t]) for t in ret),pure=sorted(t for t in T if t[2]<7),ban={a:sorted(c) for a,c in ban.items()})
 C.update(ca); C.update((t,8) for t in (*F[0],*M8)); C.update((t,9) for t in (*F[1],*M9)); rem=SATlines(G,5);assert rem is not None;C.update((e,k+10) for e,k in rem.items());verify(T,C)
 return 'pass',dict(F=F,M=[M8,M9],reserve=rs,lines=list(C),colours=list(C.values()),W6plus=Z['W6plus'])

def topology(T):
 E=[t for t in T if t[1] in A and t[2] in W];return 'a' if set(E[0][:2])&set(E[1][:2]) else 'w' if E[0][2]==E[1][2] else 'd'

def main():
 rng=random.Random(8308);ct=Counter();saved={};m=int(sys.argv[1]);mode=sys.argv[2] if len(sys.argv)>2 else 'full';profiles=('2221000','3211000','4111000'); unit=Counter()
 for j in range(m):
  p=j%5;q=4-p;prof=profiles[(j//5)%3]; typ='awd'[(j//15)%3]
  for _ in range(10000):
   B=gen(rng,tuple(map(int,prof)))
   if topology(B)!=typ:continue
   T=pure(rng,B,p,q)
   if T is not None:break
  else:print('unrealized',prof,p,typ,file=sys.stderr);continue
  st,z=normal(T) if mode=='hall' else produce(T);ct[st]+=1;k=(prof,p,typ,st);unit[k]+=1
  id=f'h7k3-{prof}-{p}-{typ}-{j:05d}'
  if st not in ('normal','pass') and k not in saved:
   saved[k]=True;print(json.dumps(dict(id=id,triples=T,status=st,witness=z)),flush=True)
  if st=='pass' and unit[k]<=4:
   with open('integrated-input.jsonl','a') as f:f.write(json.dumps(dict(id=id,triples=T),separators=(',',':'))+'\n')
   with open('integrated-witness.jsonl','a') as f:f.write(json.dumps(dict(id=id,**z),separators=(',',':'))+'\n')
 print(dict(ct), 'strata',len(unit),'size',min(unit.values(),default=0),file=sys.stderr)
if __name__=='__main__':main()
