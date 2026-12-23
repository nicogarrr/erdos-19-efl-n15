#!/usr/bin/env python3
"""Independent structural verification, no colour search or imports from exporter."""
import sys,itertools as I,json
from collections import Counter,defaultdict
base=sys.argv[1];W=set(range(8)); A=range(7);root=(0,1,2)
def read(label):return map(json.loads,open(base+'/wmark2-'+label+'.jsonl'))
def proper(H):return all(tuple(sorted(set(t)))==t and len(t)==3 and set(t)<=W for t in H) and all(len(set(t)&set(u))<2 for t,u in I.combinations(H,2))
def normalize(ll):return tuple(sorted(tuple(sorted(t)) for t in ll))
pals={};marks={};orbs=Counter();Ptoid={}
for d in read('palette'):
    q,i,H,L,C=d['q'],d['id'],tuple(map(tuple,d['pure'])),list(map(tuple,d['line'])),d['col']
    assert q in range(3,9) and len(H)==q and H==normalize(H) and proper(H) and i not in pals and H not in Ptoid
    Ptoid[H]=i
    assert L==sorted(list(H)+[e for e in I.combinations(range(8),2) if all(len(set(e)&set(t))!=2 for t in H)]) and len(L)==len(C)==28-2*q and set(C)<=W
    free=[]
    for w in range(8):
        cw=[c for t,c in zip(L,C) if w in t];assert len(cw)==len(set(cw));free.append(sorted(W-set(cw)))
    assert free==d['free']
    pals[i]=(H,free,d['orbit'],d['rooted']);orbs[q]+=1
    marks[i]={t:c for t,c in zip(L,C) if len(t)==2};assert len(marks[i])==28-3*q
assert orbs=={3:4,4:6,5:7,6:6,7:4,8:1}
# Enumerate rooted packs via pair occupancy, with no use of representatives.
T=[t for t in I.combinations(range(8),3) if len(set(t)&set(root))<=1]
def pairs(t):return set(I.combinations(t,2))
E=[pairs(t) for t in T];dom=defaultdict(set)
def go(j,H,U):
    if len(H)>=3:dom[len(H)].add(H)
    if len(H)==8:return
    for k in range(j,len(T)):
        if not U&E[k]:go(k+1,(*H,T[k]),U|E[k])
go(0,(root,),pairs(root))
rooted=defaultdict(set);R=Counter()
for d in read('orbits'):
    i=d['rep'];H=pals[i][0];HH=tuple(map(tuple,d['pure012']));g=d['rep_to_pure012'];q=d['q']
    assert q==len(H)==len(HH) and HH[0]==root and HH not in rooted[q] and sorted(g)==list(range(8))
    assert normalize(tuple(g[w] for w in t) for t in H)==HH
    rooted[q].add(HH);R[i]+=1
assert rooted==dom
# Confirm orbit sizes by independent direct action, and distinctness of reps.
minimum=set()
for i,(H,F,total,nroot) in pals.items():
    orbit={normalize(tuple(g[w] for w in t) for t in H) for g in I.permutations(range(8))}
    m=min(orbit);assert m not in minimum and R[i]==nroot==len([j for j in orbit if j[0]==root]) and total==len(orbit) and total*len(H)==56*nroot
    minimum.add(m)
def rread(t):return map(json.loads,open(sys.argv[2]+'/wrainbow-'+t+'.jsonl'))
def immutable(x):return tuple(map(tuple,x))
cert={};seen=defaultdict(set); counts=Counter(); lg=Counter()
for d in rread('palette'):
    i=d['rep'];H,_,orbit,_=pals[i];q=d['q'];a,b=immutable(d['marks']);key=(i,a,b)
    assert q==len(H) and immutable(d['pure'])==H
    assert a<b and a in marks[i] and b in marks[i] and set(a).isdisjoint(b) and key not in cert
    L=immutable(d['line']);col=d['col'];
    assert list(L)==sorted(list(H)+list(marks[i])) and len(col)==len(L)==28-2*q and set(col)<=W
    F=[]
    for v in range(8):
        cv=[h for t,h in zip(L,col) if v in t];assert len(cv)==len(set(cv));F.append(W-set(cv))
    h,k=d['markHue'];assert (h,k)==(col[L.index(a)],col[L.index(b)]) and h!=k
    cert[key]=(h,k,F);seen[i].add((a,b));counts[q]+=1;lg[q]+=orbit
assert set(seen)<=set(pals)
for i in pals:
    e=seen[i]
    expected=set()
    for t in I.combinations(range(8),4):
        a,*rest=t
        for b in rest:
            m=tuple(sorted(((a,b),tuple(v for v in rest if v!=b))))
            if all(e in marks[i] for e in m):expected.add(m)
    assert e==expected
sels=set(I.combinations(range(8),6));R=defaultdict(set)
for d in rread('reserve'):
    i=d['rep'];H,_,_,_=pals[i];a,b=immutable(d['marks']);key=i,a,b
    assert d['q']==len(H) and immutable(d['pure'])==H
    h,k,F=cert[key];S=tuple(d['reserveW']);r=d['reserveHue'];
    assert S in sels and S not in R[key] and len(r)==6 and all(c in F[v] for c,v in zip(r,S))
    assert max(Counter([h,k]+r).values())<=4
    R[key].add(S)
assert set(R)==set(cert) and all(s==sels for s in R.values())
print('q orbits rooted labelled packs partitions labelled (pack,partition) reserves')
for q in range(3,9):print(q,orbs[q],len(dom[q]),sum(x[2] for x in pals.values() if len(x[0])==q),counts[q],lg[q],len(sels)*counts[q])
print('total partitions and reserves',len(cert),sum(map(len,R.values())))
