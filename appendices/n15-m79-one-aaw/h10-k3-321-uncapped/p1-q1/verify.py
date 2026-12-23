from collections import Counter,defaultdict
from itertools import combinations,combinations_with_replacement,permutations
from pathlib import Path
from math import comb
import csv, json, sys
from core import bits,line_data,literal_packs,lines,proper,need

PAIR10=list(combinations(range(10),2))

def a_tables(d):
 E,T,own=line_data(7,False,3); pack=literal_packs(T,own,1); qq=list(combinations(range(7),2)); domains={}
 seed=(3,2,1,1,1,1,1)
 for load in {tuple(sorted(v[:2],reverse=True)+sorted(v[2:],reverse=True)) for v in permutations(seed)}:
   perms=[a+b for a in permutations((0,1)) for b in permutations((2,3,4,5,6)) if all(load[v]==load[(a+b)[v]] for v in range(7))]
   raw={G for G in combinations_with_replacement(qq,3) if all(sum(v in P for P in G)<=load[v] for v in range(7))}; rest=set(raw); reps=set()
   while rest:
    G=min(rest); orb={tuple(sorted(tuple(sorted((p[x],p[y]))) for x,y in G)) for p in perms}
    need(orb<=rest,'A merger orbit overlap or outside domain');rest-=orb;reps.add(G)
   packs={P for P in pack if all(not T[j]>>load.index(3)&1 for j in bits(P))}
   for G in reps:domains[load,G]=set(packs)
 ct=Counter()
 for row in (d/'h10-bound-a.tsv').read_text().splitlines():
  load,*g,P,pair,C=row.split();load=tuple(map(int,load));P,pair=map(int,(P,pair));G=tuple((int(x),int(y)) for x,y in zip(g[::2],g[1::2],strict=True));key=load,G
  need(key in domains and P in domains[key],'A record duplicate or outside domain');domains[key].remove(P)
  L,_=lines(P,1,E,T,own); cs,use=colour9(L,C,7);need(cs[0]==8,'A marked pair colour wrong')
  root=load.index(3); configured={L[i] for i,c in enumerate(cs) if c==8}
  if root<2:need(pair==0 and configured=={3},'A extra colour 8 at endpoint root')
  else:need(pair.bit_count()==2 and pair>>root&1 and not pair&3 and configured=={3,pair},'A extra colour-8 pair wrong')
  need(sum(not use[v]>>8&1 for v in range(2,7))>=3,'A lacks three reserve rows')
  i=3
  for v in range(7):
   n=load[v]
   for j,ma in enumerate(G):
    if v in ma:need(not use[v]>>j&1,'missing A fusion slot');n-=1
   need(n>=0,'too many A shared slots')
   for _ in range(n):need(not use[v]>>i&1,'missing A ordinary slot');i+=1
  need(i==7,'wrong A slot count');ct[root<2]+=1
 need(not any(domains.values()),'A witness omitted');print('A literal witnesses by triple-row-at-AAW flag',dict(sorted(ct.items())))

def colour9(L,C,n):
 need(len(L)==len(C) and all(x in '012345678' for x in C),'invalid W 9-colour witness')
 cs=list(map(int,C));use=[0]*n
 for l,c in zip(L,cs,strict=True):
  for v in bits(l):need(not use[v]>>c&1,'improper W 9-colour witness');use[v]|=1<<c
 return cs,use

def w_tables(d,section=None):
 E,T,own=line_data(8,True);Eidx={e:i for i,e in enumerate(E)};base={}; by=defaultdict(dict)
 for row in (d/'w-orbits.tsv').read_text().splitlines():
  q,M,n=map(int,row.split());need(q==1 and 0<=M<1<<28 and M.bit_count()==10 and (not q or not M&own[T[0]]) and M not in by[q], 'invalid W marked representative');by[q][M]=n
 for q in (1,):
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
 Pidx={p:i for i,p in enumerate(PAIR10)}
 def clique(x):return sum(1<<Pidx[p] for p in combinations(x,2))
 F=[clique(T)|(1<<Pidx[P]) for T in combinations(range(10),3) for P in PAIR10 if not set(T)&set(P)]
 need(len(F)==2520,'wrong row pattern count'); total=(1<<len(F))-1; cache={};cover=defaultdict(int); wit=0; reserve={}
 for row in (d/'h10-bound-w.tsv').read_text().splitlines():
   q,M,w,mode,pat,dummy,C=row.split();q,M,w,mode,pat=map(int,(q,M,w,mode,pat));key=q,M,w
   need((q,M) in base and 0<=w<8 and mode==1 and dummy=='-1' and 0<=pat<1<<45,'W rooted witness outside domain')
   G=[PAIR10[i] for i in bits(pat)];need(len(G)==3 and len({i for p in G for i in p})==6,'wrong W fusion pattern')
   L=base[q,M];cs,use=colour9(L,C,8)
   need(set(cs[:10])==set(range(7)) and {p for p in PAIR10 if cs[p[0]]==cs[p[1]]}==set(G),'marked W fusion colouring wrong')
   touch=1<<w
   for l in L[:10]:touch|=l
   un=255^touch
   need(un.bit_count()<=3 and not use[w]>>8&1 and all(not use[v]>>8&1 for v in bits(un)),'W ninth colour lacks vacancies');reserve[key]=un.bit_count()
   if pat not in cache:cache[pat]=sum(1<<i for i,bad in enumerate(F) if not bad&pat)
   cover[key]|=cache[pat];wit+=1
 for q,M in base:
  for w in range(8):need(cover[q,M,w]==total,'W rooted row assignment uncovered')
 print('W roots',8*len(base),'validated witnesses',wit,'roots by required reserve count',dict(sorted(Counter(reserve.values()).items())))

def literal(d):
 rs=[r for r in csv.DictReader((d/'literal-input.tsv').open(),delimiter='\t') if r['id']=='z0-no-cut'];need(len(rs)==1,'wrong literal source')
 T={tuple(sorted(t)) for t in json.loads(rs[0]['13_literal_triples'])};P=set()
 for t in T:
  for p in combinations(t,2):need(p not in P,'literal input non-linear');P.add(p)
 need(len(P)==39 and all(1<=sum(v in t for t in T)<=5 for v in range(15)),'literal input band wrong')
 out=[]
 for A in combinations(range(15),7):
  S=set(A);aa=[];ww=[];p=0
  for t in T:
   V=S&set(t)
   if len(V)==2:aa.append(V)
   if len(V)==1:ww.extend(V)
   p+=len(V)==3
  if len(aa)==1 and len(ww)==10 and sorted(ww.count(v) for v in set(ww))==[1]*5+[2,3] and p==1:
   root=next(v for v in A if ww.count(v)==3)
   if not any(set(t)<=S and root in t for t in T):out.append(A)
 need(len(out)==1,'literal cap-violating cut match count wrong');print('Literal z0 control: unique qualifying cut',out[0])

if __name__=='__main__':
 d=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
 if len(sys.argv)>2:{'A':a_tables,'W':w_tables,'literal':literal}[sys.argv[2]](d)
 else:
  a_tables(d);w_tables(d);literal(d);print('PASS: h=10, 3211111, p_A/q_W=1/1, triple row has no pure AAA.')
