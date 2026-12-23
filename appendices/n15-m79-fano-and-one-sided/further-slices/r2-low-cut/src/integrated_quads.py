from integrated_45 import *

def special(T):
 H=sorted(t for t in T if t[0] in A and t[1] in W);E=sorted(t for t in T if t[1] in A and t[2] in W);P=[t for t in T if t[2] in A];Q=[t for t in T if t[0] in W];rows=[[] for a in A]
 for t in H:rows[t[0]].append(t)
 prof=''.join(str(len(r)) for r in rows);p0=[int(v) for v in prof];h=sum(p0)
 u,v=E;contacts={u[2],v[2]};ex=set(u[:2])|set(v[:2]);vac={a for a in A if not p0[a]};single={a for a in A if p0[a]==1 and a not in ex};df=[(),()]
 kind=prof.rstrip('0')
 if kind in ('411','4','41','42'):
  M=[t for t in rows[0] if not contacts&set(t)];assert len(M)>=2;df=[(M[0],),(M[1],)]
 elif kind=='33':
  if 0 not in u[:2] and 1 not in v[:2]:df=[(choices47(rows[0],u)[0],),(choices47(rows[1],v)[0],)]
  elif 1 not in u[:2] and 0 not in v[:2]:df=[(choices47(rows[1],u)[0],),(choices47(rows[0],v)[0],)]
  else:
   a=next((a for a in (0,1) if a not in u[:2] and 1-a in ex),None)
   if a is None:u,v=v,u;a=next(a for a in (0,1) if a not in u[:2] and 1-a in ex)
   df[0]=(choices47(rows[a],u)[0],)
 elif kind[0] in '23' and not (h==4 and kind=='211'):
  aa=[i for i,r in enumerate(rows) if len(r)>=2]
  if aa and (0 not in u[:2] or 0 not in v[:2]):
   if 0 in u[:2]:u,v=v,u
   df[0]=(choices47(rows[0],u)[0],)
  elif len(aa)>1:
   a=next(i for i in aa[1:] if i not in u[:2] or i not in v[:2]);
   if a in u[:2]:u,v=v,u
   df[0]=(choices47(rows[a],u)[0],)
 F=[(u,*df[0]),(v,*df[1])];ret=set(H)-set(df[0])-set(df[1]);WL=sorted(set(Q)|{e for e in combinations(sorted(W),2) if not any(set(e)<=set(t) for t in Q)}); Al=set(P)|{e for e in combinations(sorted(A),2) if not any(set(e)<=set(t) for t in (*E,*P))}
 G={e for e in product(sorted(A),sorted(W)) if not any(set(e)<=set(t) for t in (*H,*E))};D=degrees(G);B=[{x for t in f for x in t} for f in F];h7={w for w in W if D[w]==7};h6={w for w in W if D[w]==6};wc=len(h6|h7); nr=[vac-B[0],vac-B[1]]
 if df[1]:
  w0=h6&B[1];w1=h6&B[0];assert not w0&w1
  for w in sorted(h6-w0-w1):(w0 if len(h7|w0)<3 else w1).add(w)
  w0|=h7
  for a in sorted(single):(nr[0] if len(nr[0])<4 else nr[1]).add(a)
 else:
  w0=h7|set(sorted(h6-B[0])[:max(0,wc-4)])
  assert len(w0)==len(h7)+max(0,wc-4),(T,prof,wc,h7,h6,B)
  for a in sorted(single):
   m=1 if len(nr[1])<5 else 0
   nr[m].add(a)
 m8=gmatch(G,B[0],nr[0],w0)
 if m8 is None:return 'M8',dict(F=F,demands=[sorted(nr[0]),sorted(w0)])
 G-=set(m8);D1=degrees(G);w1={w for w in W if D1[w]>=6};nr[1]={a for a in nr[1] if a in vac or D1[a]>=6}; m9=gmatch(G,B[1],nr[1],w1)
 if m9 is None:return 'M9',dict(F=F,M8=m8,demands=[sorted(nr[1]),sorted(w1)])
 G-=set(m9);D2=degrees(G);assert all(D2[a]==6 for a in vac) and max(D2[w] for w in W)<=5 and max(D2[a] for a in A-vac)<=5
 return 'normal',dict(F=F,M8=m8,M9=m9,G=G,AL=Al,WL=WL,ret=ret,profile=prof, W6plus=wc, Q=Q, contacts=contacts,vac=vac)


