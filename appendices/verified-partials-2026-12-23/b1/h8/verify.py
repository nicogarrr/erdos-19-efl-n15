dp_ns={}
exec('from itertools import combinations as C, permutations as P\nA=range(7); W=range(8)\ndef bm(t): return sum(1<<x for x in t)\ndef pm(t): return sum(1<<(8*i+j) for i,j in C(sorted(t),2))\nAT=[t for t in C(A,3) if not {0,1}<=set(t)]\nprofiles=set(); AAA=[]\ndef da(i,used,sel,d):\n p=len(sel); profiles.add((p,tuple(sorted(d[:2])+sorted(d[2:]))))\n if p==4 and tuple(d)==(1,1,2,2,2,2,2): AAA.append(tuple(sel))\n for j in range(i,len(AT)):\n  t=AT[j]; m=pm(t)\n  if used&m: continue\n  dd=d.copy()\n  for x in t: dd[x]+=1\n  da(j+1,used|m,sel+[t],dd)\nda(0,0,[],[0]*7)\nassert len(profiles)==27 and len(AAA)==60\nout=[set() for _ in range(13)]\nfor p,a in profiles:\n O=[]\n for contact in (True,False):\n  opts=[]\n  for M in range(128):\n   if contact and M&3: continue\n   b=M.bit_count()\n   if all(a[x]+b-((M>>x)&1)-int((x<2)!=contact)!=1 for x in A): opts.append((M,b,(7-b)//2))\n  O.append(opts)\n S=set(O[0])\n for _ in range(7): S={(s^m,b+c,d+e) for s,b,d in S for m,c,e in O[1] if b+c<=24}\n for s,b,d in S:\n  if s or b%2: continue\n  h=b//2; q=12-h-p\n  if 0<=q<=8 and 3*q<=d and 3*q+h<=28: out[h].add((p,a))\nassert [len(x) for x in out]==[0,0,1,1,4,11,17,16,16,15,9,3,1]\nassert out[2]==out[3]=={(4,(1,1,2,2,2,2,2))}\n',dp_ns)
out=dp_ns["out"]
from itertools import combinations as C
A=range(7); W=range(8); WP=list(C(W,2)); pi={p:1<<i for i,p in enumerate(WP)}
def bm(t): return sum(1<<x for x in t)
def pm(t): return sum(pi[p] for p in C(sorted(t),2))
AT=[t for t in C(A,3) if not {0,1}<=set(t)]
PROF=[(4,(2,2,0,2,2,2,2)),(6,(2,2,2,3,3,3,3)),(5,(2,2,2,2,2,2,3)),(4,(1,1,2,2,2,2,2))]
def aaa(p,a):
 sol=[]
 def rec(i,used,sel,d):
  if len(sel)==p:
   if tuple(d)==a: sol.append(tuple(sel))
   return
  for j in range(i,len(AT)):
   t=AT[j]; m=pm(t)
   if used&m: continue
   dd=d.copy()
   for x in t: dd[x]+=1
   if all(x<=y for x,y in zip(dd,a)): rec(j+1,used|m,sel+[bm(t)],dd)
 rec(0,0,[],[0]*7); return sol
