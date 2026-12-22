from independent import A,B,W,X,P,AL,BE,torsos,match,list_color_graph
from collections import Counter,defaultdict,deque
from itertools import combinations,product,permutations
import json,random

AN={AL,BE};GAMMA=12

def choose4(F,reserved,stats):
    a=reserved[0];E=set(F);d=Counter(x for e in E for x in e)
    centers=[{e for e in E if x in e} for x in reserved]
    if len(centers)==1:
        S={e for e in centers[0] if any(d[x]==4 for x in e if x!=a)}
        M={min(S or centers[0])}
    else:
        M=set(next((e,f) for e,f in product(*map(sorted,centers)) if not (set(e)&set(f))))
    assert all(sum(x in e for x in reserved)==1 for e in M)
    regular=Counter(E-M)
    assert all(sum(regular[a,b] for b in B)<=3 for a in A)
    assert all(sum(regular[a,b] for a in A)<=3 for b in B)
    while True:
        x=next((a for a in A if sum(regular[a,b] for b in B)<3),None)
        if x is None:break
        y=next(b for b in B if sum(regular[a,b] for a in A)<3);regular[x,y]+=1
    idx={e:4 for e in M}
    for i in range(1,4):
        C=match({a:{b for b in B if regular[a,b]} for a in A});assert C is not None
        for e in C.items():
            regular[e]-=1
            if e in E and e not in idx:idx[e]=i
    assert idx.keys()==E and not any(regular.values())
    def rank(e,x):
        i=idx[e]
        if i==4:return 0 if x in reserved else 5
        return i if x in A else 4-i
    out={e:{f for f in E if any(rank(f,x)<rank(e,x) for x in set(e)&set(f))} for e in E}
    assert all(len(F[e])>len(out[e]) for e in E)
    assert all(len(out[e])<=2 or (len(F[e])>=4 and len(out[e])<=3) for e in E)
    R={e:set(S) for e,S in F.items()};outcome={}
    while R:
        c=min(set.union(*R.values()));S={e for e,L in R.items() if c in L}
        offers={a:deque(sorted((e for e in S if e[0]==a),key=lambda e:rank(e,a))) for a in A}
        free=deque(A);accept={}
        while free:
            a=free.popleft()
            if not offers[a]:continue
            e=offers[a].popleft();b=e[1];old=accept.get(b)
            if old is None or rank(e,b)<rank(old,b):
                accept[b]=e
                if old is not None:free.append(old[0])
            else:free.append(a)
        K=set(accept.values());assert K and len({a for a,b in K})==len(K)
        assert all(out[e]&K for e in S-K)
        for e in K:del R[e];outcome[e]=c
        for L in R.values():L.discard(c)
        assert all(len(R[e])>len(out[e]&R.keys()) for e in R)
        stats['AB four-index kernel steps']+=1
    stats['AB four-index colorings']+=1
    return outcome