def cyclic_W(WL,Q,guard):
 # Uniform finite labels plus an infinity for the standard cyclic K8 factor.
 assert len(Q)<=2
 if len(Q)==2 and set(Q[0])&set(Q[1]):
  a=next(iter(set(Q[0])&set(Q[1])));b,c=sorted(set(Q[0])-{a});e,f=sorted(set(Q[1])-{a});rows=[tuple(sorted((a,b))),tuple(sorted((a,c))),tuple(sorted((e,f)))];
 else:rows=None
 for p in permutations(range(8)):
  def col(t):
   u,v=(p[w-7] for w in t)
   return v if u==7 else u if v==7 else 4*(u+v)%7
  if rows:
   hue=col(rows[2]);
   if hue not in {col(rows[0]),col(rows[1])}:continue
  else:hue=7
  if any(col(WL[i])==col(WL[j]) for i,j in guard):continue
  out=[col(t) if len(t)==2 else hue if rows and t==Q[1] else 7 for t in WL]
  assert len(set((v,c) for t,c in zip(WL,out) for v in t))==sum(map(len,WL))
  return out
 return None

def reserve(G,free,cap,vac,guard,contacts=(),pre=(),minimum=0):
 V={a:sorted((w,c) for b,w in G if b==a and w not in contacts for c in free[w] if cap[c]) for a in vac}; order=sorted(vac,key=lambda a:len(V[a]));
 def rec(i,used,rs):
  if i==len(order):return None if (guard and len({t[2] for t in rs})==1) or len(set(pre)|{t[2] for t in rs})<minimum else rs
  a=order[i]
  for w,c in V[a]:
   if w in used or not cap[c]:continue
   cap[c]-=1;m=rec(i+1,used|{w},rs+[(a,w,c)]);cap[c]+=1
   if m is not None:return m
  return None
 return rec(0,set(),[])

