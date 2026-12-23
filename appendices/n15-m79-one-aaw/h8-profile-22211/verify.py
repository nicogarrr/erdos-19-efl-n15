from collections import defaultdict
from itertools import combinations,permutations
from pathlib import Path
from math import comb
import csv, json, sys
from core import bits,line_data,literal_packs,lines,proper,need

def a_tables(d):
 E,T,own=line_data(7,False,3); pack=literal_packs(T,own,3)
 V=(1,3,4,5,6); qq=list(combinations(V,2))
 for meth,filename in [('one-empty','h8-marked-a.tsv'),('one-single','h8-fallback-a.tsv'),('two','h8-double-a.tsv')]:
  domain={}
  for flag,doubles in [(0,{3,4,5}),(1,{1,3,4})]:
   for i,e in enumerate(qq):
    if meth=='one-empty':domain[(flag,)+e]=set(pack)
    if meth=='one-single':
     for s in (3,4,5,6):
      if s not in e or s in doubles:domain[(flag,)+e+(s,)]=set(pack)
    if meth=='two':
     for f in qq[i:]:
      if set(e)&set(f)<=doubles:domain[(flag,)+e+f]=set(pack)
  ok=0
  for row in (d/filename).read_text().splitlines():
   *k,P,C=row.split();key=tuple(map(int,k));P=int(P)
   need(key in domain and P in domain[key],'A configuration duplicate or outside domain');domain[key].remove(P)
   L,_=lines(P,1,E,T,own); c,use=proper(L,C,7);need(c[0]==7,'A marked colour wrong')
   which=key[0]; doubles={3,4,5} if which==0 else {1,3,4}
   fuse=[key[1:3]]+([key[3:5]] if meth=='two' else [])
   special=2 if meth=='one-empty' else key[3] if meth=='one-single' else None
   if special is not None:need(not use[special]>>7&1,'missing A special vacancy')
   j=len(fuse)
   for v in range(1,7):
    if meth=='one-empty' and v==2:continue
    n=1+(v in doubles)-(meth=='one-single' and v==special)
    for i,F in enumerate(fuse):
     if v in F:need(not use[v]>>i&1,'missing A merged vacancy');n-=1
    need(n>=0,'A matching asks for too many slots')
    for _ in range(n):need(not use[v]>>j&1,'missing A ordinary vacancy');j+=1
   need(j==7,'wrong A ordinary palette size');ok+=1
  need(not any(domain.values()),'A coverage incomplete')
  print('A',meth,ok)

def masks_and_maps():
 E,T,ow=line_data(8,True); I={e:i for i,e in enumerate(E)}
 maps=[]
 for a in permutations(range(3)):
  for b in permutations(range(3,8)):
   p=a+b;maps.append(tuple(1<<I[sum(1<<p[i] for i in bits(e))] for e in E))
 return E,T,ow,maps

