from collections import Counter,defaultdict
from itertools import combinations,combinations_with_replacement,permutations
from pathlib import Path
from math import comb
import csv, json, sys
from core import bits,line_data,literal_packs,lines,proper,need

DOUBLES={0:{3,4,5},1:{0,3,4},2:{0,1,3}}
ROWS=(0,1,3,4,5,6)
PAIR9=list(combinations(range(9),2))

def a_tables(d):
 E,T,own=line_data(7,False,3); pack=literal_packs(T,own,2); qq=list(combinations(ROWS,2)); domains={}
 for ee,ds in DOUBLES.items():
  for m in (1,3):
   for G in combinations_with_replacement(qq,2 if m==1 else 3):
    if any(sum(v in pair for pair in G)>1+(v in ds) for v in ROWS):continue
    domains[ee,m,G]=set(pack)
 ct=Counter()
 for row in (d/'marked-a.tsv').read_text().splitlines():
  e,m,*g,s,P,C=row.split();e,m,P=map(int,(e,m,P)); G=tuple((int(x),int(y)) for x,y in zip(g[::2],g[1::2],strict=True));key=e,m,G
  need(key in domains and P in domains[key] and (s=='2' if m==1 else s=='None'),'A record outside required domain or duplicate');domains[key].remove(P)
  L,_=lines(P,1,E,T,own);cs,use=proper(L,C,7)
  need(cs[0]==7,'A mark colour wrong');need(m!=1 or not use[2]>>7&1,'missing A special reserve')
  slot=len(G)
  for v in range(7):
   if v==2 and m==1:continue
   n=1+(v in DOUBLES[e])
   for j,pair in enumerate(G):
    if v in pair:need(not use[v]>>j&1,'missing A fusion slot');n-=1
   need(n>=0,'too many shared slots');
   for _ in range(n):need(not use[v]>>slot&1,'missing A ordinary slot');slot+=1
  need(slot==7,'wrong A slot total');ct[m]+=1
 need(not any(domains.values()),'A witness omitted');print('A literal witnesses by mode',dict(sorted(ct.items())))

def w_tables(d):
 E,T,own=line_data(8,True); Eidx={e:i for i,e in enumerate(E)}; seen=set(); base={}; G=[]
 for a in permutations(range(3)):
  for b in permutations(range(3,8)):
   p=a+b;G.append(tuple(1<<Eidx[sum(1<<p[i] for i in bits(e))] for e in E))
 for row in (d/'h9-w-orbits.tsv').read_text().splitlines():
  M,n=map(int,row.split());need(0<=M<1<<28 and M.bit_count()==9 and not M&own[T[0]],'W bad marked geometry')
  orb={sum(g[i] for i in bits(M)) for g in G};need(len(orb)==n and not orb&seen and all(not m&own[T[0]] for m in orb),'W orbit overlap or size wrong');seen|=orb
  base[M]=lines(1,M,E,T,own)[0]
 need(len(seen)==comb(25,9),'W mark orbits incomplete')
 print('W orbits',len(base),'labelled denominator',len(seen))
 profiles=[sum(1<<i for i in x) for x in combinations(range(36),3) if len({v for i in x for v in PAIR9[i]})==6]
 need(len(profiles)==1260,'wrong A partition denominator'); total=(1<<len(profiles))-1; cache={}; coverage=defaultdict(lambda:[0,0]); raw=Counter(); distinct=set()
 for row in (d/'h9-root-w.tsv').read_text().splitlines():
  M,w,mode,pattern,dummy,C=row.split();M,w,mode,pattern=map(int,(M,w,mode,pattern));key=M,w,mode,pattern
  need(M in base and 0<=w<8 and mode in (1,3) and dummy=='-1' and 0<=pattern<1<<36 and key not in distinct,'rooted W witness domain or uniqueness wrong');distinct.add(key)
  F=[PAIR9[i] for i in bits(pattern)]; ends={v for p in F for v in p};need(len(F)==(2 if mode==1 else 3) and len(ends)==2*len(F),'W fused pairs share marks or count wrong')
  c,use=proper(base[M],C,8); eq={p for p in PAIR9 if c[p[0]]==c[p[1]]}; need(eq==set(F) and 7 not in c[:9] and not use[w]>>7&1,'W fusion blocks or marked AAW contact wrong')
  if mode==1:need(any(x!=w and not u>>7&1 for x,u in enumerate(use)),'missing second exterior for W colour 7')
  else:need(6 not in c[:9] and any(not u>>6&1 for u in use),'missing ordinary W reserve for three-fusion mode')
  if pattern not in cache:cache[pattern]=sum(1<<i for i,bad in enumerate(profiles) if not bad&pattern)
  coverage[M,w][mode==3]|=cache[pattern];raw[mode]+=1
 ea=0; exc=0; restored=0
 for M in base:
  for w in range(8):
   a,b=coverage[M,w]
   if a==total:ea+=1;need(not b,'spurious W repair')
   else:
    need(a|b==total,'W rooted row assignment uncovered');exc+=1;restored+=len(profiles)-a.bit_count()
 print('W roots ordinary/exceptional',ea,exc,'witnesses by mode',dict(sorted(raw.items())))
 print('Exceptional rooted partitions using the third-fusion option',restored)

def literal(d):
 rs=[r for r in csv.DictReader((d/'literal-input.tsv').open(),delimiter='\t') if r['id']=='z0-no-cut'];need(len(rs)==1,'wrong literal source')
 T={tuple(sorted(t)) for t in json.loads(rs[0]['13_literal_triples'])};P=set()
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
  if len(aa)==1 and len(ww)==9 and p==2 and sorted(ww.count(v) for v in set(ww))==[1,1,1,2,2,2] and len(set(ww)&aa[0])==2:expected.add(A)
 need(len(expected)==7,'literal cut match count wrong')
 for W in json.loads((d/'literal-h9.json').read_text()):
  A=tuple(W['A']);need(A in expected,'unrecognized literal cut');expected.remove(A);S=set(A)
  done=set(); use=[0]*15
  for L,c in W['small_palette']:
   L=tuple(L);need(L not in done and L in T|U and 0<=c<8,'literal line wrong');done.add(L)
   for v in L:need(not use[v]>>c&1,'literal colouring wrong');use[v]|=1<<c
  need(T<=done,'literal triple not covered'); remaining=U-done
  need(all(len(set(p)&S)==1 for p in remaining) and all(sum(v in l for l in remaining)<=7 for v in range(15)),'literal remainder not bipartite degree <=7')
 need(not expected,'literal h9 witness omitted')
 print('Literal z0 control: all seven eligible h=9 cuts verified.')

if __name__=='__main__':
 d=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
 a_tables(d);w_tables(d);literal(d);print('PASS: h=9, k=3, row multiset 222111, p/q=2/1, e=2.')
