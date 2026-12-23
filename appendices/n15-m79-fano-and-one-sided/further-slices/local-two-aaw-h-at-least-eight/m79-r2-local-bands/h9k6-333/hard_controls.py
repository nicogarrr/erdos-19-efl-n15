from collections import Counter
from itertools import combinations
from check import lite,A,W
from produce import produce
from verify_ordinary import witness
import json
C=set()
with open('hard-fixtures.jsonl','w') as f,open('hard-witnesses.jsonl','w') as g:
 for R in lite('plans.jsonl.gz'):
    if 'order' not in R:continue
    H=[tuple(t) for row in R['H'] for t in row];E=[tuple(t) for t in R['AAW']];B=H+E
    contacts={t[2] for t in E};d=Counter(x for t in H for x in t[1:]);tag=[]
    if len(set(W)-set(d)-contacts)>=2:tag.append('W7x2')
    if any(d[w]==1 and w not in contacts for w in R['lifts'][1][0][1:]):tag.append('W6second')
    if 3 in R['ordinary']:
        t=R['ordinary'].index(3);tag.append('A321-common' if all(t in e[:2] for e in E) else 'A321-paired')
    if sum(a>=3 for a in E[R['order'][1]][:2])==2 and any(a>=3 for a in E[R['order'][0]][:2]):tag.append('2emptyA6')
    if not tag:continue
    forbidden={e for t in B for e in combinations(t,2)};pos=[t for S in (A,W) for t in combinations(S,3) if not forbidden&set(combinations(t,2))]
    for x,y in combinations(pos,2):
        if len(set(x)&set(y))>1:continue
        p=sum(t[2]<7 for t in (x,y));q=2-p;TP=set.intersection(*map(set,E));tp='D' if not TP else 'A' if next(iter(TP))<7 else 'W'
        add={(k,p) for k in tag}-C
        if not add:continue
        r=dict(id=f'hard-{len(C)}',h=9,k=6,profile=[3,3,3,0,0,0,0],z=None,p=p,q=q,intersection=tp,triples=sorted(B+[x,y]))
        w=produce(r);s=witness(r,w);acc={(k,j) for k,j in add if k=='W7x2' and s['W7']==2 or k=='W6second' and s['liftW6']>=1 or k.startswith('A321') or k=='2emptyA6' and s['empty6_second']==2}
        if not acc:continue
        C.update(acc);f.write(json.dumps(r,sort_keys=True,separators=(',',':'))+'\n');g.write(json.dumps(w,sort_keys=True,separators=(',',':'))+'\n')
    if len(C)>=15:break
print(sorted(C))
