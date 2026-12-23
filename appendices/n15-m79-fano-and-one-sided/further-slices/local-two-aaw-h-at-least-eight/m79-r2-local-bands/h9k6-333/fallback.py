import json
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from geom import W,A,FIRST,perm,options,course,cases

Z=tuple(permutations(range(3,7))); R=tuple(permutations(range(3))); ED=tuple(combinations(range(15),2)); AC=tuple(combinations(range(7),3)); WC=tuple(combinations(range(7,15),3));

def maps_to_first(M):
    n=tuple(set(W)-set(sum(M,())))
    for b,sg,j in product(R,product(range(2),repeat=3),range(2)):
        m=[-1]*8
        for i,(u,v) in enumerate(M):m[u]=2*b[i]+sg[i];m[v]=2*b[i]+1-sg[i]
        m[n[0]]=6+j;m[n[1]]=7-j
        yield tuple(m)

def normalize(H,E,w):
    bestH=None; hh=[]
    for r in R:
        for m in maps_to_first(H[r[0]]):
            h=tuple(perm(H[i],m) for i in r)
            if bestH is None or h<bestH:bestH=h;hh=[]
            if h==bestH:hh.append((tuple(r.index(i) for i in range(3)),m))
    bestE=None; best=[]
    for a,m in hh:
        for v in Z:
            p=a+v
            f=tuple(sorted((tuple(sorted((p[i],p[j]))), m[k]) for (i,j),k in zip(E,w)))
            if bestE is None or f<bestE:bestE=f;best=[]
            if f==bestE:best.append((p,m))
    return (bestH,bestE),best

def collect():
    M=set(); originals=0
    for H,E,w,U,V in cases():
        if next(course(E,U,V),None) is not None:continue
        K,_=normalize(H,E,w);M.add(K);originals+=1
    return sorted(M),originals

def finish(K):
    H,F=K
    core=tuple(sorted([(a,x+7,y+7) for a,m in enumerate(H) for x,y in m]+[(*g,v+7) for g,v in F])); bad={t for l in core for t in combinations(l,2)};
    P=[(p+tuple(x+7 for x in m)) for p,m in normalize(H,*zip(*F))[1]];
    ts=[l for l in AC+WC if not bad&set(combinations(l,2))]
    for x,y in combinations(ts,2):
        if len(set(x)&set(y))>1:continue
        if any(tuple(sorted((tuple(sorted(p[j] for j in x)),tuple(sorted(p[j] for j in y)))))<(x,y) for p in P):continue
        yield tuple(sorted((*core,x,y)))

if __name__=='__main__':
    N=Counter();M,total=collect()
    print('indexed misses',total,'normalized cores',len(M),file=__import__('sys').stderr)
    for i,K in enumerate(M):
        for j,T in enumerate(finish(K)):
            p=sum(t[2]<7 for t in T);N[p]+=1
            print(json.dumps(dict(id=f'fallback-{i}-{j}',triples=T),separators=(',',':')))
    print(N,sum(N.values()),file=__import__('sys').stderr)
