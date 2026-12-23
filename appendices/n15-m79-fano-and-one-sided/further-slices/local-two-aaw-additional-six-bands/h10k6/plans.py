from itertools import combinations,product
import json
profiles={'4411000':[4,4,1,1,0,0,0],'4321000':[4,3,2,1,0,0,0],'4222000':[4,2,2,2,0,0,0],'3322000':[3,3,2,2,0,0,0],'3331000':[3,3,3,1,0,0,0]}
E=list(combinations(range(7),2))

def seq():
    P=profiles['3322000']
    for i,(a,b) in enumerate(combinations(E,2)):
     e=[sum(v in x for x in [a,b]) for v in range(7)];eligible=[sorted(set(range(4))-set(x)) for x in [a,b]];opts=[]
     for x,y in product(*eligible):
      if x==y:continue
      q=[(n-(v==x)-(v==y) if n else 1) for v,n in enumerate(P)];sig=''.join(map(str,sorted(q,reverse=True)))
      if sig in ('2222111','3221111') and all(s<=2+d for s,d in zip(q,e)):opts.append([x,y,sig])
     assert opts;yield dict(i=i,A=[a,b],options=opts)
if __name__=='__main__':
 for f in seq():print(json.dumps(f,separators=(',',':')))
