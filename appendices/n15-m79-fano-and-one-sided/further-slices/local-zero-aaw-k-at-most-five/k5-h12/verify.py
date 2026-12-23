#!/usr/bin/env python3
import argparse,json
from collections import Counter
from itertools import combinations,zip_longest,islice
A=set(range(7));W=set(range(7,15));V=A|W;ALL=set(combinations(range(15),2));PROFILES=([2,2,2,2,2,1,1],[3,2,2,2,1,1,1],[3,3,2,1,1,1,1],[4,2,2,1,1,1,1],[4,3,1,1,1,1,1]);AT=list(combinations(sorted(A),3))
def must(b,s):
    if not b:raise ValueError(s)
def records(path):
    with open(path) as f:yield from map(json.loads,f)
def generate_domain():
    for P in PROFILES:
        for p in range(2):
            for T in combinations(AT,p):
                if all(len(set(x)&set(y))<=1 for x,y in combinations(T,2)):yield P,T

def helper_guard(P,T,U,E,s):
    must(U==((0,1) if P[0]<4 else (0,0)),'deferred row pattern');S=set(combinations(sorted(A),2))-{e for t in T for e in combinations(t,2)};e,f=E
    must(e in S and f in S and e!=f and U[0] not in e and U[1] not in f,'genuine disjoint helpers');must(set(s)=={a for a in f if P[a]==1} and len(s)<=1 and not set(s)&set(e),'singleton demands avoid first helper');q=list(P)
    for a in U:q[a]-=1
    must(sorted(q) in [[1]*4+[2]*3,[1]*5+[2,3]] and all(q[a]<=2+sum(a in t for t in T)+int(a in e)+int(a in f) for a in A),'guarded A10 ordinary profile')

def verify_plan(path,start,stop):
    i=start-1
    for i,(r,z) in enumerate(zip_longest(records(path),islice(generate_domain(),start,stop)),start):
        must(r is not None and z is not None and r['id']==i,'plan window count');P,T=z;must(r['profile']==P and tuple(map(tuple,r['pureA']))==T,'plan input coverage');helper_guard(P,T,tuple(r['lift_rows']),tuple(map(tuple,r['helpers'])),r['secondA6'])
    return i+1-start

def hall(G,S,side,ban):
    for n in range(1,len(S)+1):
        for X in combinations(sorted(S),n):
            Y={e[1-side] for e in G if e[side] in X and not set(e)&ban};must(len(Y)>=len(X),'literal Hall')

def witness(r,w):
    P=r['profile'];T=set(map(tuple,r['triples']));Pairs={e for t in T for e in combinations(t,2)};F=ALL-Pairs;L=F|T;D=tuple(map(tuple,w['deferred']));E=tuple(map(tuple,w['helpers']));C={tuple(t):c for t,c in w['colours']};Wlabel=w['labels'];G={e for e in F if e[0] in A and e[1] in W};
    must(r['id']==w['id'] and len(T)==13 and len(Pairs)==39 and len(L)==79 and all(tuple(sorted(set(t)))==t and len(t)==3 and set(t)<=V for t in T),'literal 13 triples'); H={t for t in T if t[0] in A and t[1] in W};X=sorted(t for t in T if set(t)<=W);Y=sorted(t for t in T if set(t)<=A);must(len(H)==12 and len(X)+len(Y)==1 and set(X)|set(Y)|H==T and [sum(t[0]==a for t in H) for a in sorted(A)]==P and len(Y)==r['p'] and len(X)==r['q'],'given cut scope');
    must(len(D)==len(set(D))==2 and set(D)<=H,'genuine deferred lifts');s=tuple(a for a in E[1] if P[a]==1);helper_guard(P,Y,tuple(t[0] for t in D),E,s)
    ins=[(v,c) for line,c in C.items() for v in line];must(len(C)==len(w['colours'])==79 and set(C)==L and len(ins)==len(set(ins)) and all(type(c) is int and 0<=c<15 for c in C.values()),'literal complete proper 15-colouring');
    must(sorted(Wlabel)==list(range(8)),'W label permutation'); lbl={w:v for w,v in zip(sorted(W),Wlabel)}
    def fac(e):
        a,b=(lbl[v] for v in e);return b if a==7 else a if b==7 else ((a+b)*4)%7
    must(all(C[t]==fac(t) for t in F if set(t)<=W) and all(C[t]==fac(t[1:]) for t in H-set(D)),'cyclic factor alignment');
    keep=H-set(D);cnt=Counter(t[0] for t in keep)
    if len([a for a in A if cnt[a]==1])==4:must(len({C[t] for t in keep if cnt[t[0]]==1})>=2,'A222 singleton guard')
    for i,t in enumerate(X):
        if i and set(t)&set(X[0]):
            a=next(iter(set(t)&set(X[0])));rest=tuple(x for x in t if x!=a);must(C[t]==fac(rest) and C[t] in {fac((a,v)) for v in X[0] if v!=a},'intersecting W guard')
        else:must(C[t]==7,'pure W hue')
    must(all(C[t]<8 for t in L if set(t)<=A and t not in E),'ordinary A palette')
    deg=Counter(v for t in G for v in t);D8={v for v in W if deg[v]==7}|{v for v in D[1][1:] if deg[v]==6};
    def match(i,G,a,b):
        L0=tuple(map(tuple,w[f'matching{i+8}']));S=set(L0);N=Counter(v for t in S for v in t);ban=set(E[i]+D[i]);must(len(S)==len(L0) and S<=G and not set(N)&ban and a|b<=set(N) and max(N.values(),default=0)<=1,'matching');hall(G,a,0,ban);hall(G,b,1,ban);must({t for t,c in C.items() if c==i+8}==S|{E[i],D[i]},'special colour');return G-S
    G1=match(0,G,set(s),D8);deg1=Counter(v for t in G1 for v in t);must(max(deg1.values())<=6,'after M8');X9={v for v in V if deg1[v]==6};G2=match(1,G1,X9&A,X9&W);must(max(Counter(v for t in G2 for v in t).values())<=5 and all(C[t]>=10 for t in G2),'final residual');return (len(D8),len(X9&A),len(X9&W))

def main():
    p=argparse.ArgumentParser();p.add_argument('--plans',default='plans.jsonl');p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int);p.add_argument('--plans-only',action='store_true');p.add_argument('--fixtures',default='fixtures.jsonl');p.add_argument('--witnesses',default='witnesses.jsonl');p.add_argument('--expected',type=int,default=18);a=p.parse_args();print('A plan PASS',verify_plan(a.plans,a.start,a.stop));
    if a.plans_only:return
    H=Counter(witness(r,w) for r,w in zip_longest(records(a.fixtures),records(a.witnesses)));must(sum(H.values())==a.expected,'literal coverage');print('Full line PASS',sum(H.values()),'demand signatures',dict(H))
if __name__=='__main__':main()