def w_tables(d):
 E,T,ow,G=masks_and_maps(); seen=set(); unrooted={}; owners=ow[T[0]]
 for row in (d/'h8-w-base.tsv').read_text().splitlines():
  q,h,P,M,n,_=row.split();q,h,P,M,n=map(int,(q,h,P,M,n))
  need((q,h,P)==(1,8,1) and M.bit_count()==8 and not M&owners,'W base geometry wrong')
  orb={sum(g[i] for i in bits(M)) for g in G}
  need(len(orb)==n and not orb&seen and all(not m&owners for m in orb),'W marked orbit wrong');seen|=orb
  unrooted[P,M]=lines(P,M,E,T,ow)[0]
 need(len(seen)==comb(25,8),'W mark coverage incomplete')
 print('W marked orbits',len(unrooted),'labelled denominator',len(seen))
 R=[defaultdict(set) for _ in range(3)]; ns=[]
 for kind,file,n in [(0,'h8-root-w.tsv',2),(1,'h8-fallback-w.tsv',3),(2,'h8-double-w.tsv',4)]:
  wits=0
  for row in (d/file).read_text().splitlines():
   P,M,w,*inds,C=row.split();P,M,w=map(int,(P,M,w));inds=tuple(map(int,inds));key=P,M,w
   need((P,M) in unrooted and 0<=w<8 and len(inds)==n and len(set(inds))==n and all(0<=i<8 for i in inds),'W rooted witness geometry wrong')
   needs_merges={tuple(sorted(inds[:2]))}
   if kind==2:needs_merges.add(tuple(sorted(inds[2:])))
   cols,use=proper(unrooted[P,M],C,8)
   got_merges={ij for ij in combinations(range(8),2) if cols[ij[0]]==cols[ij[1]]}
   need(got_merges==needs_merges and not use[w]>>7&1,'W equality or contact vacancy wrong')
   if kind==0:
    need(7 not in cols[:8] and any(v!=w and not use[v]>>7&1 for v in range(8)),'missing second special W vertex')
   else:
    if kind==1:need(cols[inds[2]]==7,'W marked singleton is not AAW colour')
    else:need(7 not in cols[:8],'AAW colour was used by a W mark')
    need(6 not in cols[:8] and any(not u>>6&1 for u in use),'missing ordinary W reserve')
   need(inds not in R[kind][key],'duplicate rooted W witness'); R[kind][key].add(inds);wits+=1
  ns.append(wits)
 # Independent direct enumeration, not the producer's recursive pairing enumeration.
 B=list(combinations(range(8),2)); opts=[]
 for triple in combinations(B,3):
  if len({i for part in triple for i in part})!=6:continue
  spare=[i for i in range(8) if all(i not in t for t in triple)]
  groups=triple+tuple((x,) for x in spare); idx={x:k for k,g in enumerate(groups) for x in g}
  opts.extend((idx,v) for v in range(5))
 need(len(opts)==2100,'row-assignment denominator wrong')
 easy=hard=checked=needs_double=0
 for P,M in unrooted:
  for w in range(8):
   key=P,M,w
   if len(R[0].get(key,()))>=4:
    need(key not in R[1] and key not in R[2],'unexpected fallback root');easy+=1;continue
   hard+=1
   for row,ep in opts:
    checked+=1
    if any(row[i]!=row[j] and row[d]!=ep for i,j,d in R[1].get(key,())):continue
    need(any(row[i]!=row[j] and row[u]!=row[v] for i,j,u,v in R[2].get(key,())),'exceptional root and row partition uncovered');needs_double+=1
 print('W roots ordinary/exceptional',easy,hard,'witnesses',ns)
 print('Exceptional row assignments',checked,'of which require two fusions',needs_double)

def literal(d):
 a=[r for r in csv.DictReader((d/'literal-input.tsv').open(),delimiter='\t') if r['id']=='z0-no-cut'];need(len(a)==1,'wrong literal source')
 T={tuple(sorted(t)) for t in json.loads(a[0]['13_literal_triples'])};P=set()
 for t in T:
  for p in combinations(t,2):need(p not in P,'literal input non-linear');P.add(p)
 need(len(P)==39 and all(1<=sum(v in t for t in T)<=5 for v in range(15)),'literal input band wrong')
 U=set(combinations(range(15),2))-P; expected=set()
 for A in combinations(range(15),7):
  S=set(A);aa=[];ww=[];p=0
  for t in T:
   V=S&set(t)
   if len(V)==2:aa.append(V)
   if len(V)==1:ww.extend(V)
   p+=len(V)==3
  if len(aa)==1 and len(ww)==8 and p==3 and sorted(ww.count(v) for v in set(ww))==[1,1,2,2,2] and len(set(ww)&aa[0])==1:expected.add(A)
 need(len(expected)==2,'literal cut match count wrong')
 for W in json.loads((d/'h8-literal.json').read_text()):
  A=tuple(W['A']);need(A in expected,'unrecognized literal cut');expected.remove(A);S=set(A)
  done=set(); use=[0]*15
  for L,c in W['small_palette']:
   L=tuple(L);need(L not in done and L in T|U and 0<=c<8,'literal line wrong');done.add(L)
   for v in L:need(not use[v]>>c&1,'literal colouring wrong');use[v]|=1<<c
  need(T<=done,'literal triple not covered'); remaining=U-done
  need(all(len(set(p)&S)==1 for p in remaining) and all(sum(v in l for l in remaining)<=7 for v in range(15)),'literal remainder not bipartite degree <=7')
 need(not expected,'literal h8 witness omitted')
 print('Literal z0 control: both eligible h=8 cuts verified.')

if __name__=='__main__':
 d=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
 a_tables(d);w_tables(d);literal(d);print('PASS: h=8, k=3, row multiset 22211, p/q=3/1, e=1.')