def matrices(p,a):
 O=[]
 for contact in (True,False):
  opts=[]
  for M in range(128):
   if contact and M&3: continue
   b=M.bit_count()
   if all(a[x]+b-((M>>x)&1)-int((x<2)!=contact)!=1 for x in A):opts.append((M,b,(7-b)//2))
  O.append(opts)
 def rec(k,lo,s,b,d,arr):
  if k==7:
   if s==0 and b==8 and 3*(8-p)<=d: yield tuple(arr)
   return
  for j in range(lo,len(O[1])):
   m,c,e=O[1][j]
   if b+c<=8: yield from rec(k+1,j,s^m,b+c,d+e,arr+[m])
 for m,b,d in O[0]: yield from rec(0,0,m,b,d,[m])
def pairings(S):
 if not S: yield ();return
 for i,x in enumerate(S[1:],1):
  for r in pairings(S[1:i]+S[i+1:]):yield ((S[0],x),)+r
def marksets(M):
 def rec(x,occ,tr):
  if x==7: yield occ,tuple(tr);return
  S=[w for w in W if M[w]>>x&1]
  for ps in pairings(S):
   mask=sum(pi[p] for p in ps)
   if not mask&occ: yield from rec(x+1,occ|mask,tr+[bm((x,i+7,j+7)) for i,j in ps])
 yield from rec(0,0,[])
AC2=[127^bm(a) for a in C(A,2)]
T=[(pm(t),bm(t)) for t in C(W,3)]; Q=[(m|n,s,t) for (m,s),(n,t) in C(T,2) if not m&n]
assert len(Q)==1120
B=[0]*28; V={bm(w):[0,0,0] for w in C(W,3)}
for i,(m,s,t) in enumerate(Q):
 bit=1<<i
 for j in range(28):
  if m>>j&1:B[j]|=bit
 for w,v in V.items():v[int((w&s).bit_count()==2)+int((w&t).bit_count()==2)]|=bit
ALL=(1<<len(Q))-1
AC3=sorted(bm(a) for a in C(A,4))
from functools import lru_cache
PROF5=[(int(p),tuple(map(int,a))) for p,a in (x.split(':') for x in ['4:2202222','5:2212233','6:2223333','4:2211222','5:2222223','4:1211223','5:1222233','4:1212222','3:0211122','4:0222222','4:1122222'])]
# Audit separately against r1swap.py DP output[5].
def matrices5(p,a):
 O=[]
 for contact in (True,False):
  opts=[]
  for M in range(128):
   if contact and M&3:continue
   b=M.bit_count()
   if all(a[x]+b-((M>>x)&1)-int((x<2)!=contact)!=1 for x in A):opts.append((M,b,(7-b)//2))
  O.append(opts)
 O[1].sort(key=lambda z:(z[1],z[0]))
 def rec(k,lo,s,b,d,arr):
  if k==7:
   if s==0 and b==10 and 3*(7-p)<=d:yield tuple(arr)
   return
  for j in range(lo,len(O[1])):
   m,c,e=O[1][j]
   if b+c*(7-k)>10:break
   yield from rec(k+1,j,s^m,b+c,d+e,arr+[m])
 for m,b,d in O[0]:yield from rec(0,0,m,b,d,[m])
@lru_cache(None)
def owner_options(at,U,V,has0):
 both=U&V;r1=r2=False;forbid=0
 for ac in AC2:
  r=sum((ac&t).bit_count()==2 for t in at)+(ac&U).bit_count()+(ac&V).bit_count()+int((ac&3).bit_count()+has0==2)
  r1|=r==1;r2|=r==2
  for x in A:
   if both>>x&1 and r+(-2 if ac>>x&1 else 1)==2:forbid|=1<<x
 return both&~forbid,r1 and r2
def matrices6(p,a):
 O=[]
 for contact in (True,False):
  opts=[]
  for M in range(128):
   if contact and M&3:continue
   b=M.bit_count()
   if all(a[x]+b-((M>>x)&1)-int((x<2)!=contact)!=1 for x in A):opts.append((M,b,(7-b)//2))
  O.append(opts)
 O[1].sort(key=lambda z:(z[1],z[0]))
 def rec(k,lo,s,b,d,arr):
  if k==7:
   if s==0 and b==12 and 3*(6-p)<=d:yield tuple(arr)
   return
  for j in range(lo,len(O[1])):
   m,c,e=O[1][j]
   if b+c*(7-k)>12:break
   yield from rec(k+1,j,s^m,b+c,d+e,arr+[m])
 for m,b,d in O[0]:yield from rec(0,0,m,b,d,[m])
from itertools import permutations
from collections import Counter
T=[(pm(t),bm(t)) for t in C(W,3)]; V={bm(w):[0,0] for w in C(W,3)}
for j,(m,t) in enumerate(T):
 for w,v in V.items():v[int((w&t).bit_count()==2)]|=1<<j
AC3=sorted(bm(a) for a in C(A,4))
@lru_cache(None)
def row_options(S):return [(sum(pi[t] for t in ps),tuple(pi[t].bit_length()-1 for t in ps)) for ps in pairings([w for w in W if S>>w&1])]
def filtered(M,at):
 allow=[];forced=0
 for j,(u,v) in enumerate(WP):
  m,f=owner_options(at,min(M[u],M[v]),max(M[u],M[v]),u==0)
  allow.append(m)
  if f:
   forced|=1<<j
   if not m:return
 rows=[]
 for x in A:
  S=bm(w for w in W if M[w]>>x&1)
  rows.append([(m,ls) for m,ls in row_options(S) if all(allow[j]>>x&1 for j in ls)])
  if not rows[-1]:return
 def rec(x,occ,tr):
  if x==7:
   if not forced&~occ:yield occ,tuple(tr)
   return
  for m,ls in rows[x]:
   if not m&occ:yield from rec(x+1,occ|m,tr+[bm((x,WP[j][0]+7,WP[j][1]+7)) for j in ls])
 yield from rec(0,0,[])
def degree_group(a):
 return [(u,1-u,*q) for u in (0,1) for q in permutations(range(2,7)) if all(a[x]==a[pp] for x,pp in enumerate((u,1-u,*q))) ]
def permat(t,p):return bm(p[x] for x in A if t>>x&1)
def canon(at,G):return min(tuple(sorted(permat(t,p) for t in at)) for p in G)
def clear_q1(at,occ,ts):
 live=sum(1<<j for j,(m,t) in enumerate(T) if not m&occ);tr=[131,*at,*ts];checks=0
 for w in sorted(V):
  for ac in AC3:
   r=sum(((ac|(w<<7))&t).bit_count()==2 for t in tr);checks+=1
   if r in (1,2):live&=~V[w][2-r]
   if not live:return checks
 assert False, (at,occ,ts,live)
@lru_cache(None)
def owner_options7(at,U,V,has0,q0):
 both=U&V;r1=r2=False;forbid=0
 for ac in AC2:
  r=sum((ac&t).bit_count()==2 for t in at)+(ac&U).bit_count()+(ac&V).bit_count()+int((ac&3).bit_count()+has0==2)
  r1|=r==1;r2|=r==2
  for x in A:
   if both>>x&1 and r+(-2 if ac>>x&1 else 1)==2:forbid|=1<<x
 return both&~forbid,r2 if q0 else r1 and r2
def matrices6(p,a):
 O=[]
 for contact in (True,False):
  opts=[]
  for M in range(128):
   if contact and M&3:continue
   b=M.bit_count()
   if all(a[x]+b-((M>>x)&1)-int((x<2)!=contact)!=1 for x in A):opts.append((M,b,(7-b)//2))
  O.append(opts)
 O[1].sort(key=lambda z:(z[1],z[0]))
 def rec(k,lo,s,b,d,arr):
  if k==7:
   if s==0 and b==12 and 3*(6-p)<=d:yield tuple(arr)
   return
  for j in range(lo,len(O[1])):
   m,c,e=O[1][j]
   if b+c*(7-k)>12:break
   yield from rec(k+1,j,s^m,b+c,d+e,arr+[m])
 for m,b,d in O[0]:yield from rec(0,0,m,b,d,[m])
def matrices7(p,a,at):
 O=[]
 for contact in (True,False):
  opts=[]
  for M in range(128):
   if contact and M&3:continue
   b=M.bit_count()
   if all(a[x]+b-((M>>x)&1)-int((x<2)!=contact)!=1 for x in A):opts.append((M,b,(7-b)//2))
  O.append(opts)
 O[1].sort(key=lambda z:(z[1],z[0]))
 def rec(k,lo,s,b,d,arr,force):
  if k==7:
   if s==0 and b==16 and 3*(4-p)<=d: yield tuple(arr),force
   return
  for i in range(lo,len(O[1])):
   m,c,e=O[1][i]
   if b+c*(7-k)>16:break
   if (s^m).bit_count()>16-b-c:continue
   f=force;good=True
   for j,u in enumerate(arr):
    allow,must=owner_options7(at,min(u,m),max(u,m),j==0,p==4)
    if must:
     if not allow:good=False;break
     f|=pi[(j,k+1)]
   if not good or f.bit_count()>8:continue
   yield from rec(k+1,i,s^m,b+c,d+e,arr+[m],f)
 for m,b,d in O[0]:yield from rec(0,0,m,b,d,[m],0)
def filtered7(M,at,p):
 allow=[];forced=0
 for j,(u,v) in enumerate(WP):
  m,f=owner_options7(at,min(M[u],M[v]),max(M[u],M[v]),u==0,p==4)
  allow.append(m)
  if f:
   forced|=1<<j
   if not m:return
 rows=[]
 for x in A:
  S=bm(w for w in W if M[w]>>x&1)
  rows.append([(m,ls) for m,ls in row_options(S) if all(allow[j]>>x&1 for j in ls)])
  if not rows[-1]:return
 def rec(x,occ,tr):
  if x==7:
   if not forced&~occ:yield occ,tuple(tr)
   return
  for m,ls in rows[x]:
   if not m&occ:yield from rec(x+1,occ|m,tr+[bm((x,WP[j][0]+7,WP[j][1]+7)) for j in ls])
 yield from rec(0,0,[])
loexpect={(int(p),tuple(map(int,a))):(b,f,c) for p,a,b,f,c in [(0,'0000000',3647,0,0),(2,'0201111',1215,0,0),(3,'1211112',0,0,0),(3,'0211122',24635,56,72),(3,'1101222',40,0,0),(3,'1111122',1472,0,0),(3,'0111222',0,0,0),(2,'0111111',0,0,0),(2,'0011112',397,0,0)]}
hiexpect={(int(p),tuple(map(int,a))):(b,r,f,c) for p,a,b,r,f,c in [(4,'2202222',8280,1100,61,102),(4,'2211222',84871,42593,64,81),(4,'1211223',6993,6993,0,0),(4,'1212222',16768,12679,0,0),(4,'0222222',8916,2285,1190,48),(4,'1112223',3049,1556,0,0),(4,'1122222',4280,1097,0,0)]}
assert len(out[8])==16 and set(out[8])==set(loexpect)|set(hiexpect)
for p,a in sorted(out[8]):
 AA=aaa(p,a); G=degree_group(a);AR={}
 for at in AA:AR.setdefault(canon(at,G),at)
 base=mr=found=maxchecks=0
 for at in AR.values():
  if p==4:
   Stab=[g for g in G if sorted(permat(t,g) for t in at)==sorted(at)];MP=[[permat(m,g) for m in range(128)] for g in Stab]
   cuts=[]
   for n in (3,4,5,6,7):
    for w in range(256):
     if w.bit_count()!=n:continue
     for ac in range(128):
      if ac.bit_count()!=7-n:continue
      s=ac|(w<<7);b=sum((s&t).bit_count()==2 for t in [131,*at])
      if b<=2:cuts.append((n,s,b))
  for M,force in matrices7(p,a,at):
   base+=1
   if p==4:
    k=','.join(map(str,M))
    if any(k>','.join(map(str,(mp[M[0]],*sorted((mp[m] for m in M[1:]),key=lambda m:(m.bit_count(),m))))) for mp in MP):continue
    mr+=1
   for occ,ts in filtered7(M,at,p):
    found+=1
    if p<4:
     assert p==3;maxchecks=max(maxchecks,clear_q1(at,occ,ts))
    else:
     i,n=next((i,n) for i,(n,s,b) in enumerate(cuts,1) if b+sum((s&t).bit_count()==2 for t in ts)==2)
     assert n==3;maxchecks=max(maxchecks,i)
  owner_options7.cache_clear()
 result=(base,mr,found,maxchecks) if p==4 else (base,found,maxchecks)
 print(p,a,result,flush=True)
 assert result==(hiexpect if p==4 else loexpect)[(p,a)]