def produce45(T):
 st,Z=special(T)
 if st!='normal':return st,Z
 F,M8,M9,G,AL,WL,ret,prof,Q,contacts,vac=[Z[t] for t in ('F','M8','M9','G','AL','WL','ret','profile','Q','contacts','vac')];i={e:j for j,e in enumerate(WL)};guard=[(i[u[1:]],i[v[1:]]) for u,v in combinations(sorted(ret),2) if u[0]==v[0]]
 p=sum(t[2]<7 for t in T);ret_profile=''.join(map(str,sorted([sum(t[0]==a for t in ret)+(a in vac) for a in A],reverse=True)));p6=p==6 and ret_profile in ('2211111','3111111')
 if p6 and ret_profile=='2211111':
  assert prof=='3200000' and len(Q)==0
  t=F[0][1]; assert t[0]==0
  guard=sorted(set(guard)|{tuple(sorted((i[t[1:]],i[u[1:]]))) for u in ret if u[0]==0})
 cu=cyclic_W(WL,Q,guard) if p6 or (len(vac)>=5 and len(Q)<=2) else search_colors(WL,guard)
 if cu is None:return 'W',dict(F=F)
 C=dict(zip(WL,cu))
 for t in ret:C[t]=C.pop(t[1:])
 for t in F[0][1:]+F[1][1:]:C.pop(t[1:]);
 ban={a:{C[t] for t in ret if t[0]==a} for a in A};helpW={w:set(range(8))-{k for t,k in C.items() if w in t} for w in W};cap=[4-sum(C[t]==k for t in ret) for k in range(8)];guardR=(len(vac)==4 and len(ret)==6 and max(map(len,ban.values()))==2 and sum(len(x)==2 for x in ban.values())==3)
 selG=G
 if len(vac)==6:
  pureW={v for t in Q for v in t};exposed={w for f in F for t in f[1:] for w in t[1:]}; assert len(exposed)==4 and not exposed&contacts
  for S0 in combinations(sorted(W),6):
   S=set(S0);
   if len(S&contacts)>=len(contacts):continue
   if len(Q)>=3 and len(S&pureW)<5:continue
   if len(Q)<=2 and not exposed<=S:continue
   selG={(a,w) for a,w in G if w in S};break
  else:return 'selector',dict(F=F,Q=Q)
 rs=reserve(selG,helpW,cap,vac,guardR,contacts if len(vac)==5 else (), [C[t] for t in ret],4 if p6 else 0)
 if rs is None:return 'reserve',dict(F=F,M=[M8,M9],C=list(C.items()),capacity=cap,free={v:sorted(x) for v,x in helpW.items()})
 for a,w,k in rs:ban[a].add(k);G.remove((a,w));C[a,w]=k
 ca=SATlines(AL,8,ban)
 if ca is None:return 'A',dict(F=F,M=[M8,M9],reserve=rs,marks=sorted((t,C[t]) for t in ret),pure=sorted(t for t in T if t[2]<7),ban={a:sorted(c) for a,c in ban.items()})
 C.update(ca); C.update((t,8) for t in (*F[0],*M8)); C.update((t,9) for t in (*F[1],*M9)); rem=SATlines(G,5);assert rem is not None;C.update((e,k+10) for e,k in rem.items());verify(T,C)
 return 'pass',dict(F=F,M=[M8,M9],reserve=rs,lines=list(C),colours=list(C.values()),W6plus=Z['W6plus'])


PACKS={4:('4000000',),5:('4100000',),6:('4200000',)}

def main():
 rng=random.Random(8644);ct=Counter();saved={};rep=int(sys.argv[1]);mode=sys.argv[2] if len(sys.argv)>2 else 'full';unit=Counter();stage=Counter();gfail=Counter()
 for h, profiles in PACKS.items():
  for prof in profiles:
   for p in range(min(13-h-2,6)+1):
    q=13-h-2-p
    if len(sys.argv)>3 and p!=6:continue
    for typ in 'awd':
     if p==6 and typ!='a':continue
     for j in range(rep):
      for trials in range(1000):
       B=gen(rng,tuple(map(int,prof)))
       if topology(B)!=typ:continue
       T=pure(rng,B,p,q)
       if T is not None:break
      else:gfail[prof,p,typ]+=1;continue
      st,z=special(T) if mode=='hall' else produce45(T);ct[st]+=1;k=(prof,p,typ,st);unit[k]+=1;stage[h,st]+=1
      id=f'hle6-{prof}-{p}-{typ}-{j:03d}'
      if st not in ('normal','pass') and k not in saved:
       saved[k]=True;print(json.dumps(dict(id=id,triples=T,status=st,witness=z)),flush=True)
      if st=='pass' and unit[k]<=2:
       with open('hle6-quad-control-input.jsonl','a') as f:f.write(json.dumps(dict(id=id,triples=T),separators=(',',':'))+'\n')
       with open('hle6-quad-control-witness.jsonl','a') as f:f.write(json.dumps(dict(id=id,**z),separators=(',',':'))+'\n')
 for k in sorted(unit):print(k,unit[k],file=sys.stderr)
 print('FAILGEN',dict(gfail),file=sys.stderr);print('RESULT',dict(ct),'strata',len(unit),'size',min(unit.values(),default=0),'stages',dict(stage),file=sys.stderr)
if __name__=='__main__':main()
