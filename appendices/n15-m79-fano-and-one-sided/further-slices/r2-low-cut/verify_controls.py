from itertools import combinations
from collections import Counter
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent/'controls'; V=tuple(range(15));ALL=set(combinations(V,2));P=[('hle3-controls','results',224),('hle6-ctrl','witness',630),('hle6-quad-control','witness',112),('hle6-guard-control','witness',18),('h7k3-noguard','witness',180),('h7k4-322-noguard','witness',45),('h7k45-ctrl','witness',180)]

def get(p):
 out={}
 for s in open(p):
  d=json.loads(s);assert d['id'] not in out;out[d['id']]=d
 return out

for stem,suffix,n in P:
 I=get(ROOT/(stem+'-input.jsonl'));W=get(ROOT/(stem+'-'+suffix+'.jsonl'));assert I.keys()==W.keys() and len(I)==n
 for k,d in I.items():
  T=list(map(tuple,d['triples']));assert len(T)==len(set(T))==13 and all(len(t)==3 and t==tuple(sorted(set(t))) and set(t)<=set(V) for t in T);E=[e for t in T for e in combinations(t,2)];assert len(E)==len(set(E))==39
  c=W[k];assert c.get('status','pass')=='pass' and ('triples' not in c or c['triples']==d['triples']);Q=tuple(map(tuple,c['lines']));C=c['colours'];assert len(Q)==len(set(Q))==len(C)==79 and set(Q)==set(T)|(ALL-set(E)) and all(isinstance(b,int) and b in range(15) for b in C)
  OCC=Counter((v,b) for t,b in zip(Q,C) for v in t);assert max(OCC.values())==1
  assert sum(t[1]<7<=t[2] for t in T)==2
 print(stem,n)
print('N=',sum(z for x,y,z in P))
