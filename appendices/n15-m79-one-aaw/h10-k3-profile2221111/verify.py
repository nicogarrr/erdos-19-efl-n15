from collections import Counter,defaultdict
from itertools import combinations,combinations_with_replacement,permutations
from pathlib import Path
from math import comb
import csv, json, sys
from core import bits,line_data,literal_packs,lines,proper,need

DOUBLES={0:{2,3,4},1:{0,2,3},2:{0,1,2}}
PAIR10=list(combinations(range(10),2))

def a_tables(d):
 E,T,own=line_data(7,False,3); pack={p:literal_packs(T,own,p) for p in (1,2)}; qq=list(combinations(range(7),2));domains={};forms={}
 for ee,ds in DOUBLES.items():
  perms=[a+b for a in permutations((0,1)) for b in permutations((2,3,4,5,6)) if {(a+b)[v] for v in ds}==ds]
  raw={G for G in combinations_with_replacement(qq,3) if all(sum(v in P for P in G)<=1+(v in ds) for v in range(7))}; rest=set(raw); reps=set()
  while rest:
   G=min(rest);orb={tuple(sorted(tuple(sorted((p[x],p[y]))) for x,y in G)) for p in perms}
   need(orb<=rest,'A merger orbit overlap or outside domain');rest-=orb;reps.add(G)
  forms[ee]=(len(raw),len(reps))
  for p in (1,2):
   for G in reps:domains[(ee,p,G)]=set(pack[p])
 ct=Counter()
 for row in (d/'h10-marked-a.tsv').read_text().splitlines():
  e,p,*g,P,C=row.split();e,p,P=map(int,(e,p,P));G=tuple((int(x),int(y)) for x,y in zip(g[::2],g[1::2],strict=True));key=e,p,G
  need(key in domains and P in domains[key],'A record duplicate or outside domain');domains[key].remove(P)
  L,_=lines(P,1,E,T,own);cs,use=proper(L,C,7);need(cs[0]==7,'A mark colour wrong');i=3
  for v in range(7):
   n=1+(v in DOUBLES[e])
   for j,ma in enumerate(G):
    if v in ma:need(not use[v]>>j&1,'missing A fusion slot');n-=1
   need(n>=0,'too many A shared slots')
   for _ in range(n):need(not use[v]>>i&1,'missing A ordinary slot');i+=1
  need(i==7,'wrong A slot count');ct[e]+=1
 need(not any(domains.values()),'A witness omitted');print('A role merger profiles (labelled,orbits)',forms);print('A literal witnesses by AAW double-end count',dict(sorted(ct.items())))

def colour9(L,C,n):
 need(len(L)==len(C) and all(x in '012345678' for x in C),'invalid W 9-colour witness')
 cs=list(map(int,C));use=[0]*n
 for l,c in zip(L,cs,strict=True):
  for v in bits(l):need(not use[v]>>c&1,'improper W 9-colour witness');use[v]|=1<<c
 return cs,use

