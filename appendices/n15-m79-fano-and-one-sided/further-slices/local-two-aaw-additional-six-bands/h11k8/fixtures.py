from itertools import combinations,product
from collections import defaultdict
import json
from wcheck import P,W,X,Y,F,rain,i

def controls():
 for k,y in enumerate(Y):
  rem=set(P)-set(X)-set(y);tet=[tuple(P[t] for t in e) for e in rain if len(e)==3 and all(P[t] in rem for t in e)];out=defaultdict(int)
  for x,z in combinations(list(combinations(range(2,7),2)),2):
   for c,d in product(W,repeat=2):
    if c==d and set(x)&set(z):continue
    degrees=tuple(sum(a in pair for pair in [x,z]) for a in range(2,7));kind='A' if set(x)&set(z) else 'W' if c==d else 'D';tag=(kind,degrees[0],c==d,tuple(sorted(degrees[1:])))
    if out[tag]>=6:continue
    for t in tet[(17*c+3*d)%len(tet):]+tet[:(17*c+3*d)%len(tet)]:
     if (2 in x and any(c in e for e in t)) or (2 in z and any(d in e for e in t)):continue
     B=[(a,v+7,w+7) for a,row in enumerate((X,y,t)) for v,w in row];B.extend([(*x,c+7),(*z,d+7)]);out[tag]+=1
     yield dict(id=f'{k}-{x[0]}{x[1]}-{z[0]}{z[1]}-{c}{d}',kind=kind,triple_e=degrees[0],triples=sorted(B));break
if __name__=='__main__':
 for x in controls():print(json.dumps(x,separators=(',',':')))
