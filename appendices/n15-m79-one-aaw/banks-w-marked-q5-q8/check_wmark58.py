#!/usr/bin/env python3
"""Independent structural verification, no colour search or imports from exporter."""
import sys,itertools as I,json
from collections import Counter,defaultdict
base=sys.argv[1];W=set(range(8)); A=range(7);root=(0,1,2)
def read(label):return map(json.loads,open(base+'/wmark58-'+label+'.jsonl'))
def proper(H):return all(tuple(sorted(set(t)))==t and len(t)==3 and set(t)<=W for t in H) and all(len(set(t)&set(u))<2 for t,u in I.combinations(H,2))
def normalize(ll):return tuple(sorted(tuple(sorted(t)) for t in ll))
pals={};marks={};orbs=Counter();Ptoid={}
for d in read('palette'):
    q,i,H,L,C=d['q'],d['id'],tuple(map(tuple,d['pure'])),list(map(tuple,d['line'])),d['col']
    assert q in range(5,9) and len(H)==q and H==normalize(H) and proper(H) and i not in pals and H not in Ptoid
    Ptoid[H]=i
    assert L==sorted(list(H)+[e for e in I.combinations(range(8),2) if all(len(set(e)&set(t))!=2 for t in H)]) and len(L)==len(C)==28-2*q and set(C)<=W
    free=[]
    for w in range(8):
        cw=[c for t,c in zip(L,C) if w in t];assert len(cw)==len(set(cw));free.append(sorted(W-set(cw)))
    assert free==d['free']
    pals[i]=(H,free,d['orbit'],d['rooted']);orbs[q]+=1
    marks[i]={t:c for t,c in zip(L,C) if len(t)==2};assert len(marks[i])==28-3*q
assert orbs=={5:7,6:6,7:4,8:1}
# Enumerate rooted packs via pair occupancy, with no use of representatives.
T=[t for t in I.combinations(range(8),3) if len(set(t)&set(root))<=1]
def pairs(t):return set(I.combinations(t,2))
E=[pairs(t) for t in T];dom=defaultdict(set)
def go(j,H,U):
    if len(H)>=5:dom[len(H)].add(H)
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
res=defaultdict(set); counts=Counter()
MAPPING={"D":((0,1),(2,3)),"A":((0,1),(0,2)),"W":((0,1),(2,3))}
for d in read('reserve'):
    i=d['rep'];H,F,_,_=pals[i];q=d['q'];x,y=d['contacts'];O=d['omittedW'];r=d['W_by_A'];c=d['col_by_A'];M=tuple(map(tuple,d['pairA']))
    orient=d['orientation'];a=d['markA'];e=tuple(d['markW']);k=d['markHue'];key=(orient,x,y,e,a)
    assert tuple(map(tuple,d['pure']))==H and q==len(H) and M==MAPPING[orient] and {x,y}<=W
    assert (orient=="W")== (x==y) and len(O)==len(set(O))==2 and {x,y}<=set(O)<=W
    assert a in A and marks[i][e]==k
    assert len(r)==len(c)==7 and r[a] is None and c[a]==k and {r[b] for b in A if b!=a}==W-set(O)
    forbidden=({(b,x) for b in M[0]}|{(b,y) for b in M[1]})
    assert forbidden.isdisjoint({(a,w) for w in e}|{(b,r[b]) for b in A if b!=a})
    assert max(Counter(c).values())<=4 and all(c[b] in F[r[b]] for b in A if b!=a)
    assert key not in res[i];res[i].add(key);counts[q,orient]+=1
assert set(res)==set(pals)
for i in pals:
    expected=set()
    for orient,M in MAPPING.items():
        for x,y in I.product(range(8),repeat=2):
            if (x==y)!=(orient=="W"):continue
            for e in marks[i]:
                for a in A:
                    if not ({(a,w) for w in e}&({(b,x) for b in M[0]}|{(b,y) for b in M[1]})):
                        expected.add((orient,x,y,e,a))
    assert res[i]==expected
print('q labelled rooted palettes D A W total')
for q in range(5,9):
    n=[counts[q,o] for o in ('D','A','W')]
    print(q,sum(b[2] for b in pals.values() if len(b[0])==q),len(dom[q]),orbs[q],*n,sum(n))