def w_tables(d):
 E,T,own=line_data(8,True);Eidx={e:i for i,e in enumerate(E)};base={}; by=defaultdict(dict)
 for row in (d/'h10-w-orbits.tsv').read_text().splitlines():
  q,M,n=map(int,row.split());need(q in (0,1) and 0<=M<1<<28 and M.bit_count()==10 and (not q or not M&own[T[0]]) and M not in by[q], 'invalid W marked representative');by[q][M]=n
 for q in (0,1):
  ps=(a+b for a in permutations(range(3)) for b in permutations(range(3,8))) if q else permutations(range(8))
  g=[tuple(1<<Eidx[(1<<p[x])+(1<<p[y])] for x,y in map(tuple,map(bits,E))) for p in ps]
  store=bytearray(1<<25); cnt=0
  for M,n in by[q].items():
   ix=tuple(bits(M)); images={sum(h[i] for i in ix) for h in g};need(len(images)==n,'bad W orbit size')
   for im in images:
    bucket=im>>3;bit=1<<(im&7)
    need(not (store[bucket]&bit) and (not q or not im&own[T[0]]),'W orbits overlap or contain pure-owned mark');store[bucket]|=bit
   cnt+=n;base[q,M]=lines(q,M,E,T,own)[0]
  need(cnt==comb(28-3*q,10),'W orbits missing');print('W q',q,'orbits',len(by[q]),'labelled',cnt)
 profiles=[sum(1<<i for i in x) for x in combinations(range(45),3) if len({v for i in x for v in PAIR10[i]})==6]
 need(len(profiles)==3150,'wrong row pattern denominator');total=(1<<len(profiles))-1;cache={};coverage=defaultdict(int);wit=Counter(); nine_seen=set(); normal_seen=set()
 for m,file in [(8,'h10-root-w.tsv'),(9,'h10-nine3-w.tsv')]:
  for row in (d/file).read_text().splitlines():
   q,M,w,mode,pat,dummy,C=row.split();q,M,w,mode,pat=map(int,(q,M,w,mode,pat)); key=q,M,w
   need((q,M) in base and 0<=w<8 and mode==1 and dummy=='-1' and 0<=pat<1<<45,'W rooted witness outside domain')
   F=[PAIR10[i] for i in bits(pat)];need(len(F)==3 and len({i for p in F for i in p})==6,'wrong W fusion pattern')
   cs,use=(proper if m==8 else colour9)(base[q,M],C,8)
   need(set(cs[:10])==set(range(7)) and {p for p in PAIR10 if cs[p[0]]==cs[p[1]]}==set(F),'marked W fusion colouring wrong')
   need(not use[w]>>(m-1)&1,'W AAW contact not vacant')
   if m==9:
    touch=(1<<w)
    for l in base[q,M][:10]:touch|=l
    un=255^touch
    need(un.bit_count()<=1,'too many W vertices require a reserve for 9+6')
    need(all(not use[v]>>8&1 for v in bits(un)),'W ninth colour does not miss uncovered exterior')
    nine_seen.add(key)
   else:normal_seen.add(key)
   if pat not in cache:cache[pat]=sum(1<<i for i,bad in enumerate(profiles) if not bad&pat)
   coverage[m,key]|=cache[pat];wit[m]+=1
 roots=Counter(); reserve=Counter()
 for q,M in base:
  for w in range(8):
   key=q,M,w
   if coverage[8,key]==total:
    need(key not in nine_seen,'unneeded W ninth palette supplied');roots[8]+=1
   else:
    need(coverage[9,key]==total,'W rooted row assignment uncovered');roots[9]+=1
    un={v for v in range(8) if v!=w and not any(l>>v&1 for l in base[q,M][:10])}
    reserve[len(un)]+=1
 print('W roots by palette size',dict(sorted(roots.items())),'witnesses',dict(sorted(wit.items())))
 print('W nine-palette roots by required reserve count',dict(sorted(reserve.items())))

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
  if len(aa)==1 and len(ww)==10 and p in (1,2) and sorted(ww.count(v) for v in set(ww))==[1,1,1,1,2,2,2]:expected.add(A)
 need(len(expected)==6,'literal cut match count wrong')
 for W in json.loads((d/'literal-h10.json').read_text()):
  A=tuple(W['A']);need(A in expected,'unrecognized literal cut');expected.remove(A);S=set(A)
  done=set(); use=[0]*15
  for L,c in W['small_palette']:
   L=tuple(L);need(L not in done and L in T|U and 0<=c<8,'literal line wrong');done.add(L)
   for v in L:need(not use[v]>>c&1,'literal colouring wrong');use[v]|=1<<c
  need(T<=done,'literal triple not covered'); remaining=U-done
  need(all(len(set(p)&S)==1 for p in remaining) and all(sum(v in l for l in remaining)<=7 for v in range(15)),'literal remainder not bipartite degree <=7')
 need(not expected,'literal h10 witness omitted');print('Literal z0 control: all six eligible h=10 cuts verified.')

if __name__=='__main__':
 d=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
 checks={'A':a_tables,'W':w_tables,'literal':literal}
 if len(sys.argv)>2:checks[sys.argv[2]](d)
 else:
  for f in checks.values():f(d)
  print('PASS: h=10, k=3, row multiset 2221111, p/q in {2/0,1/1}.')
