from collections import Counter
from itertools import combinations
A=set(range(7)); W=set(range(7,15)); V=A|W

def require(ok,msg):
    if not ok: raise ValueError(msg)

def geo(rec):
    T=[tuple(t) for t in rec['triples']]
    require(len(T)==13 and all(len(t)==3 and tuple(sorted(set(t)))==t and set(t)<=V for t in T),'triples')
    occupied=Counter(e for t in T for e in combinations(t,2))
    require(len(occupied)==39 and set(occupied.values())=={1},'pair owners')
    PT=set(combinations(sorted(V),2))-set(occupied)
    L=PT|set(T)
    require(len(L)==79,'79 lines')
    X={j:sorted(t for t in T if len(A.intersection(t))==j) for j in range(4)}
    pr=tuple(sum(t[0]==i for t in X[1]) for i in sorted(A));require(pr==tuple(rec['profile']),'profile')
    require(len(X[1])==10 and len(X[2])==2 and pr.count(0)==1 and len(X[3])==rec['p'] and len(X[0])==rec['q'],'scope')
    meet=set(X[2][0])&set(X[2][1]); require(('D' if not meet else 'A' if meet&A else 'W')==rec['intersection'],'type')
    if rec['z'] is not None:require(15-len(set().union(*map(set,T)))==rec['z'],'z')
    G={e for e in PT if e[0] in A and e[1] in W}
    return X,PT,L,G

def deg(M): return Counter(v for e in M for v in e)
