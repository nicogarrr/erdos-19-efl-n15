from itertools import combinations,product
import json
PROFILES=tuple(tuple(map(int,s)) for s in '4411100 4321100 4222100 3331100 3322100 3222200'.split())
A=tuple(range(7));PAIRS=tuple(combinations(A,2));EX=tuple(combinations(PAIRS,2));assert len(EX)==210

def templates(profile,exc,wide=False):
 deg=[sum(a in e for e in exc) for a in A];M=[]
 if any(profile[a]==4 and deg[a] for a in A):return M
 eligible=[tuple(a for a in A if profile[a]>=2 and a not in e) for e in exc]
 for hh in (((1,1),(1,2),(2,1),(2,2)) if wide else ((1,2),(2,1),(2,2))):
  for s,t in product(combinations(eligible[0],hh[0]),combinations(eligible[1],hh[1])):
   p=[(1 if not h else h-(a in s)-(a in t)) for a,h in enumerate(profile)];ps=''.join(map(str,sorted(p,reverse=True)))
   if any(h<1 or h>2+e for h,e in zip(p,deg)):continue
   if ps in (('2221111','3211111','2211111','3111111','2222111','3221111','3311111') if wide else ('2221111','3211111','2211111','3111111')):M.append((s,t,ps))
 return M

def stream():
 i=0
 for p in PROFILES:
  for ex in EX:
   plans=templates(p,ex)
   yield {'index':i,'profile':p,'exception_A':ex,'plans':plans,'status':'candidate' if plans else 'geometry-impossible' if any(p[a]==4 for t in ex for a in t) else 'no-template'};i+=1

if __name__=='__main__':
 for row in stream(): print(json.dumps(row,separators=(',',':')))
