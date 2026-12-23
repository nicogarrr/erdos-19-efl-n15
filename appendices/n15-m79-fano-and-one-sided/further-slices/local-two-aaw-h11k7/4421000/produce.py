from itertools import combinations,permutations,product
from collections import Counter
from pathlib import Path
import json,sys
from verify import A,W,geometry,verify
from slots import slotcolours
from helpers import mc,deg


def matching(V,S,body):
 V=list(V);ans=next((list(zip(V,p)) for p in permutations(sorted(S),len(V)) if all((a,b) in body for a,b in zip(V,p))),None)
 assert ans is not None;return ans

def produce(r):
 _,E,H,G,Ia,Iw,p=geometry(r);assert sorted(p,reverse=True)==[4,4,2,1,0,0,0]
 J=[a for a in A if p[a]==4];v=next(a for a in A if p[a]==1);U={a for a in A if not p[a]};I=[sorted(U-set(e)) for e in E];S=v not in set(E[0])|set(E[1]);
 if S and len(I[0])>len(I[1]):E.reverse();I.reverse()
 opt=[]
 for e in E:
  opt.append([(a,b) for a,b in product(*[sorted(t for t in H if t[0]==j) for j in J]) if not set(a)&set(b) and not set(e)&set(a+b)])
 f,g=next((f,g) for f,g in product(*opt) if not set(f)&set(g));sp=[(E[0],*f),(E[1],*g)]
 Q=[W-set().union(*(set(t) for t in x)) for x in sp];assert all(len(q)==3 for q in Q)
 M=matching(([v] if S else [])+I[0],Q[0],G);N=matching(I[1],Q[1],G-set(M));G0=G-set(M)-set(N)
 assert all(sum(a==u for a,w in G0)==6 for u in U)
 R=matching(sorted(U),W,G0);rest=sorted(G0-set(R));assert max(deg(rest).values(),default=0)<=5
 C=slotcolours(sorted(set(H)-set(f)-set(g)),Ia,Iw,U);assert C is not None
 C.update({t:7 for t in R});C.update({t:8 for t in (*sp[0],*M)});C.update({t:9 for t in (*sp[1],*N)});C.update(zip(rest,[10+c for c in mc(rest,5)]))
 w=dict(id=r['id'],lines=list(C),colours=list(C.values()),reserve=R,special_lifts=[f,g],matching8=M,matching9=N);verify(r,w);return w
if __name__=='__main__':
 for s in Path(sys.argv[1]).read_text().splitlines():print(json.dumps(produce(json.loads(s)),separators=(',',':')))
