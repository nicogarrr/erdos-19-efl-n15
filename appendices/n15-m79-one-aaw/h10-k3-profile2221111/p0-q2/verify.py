from collections import Counter,defaultdict
from itertools import combinations,combinations_with_replacement,permutations
from pathlib import Path
from math import comb
import csv, json, sys
from core import bits,line_data,literal_packs,lines,proper,need

DOUBLES={0:{2,3,4},1:{0,2,3},2:{0,1,2}}
PAIR10=list(combinations(range(10),2))

def a_tables(d):
 E,T,own=line_data(7,False,3); pack={p:literal_packs(T,own,p) for p in (0,)}; qq=list(combinations(range(7),2));domains={};forms={}
 for ee,ds in DOUBLES.items():
  perms=[a+b for a in permutations((0,1)) for b in permutations((2,3,4,5,6)) if {(a+b)[v] for v in ds}==ds]
  raw={G for G in combinations_with_replacement(qq,3) if all(sum(v in P for P in G)<=1+(v in ds) for v in range(7))}; rest=set(raw); reps=set()
  while rest:
   G=min(rest);orb={tuple(sorted(tuple(sorted((p[x],p[y]))) for x,y in G)) for p in perms}
   need(orb<=rest,'A merger orbit overlap or outside domain');rest-=orb;reps.add(G)
  forms[ee]=(len(raw),len(reps))
  for p in (0,):
   for G in reps:domains[(ee,p,G)]=set(pack[p])
 ct=Counter()
 for row in (d/'marked-a.tsv').read_text().splitlines():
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
 E,T,own=line_data(8,True);Eidx={e:i for i,e in enumerate(E)};base={}; by=defaultdict(dict); blockers={j:own[7]|own[t] for j,t in [(2,56),(3,25)]}
 for row in (d/'h10-q2-orbits.tsv').read_text().splitlines():
  g,M,n=map(int,row.split());need(g in (2,3) and 0<=M<1<<28 and M.bit_count()==10 and not M&blockers[g] and M not in by[g], 'invalid W marked representative');by[g][M]=n
 for which,other in [(2,56),(3,25)]:
  action=[]
  for p in permutations(range(8)):
   def tr(m):return sum(1<<p[i] for i in bits(m))
   if {tr(7),tr(other)}!={7,other}:continue
   action.append(tuple(1<<Eidx[tr(e)] for e in E))
  need(len(action)==(144 if which==2 else 48),'W stabilizer size wrong')
  store=bytearray(1<<25); cnt=0; pure=1|(1<<T.index(other))
  for M,n in by[which].items():
   ix=tuple(bits(M)); images={sum(h[i] for i in ix) for h in action};need(len(images)==n,'bad W orbit size')
   for im in images:
    bucket=im>>3;bit=1<<(im&7)
    need(not (store[bucket]&bit) and not im&blockers[which],'W orbits overlap or contain pure-owned mark');store[bucket]|=bit
   cnt+=n;base[which,M]=lines(pure,M,E,T,own)[0]
  need(cnt==comb(22,10),'W orbits missing');print('W pure topology',which,'orbits',len(by[which]),'labelled',cnt)
 profiles=[sum(1<<i for i in x) for x in combinations(range(45),3) if len({v for i in x for v in PAIR10[i]})==6]
 need(len(profiles)==3150,'wrong row pattern denominator');total=(1<<len(profiles))-1;cache={};coverage=defaultdict(int);wit=Counter(); nine_seen=set(); normal_seen=set()
 for m,file in [(8,'h10-q2-root-w.tsv'),(9,'h10-q2-nine-w.tsv')]:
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
    need(un.bit_count()<=3,'too many W vertices require a reserve for 9+6')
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

if __name__=='__main__':
 d=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
 if len(sys.argv)>2:{'A':a_tables,'W':w_tables}[sys.argv[2]](d)
 else:
  a_tables(d);w_tables(d);print('PASS: h=10, k=3, 2221111, p_A/q_W=0/2.')
