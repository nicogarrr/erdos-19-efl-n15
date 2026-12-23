from integrated_45 import *
from itertools import combinations

def package(T):
 H=sorted(t for t in T if t[0] in A and t[1] in W);E=sorted(t for t in T if t[1] in A and t[2] in W);P=sorted(t for t in T if t[2] in A);Q=sorted(t for t in T if t[0] in W);rows=[[] for a in A]
 for t in H:rows[t[0]].append(t)
 u,v=E;contacts={u[2],v[2]};ex=set(u[:2])|set(v[:2]);vac={a for a in A if not rows[a]};single={a for a in A if len(rows[a])==1 and a not in ex};D=()
 if len(rows[0])>=2 and not all(0 in z[:2] for z in E):
  if 0 in u[:2]:u,v=v,u
  D=(choices47(rows[0],u)[0],)
 F=[(u,*D),(v,)];B=[{x for t in f for x in t} for f in F]
 coreW=sorted(set(Q)|{e for e in combinations(sorted(W),2) if not any(set(e)<=set(t) for t in Q)}); Al=set(P)|{e for e in combinations(sorted(A),2) if not any(set(e)<=set(t) for t in (*E,*P))}
 G={e for e in product(sorted(A),sorted(W)) if not any(set(e)<=set(t) for t in (*H,*E))};Deg=degrees(G);W7={w for w in W if Deg[w]==7};richpure={w for t in Q for w in t};N=len(vac);ret=set(H)-set(D);i={e:j for j,e in enumerate(coreW)};comparison_marks=H if len(Q)==2 else ret
 guard=[(i[a[1:]],i[b[1:]]) for a,b in combinations(sorted(comparison_marks),2) if a[0]==b[0]]
 cs=cyclic_W(coreW,Q,guard) if len(Q)==2 else search_colors(coreW,guard)
 if cs is None:return 'W',dict(F=F)
 C=dict(zip(coreW,cs))
 for t in ret:C[t]=C.pop(t[1:])
 for t in D:C.pop(t[1:]);
 ban={a:{C[t] for t in ret if t[0]==a} for a in A};free={w:sorted(set(range(8))-{k for t,k in C.items() if w in t}) for w in W};cap=[4-sum(C[t]==k for t in ret) for k in range(8)]
 force7=(len(P)==6 and len(ret)==3 and len(rows[0])==3)
 co7= None
 for St in combinations(sorted(W),N):
  S=set(St);nc=len(S&contacts);W7left=len(W7-S)
  if nc>=len(contacts) or W7left>(1 if D else 2):continue
  if len(Q)>=3 and len(S&richpure)<N-1:continue
  if len(Q)==2 and len(S&richpure)<(4 if N==6 else 1):continue
  if force7 and not S-richpure:continue
  co7=min(S-richpure) if force7 else None;break
 else:return 'selector',dict(F=F,W7=sorted(W7),V=sorted(vac),Q=Q)
 ordW=sorted(S,key=lambda w:len(free[w])); cap1=cap[:]
 def paint(j,painted):
  if j==len(ordW):return painted
  w=ordW[j]
  for c in ([7] if w==co7 else free[w]):
   if cap1[c]<=0:continue
   assert c in free[w];cap1[c]-=1;r=paint(j+1,painted+[(w,c)]);cap1[c]+=1
   if r is not None:return r
  return None
 colorS=paint(0,[])
 if colorS is None:return 'W-Hall',dict(F=F,S=sorted(S),cap=cap,free=free)
 colorS.sort(key=lambda t:(t[0] not in contacts,t));unused=set(vac);R=[]
 for w,c in colorS:
  a=min(a for a in unused if (a,w) in G);unused.remove(a);G.remove((a,w));C[a,w]=c;R.append((a,w,c));ban[a].add(c)
 GD=degrees(G);high7={w for w in W if GD[w]==7};high6={w for w in W if GD[w]==6};W8due=high7|set(sorted(high6-B[0])[:max(0,len(high6|high7)-4)]);assert len(W8due)==len(high7)+max(0,len(high6|high7)-4)
 A8,A9=vac-B[0],vac-B[1];
 for a in sorted(single):
  if len(A9)<5:A9.add(a)
  else:A8.add(a)
 m8=gmatch(G,B[0],A8,W8due)
 if m8 is None:return 'M8',dict(F=F,R=R,A=sorted(A8),W=sorted(W8due))
 G-=set(m8);Gm=degrees(G);A9={a for a in A9 if a in vac or Gm[a]>=6};W9due={w for w in W if Gm[w]>=6};m9=gmatch(G,B[1],A9,W9due)
 if m9 is None:return 'M9',dict(F=F,R=R,M8=m8,A=sorted(A9),W=sorted(W9due))
 G-=set(m9);assert max(degrees(G).values(),default=0)<=5
 AC=SATlines(Al,8,ban)
 if AC is None:return 'A',dict(F=F,R=R,M=[m8,m9],ban={a:sorted(c) for a,c in ban.items()})
 C.update(AC);C.update((t,8) for t in (*F[0],*m8));C.update((t,9) for t in (*F[1],*m9));rem=SATlines(G,5);assert rem is not None;C.update((t,c+10) for t,c in rem.items());verify(T,C)
 return 'pass',dict(F=F,M=[m8,m9],reserve=R,lines=list(C),colours=list(C.values()))
if __name__=='__main__':
 records=map(json.loads,sys.stdin);ok=Counter()
 for r in records:
  state,cert=package(list(map(tuple,r['triples'])));ok[state]+=1
  if len(sys.argv)<2 or (sys.argv[1]=='pass')==(state=='pass'):
   print(json.dumps(dict(id=r['id'],status=state,triples=r['triples'],**cert),separators=(',',':')),flush=True)
 print('result',dict(ok),file=sys.stderr)