def choose5(L,a,b0,stats):
    F={e:s for e,s in L.items() if a in e};R={e:s for e,s in L.items() if a not in e}
    shared=set.intersection(*(set(e) for e in R));r=next(iter(shared),None)
    double=tuple(sorted((a,b0)));assert len(F[double])>=5
    if r is not None and (a//5!=r//5):
        e=tuple(sorted((a,r)));U=set.union(*R.values());assert double!=e
        if len(U)==3:
            assert F[e]-U
            F[e]=F[e]-U;stats['opposite triangle required an exclusion']+=1
        stats['opposite triangle with D5']+=1
    choice=match(F);assert choice is not None
    lost={e:{q for q in F if set(q)&set(e)} for e in R}
    remain=lambda:{e:s-{choice[q] for q in lost[e]} for e,s in R.items()}
    if r is not None and (a//5==r//5) and len(set.union(*remain().values()))==2:
        linked=sorted(set.union(*lost.values()));assert len(linked)==3
        fresh=next((e for e in linked if F[e]-set(choice.values())),None)
        if fresh is not None:choice[fresh]=min(F[fresh]-set(choice.values()))
        else:
            cols=tuple(choice[e] for e in linked)
            swap=next(vals for vals in permutations(cols) if vals!=cols and all(c in F[e] for e,c in zip(linked,vals)))
            choice.update(zip(linked,swap))
        stats['same-side triangle second SDR']+=1
    return {**choice,**list_color_graph(remain())}

def check(T,H,stats):
    long=(A,B,*T,*H);covered=set()
    for e in long:
        pairs=set(combinations(e,2));assert not(covered&pairs);covered|=pairs
    missing=set(combinations(X,2))-covered
    rw=sorted(e for e in missing if e[0] in W)
    pw=sorted(e for e in missing if e[0] not in W and e[1] in W)
    ab=sorted(missing-set(rw)-set(pw));assert len(ab)==8 and len(pw)==16
    d={x:5-sum(x in e for e in T) for x in X}
    assert all(sum(d[x] for x in g)==8 for g in (A,B,W))
    a=max(A+B,key=lambda x:d[x]);assert d[a]>=4
    rem=[e for e in ab if a not in e];dc=Counter(x for e in rem for x in e)
    b=next((x for x,v in dc.items() if v==4),None) if d[a]==4 else None
    own=lambda p:AL if p in A else BE
    opposite=lambda p:AL+BE-own(p)
    Bopp=set(B if a in A else A)
    r=next((x for x in Bopp if dc[x]==3),None) if d[a]==5 else None
    high=[a] if b is None else [a,b]
    co={};used=[set() for _ in X];N={w:{p for p,z in pw if z==w} for w in W}
    big=sorted((w for w in W if d[w]>=3),key=lambda w:(-d[w],w));small=[w for w in W if d[w]==2]
    def add(e,c):
        assert e not in co and all(c not in used[x] for x in e)
        co[e]=c
        for x in e:used[x].add(c)
    def avail(e):return P-set.union(*(used[x] for x in e))
    def install(C):
        assert C is not None
        for e,c in C.items():add(e,c)
    add(A,AL);add(B,BE)
    opts=[]
    for u in W:
        if a not in N[u] or (d[a]==5 and d[u]!=1) or (d[a]==4 and d[u]>2):continue
        first=((a,u,opposite(a)),)
        if d[a]==4 and b is None:opts.append(first)
        else:
            for v in W:
                if v==u or (d[a]==4 and d[v]>2):continue
                for p in ([b] if b is not None else sorted(Bopp-{r})):
                    if p in N[v]:opts.append(first+((p,v,opposite(p)),))
    if d[a]==4 and b is None and any(d[w]==4 for w in W):
        opts=[o for o in opts if d[o[0][1]]==1]
    ready=[]
    for o in opts:
        for cs in permutations((AL,BE,GAMMA),len(H)):
            if all(not any(w in e and c==x for e,c in zip(H,cs)) for p,w,x in o):
                ready.append((sum(d[w]!=1 for p,w,c in o),max(d[w] for p,w,c in o),GAMMA in cs,o,cs))
    _,_,g,spec,lc=min(ready)
    if d[a]==5 and r is not None:
        assert spec[1][0]!=r
        if d[spec[1][1]]>1:stats['D5 opposite triangle alpha at hub']+=1
    gamma=H[lc.index(GAMMA)] if g else ()
    if gamma:
        stats['gamma reservations']+=1
        if any(d[w]==0 for w in gamma):stats['gamma with one full W']+=1
    pre=[];split=None
    for w in big:
        core=[e for e in T if set(e[:2])<=N[w]]
        if d[a]==5 and d[w]==4:
            b0,w0,_=spec[1]
            S={a}|({b0} if w==w0 else set());pre.extend(e for e in [e for e in core if not set(e)&S][:(6 if w==w0 else 5)])
        elif d[a]==4 and d[w]==4 and b is None:
            assert not gamma;pre.extend(core[:13])
        elif d[a]==4 and d[w]==4 and b is not None and not set(high)&N[w]:split=w
        elif d[a]==4 and d[w]==5 and b is not None:pre.extend(e for e in [e for e in core if not set(e)&set(high)][:5])
        elif d[a]==4 and d[w]==3 and not set(high)&N[w]:pre.extend(core[:6])
    if split is not None:
        assert b is not None and own(a)!=own(b) and not pre
        for i,w in enumerate(x for x in W if x!=split):
            group=[e for e in T if e[2]==w];pal=set(range((i//2)*4,(i//2)*4+4));assert len(group)==4
            L={e:avail(e)&pal for e in group};install(match(L))
        install({next(e for e in T if e[2]==split):8})
        assert len(set(co.values())-AN)==9 and all(c!=GAMMA for c in co.values())
        stats['direct 4x4 coloring with nine colors']+=1
    else:
        if gamma:assert len(pre)<=6
        for i,e in enumerate(pre):add(e,i)
        route=sorted((e for e in T if e[2] in gamma),key=lambda e:(d[e[2]],e))
        for e in route:
            if e not in co:add(e,max(avail(e)&set(range(12))))
        for e in T:
            if e not in co:add(e,max(avail(e)&set(range(13))))
    for e,c in zip(H,lc):add(e,c)
    tags={w:c for p,w,c in spec};assert len(tags)==len(spec)
    install(list_color_graph({e:avail(e)-{tags[w] for w in e if w in tags} for e in rw}))
    for p,w,c in spec:add((p,w),c)
    locked=[w for w in small if w in tags];free=[w for w in small if w not in locked]
    route=big+locked+free;marks=defaultdict(set)
    if d[a]==4:
        cert=match({w:(N[w]-set(high))&(Bopp if big or b is not None else P) for w in free});assert cert is not None
        for w,p in cert.items():
            for z in route[:route.index(w)]:
                if p in N[z]:marks[p,z].add(opposite(p))
    for w in route+[z for z in W if d[z]==1]:
        L={(p,w):avail((p,w))-marks[p,w] for p in sorted(N[w]) if (p,w) not in co}
        if d[a]==4 and w in free and w==free[-1] and (a,w) in L and len(L[a,w])==3:
            assert len(set.union(*L.values()))>=4
            stats['last free W hub a list exactly three']+=1
        install(match(L))
    F={e:avail(e) for e in ab}
    assert all(len(s)>=3+bool(set(e)&set(high)) for e,s in F.items())
    install(choose4(F,high,stats) if d[a]==4 else choose5(F,a,spec[1][0],stats))
    assert co.keys()==set(long)|missing
    seen=Counter(p for e in co for p in combinations(e,2));assert seen==Counter(combinations(X,2))
    for x in X:
        colors=[c for e,c in co.items() if x in e];assert len(colors)==len(set(colors))
    stats['complete controls']+=1;stats['pairs']+=len(seen)

def main():
    rng=random.Random(18598)
    alt=((0,1,2,3,4),(1,0,3,4,2),(2,3,4,0,1),(3,4,1,2,0),(4,2,0,1,3))
    latin=[[(a,b,W[M[a][b-5]]) for a,b in product(A,B)] for M in (tuple(tuple((a+b)%5 for b in range(5)) for a in A),alt)]
    defs={}
    for full in latin:
        for drop in combinations(full,8):
            d=Counter(x for e in drop for x in e);a=max(A+B,key=lambda x:d[x])
            if d[a]<4:continue
            shape=tuple(tuple(sorted(d[x] for x in g)) for g in (A,B,W));dc=Counter(x for e in drop if a not in e for x in e[:2]);b=next((x for x,v in dc.items() if v==4),-1)
            mark=(a//5,b//5,tuple(sorted(d[w] for w in W if any(e[2]==w and e[0 if a in A else 1]==a for e in drop))))
            defs.setdefault((shape,mark),(full,drop))
    fixtures=[set(full)-set(drop) for full,drop in defs.values()]
    raw={(a,b,W[(a+b)%4]) for a,b in product(A[1:],B[1:])}|{(0,5,14)}
    fixtures.append(raw)
    fixtures.append({(b-5,a+5,w) for a,b,w in raw})
    moved=[]
    for T in fixtures:
        options=[(e,(e[0],e[1],w)) for e in sorted(T) for w in W if w!=e[2] and all(len(set(q)&{e[0],e[1],w})<=1 for q in T-{e})]
        if options:
            e,f=rng.choice(options);moved.append((T-{e})|{f})
    stats=Counter()
    for H in torsos():
        for T in fixtures+moved:
            t=sorted(T);rng.shuffle(t);check(t,H,stats)
    print(json.dumps({'initial fixtures':len(fixtures),'compatible replacement fixtures':len(moved),'stats':dict(sorted(stats.items()))},indent=2))

if __name__=='__main__':main()
