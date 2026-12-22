from independent import A,B,W,X,P,AL,BE,torsos,match,list_color_graph
AN={AL,BE}
from collections import Counter,defaultdict,deque
from itertools import combinations,product,combinations_with_replacement
import json,random

def stable_kernel(G,idx):
    ask={a:deque(sorted((b for x,b in G if x==a),key=lambda b:idx[a,b])) for a in A}
    pending=deque(A);ans={}
    while pending:
        a=pending.popleft()
        if not ask[a]:continue
        b=ask[a].popleft(); old=ans.get(b)
        if old is None or idx[a,b]>idx[old,b]:
            ans[b]=a
            if old is not None:pending.append(old)
        else:pending.append(a)
    result={(a,b) for b,a in ans.items()}
    assert len({a for a,b in result})==len(result)
    return result

def arc(e,f,idx):
    return (e[0]==f[0] and idx[e]>idx[f]) or (e[1]==f[1] and idx[e]<idx[f])

def residual(initial,stats):
    G=set(initial);counts=Counter(G)
    while True:
        a=next((a for a in A if sum(counts[a,b] for b in B)<3),None)
        if a is None:break
        b=next(b for b in B if sum(counts[a,b] for a in A)<3)
        counts[a,b]+=1
    idx={}
    for i in range(3):
        assignment=match({a:{b for b in B if counts[a,b]} for a in A});assert assignment is not None
        for a,b in assignment.items():
            counts[a,b]-=1
            if (a,b) in G and (a,b) not in idx:idx[a,b]=i
    assert idx.keys()==G and not any(counts.values())
    assert all(sum(arc(e,f,idx) for f in G)<=2 for e in G)
    valid={e:set(s) for e,s in initial.items()};out={}
    while valid:
        c=min(set.union(*valid.values()));eligible={e for e,s in valid.items() if c in s}
        K=stable_kernel(eligible,idx)
        assert K and len({b for a,b in K})==len(K)
        assert all(any(arc(e,f,idx) for f in K) for e in eligible-K)
        for e in K:out[e]=c;del valid[e]
        for s in valid.values():s.discard(c)
        assert all(len(s)>sum(arc(e,f,idx) for f in valid) for e,s in valid.items())
        stats['kernel rounds']+=1
    return out

def check(T,H,stats):
    all_long=(A,B,*T,*H);covered=set()
    for e in all_long:
        pair=set(combinations(e,2));assert not pair&covered;covered|=pair
    missing=set(combinations(X,2))-covered
    ab=sorted(e for e in missing if e[0] in A and e[1] in B)
    ww=sorted(e for e in missing if e[0] in W)
    pw=sorted(e for e in missing if e[0] not in W and e[1] in W)
    assert len(ab)==9 and len(pw)==18
    d={x:5-sum(x in e for e in T) for x in X};assert max(d[x] for x in A+B)<=3
    N={w:{e[0] for e in pw if e[1]==w} for w in W}
    core={w:[e for e in T if set(e[:2])<=N[w]] for w in W}
    small=[w for w in W if d[w]==2];big=sorted((w for w in W if d[w]>=3),key=lambda w:(d[w],w))
    shape=tuple(d[w] for w in big)
    if shape==(3,3,3):
        return three(T,H,all_long,missing,ab,ww,N,d,stats)
    if shape==(4,5):big=big[::-1]
    marks=defaultdict(set);co={};used=[set() for _ in X]
    def add(e,c):
        assert e not in co and all(c not in used[x] for x in e)
        co[e]=c
        for x in e:used[x].add(c)
    def install(out):
        for e,c in out.items():add(e,c)
    def avail(e):return P-set.union(*(used[x] for x in e))
    def star(w):return {(x,w):avail((x,w))-marks[x,w] for x in sorted(N[w])}
    def common(K,L):return set.intersection(*(K-s for s in L.values()))
    pre=[];spared=set()
    if shape==(3,5):
        v,u=big;big=[u,v]
        spurs={x:next((e for e in T if e[0]==x and e[1] not in N[v]),None) for x in sorted(N[v]&set(A))}
        spared=set([x for x,e in spurs.items() if e is not None][:2]);assert len(spared)==2
        pre=core[v]+[spurs[x] for x in sorted(spared)];assert len(pre)<=8
    elif shape in ((3,3),(4,4),(4,5)):
        pre=core[big[-1]]
    elif big and d[big[-1]]<=4:
        pre=core[big[-1]][:13]
    add(A,AL);add(B,BE)
    assert len(pre)<=13 and len(set(pre))==len(pre)
    for i,e in enumerate(pre):add(e,i)
    for e in T:
        if e not in co:add(e,max(avail(e)&set(range(13))))
    for c,e in zip((AL,BE),H):add(e,c)
    install(list_color_graph({e:avail(e) for e in ww}))
    route=big+small
    witnesses=match({w:N[w]&(set(B) if big else P) for w in small})
    if witnesses is None:
        assert len(small)==3 and len({frozenset(N[w]&set(B)) for w in small})==1 and shape==(3,)
        witnesses=match({w:N[w]&(set(B) if w!=small[-1] else set(A)) for w in small})
        stats['three small B pools equal, A witness used']+=1
    assert witnesses is not None
    assert len(set(witnesses.values()))==len(small)
    for w,p in witnesses.items():
        for before in route[:route.index(w)]:
            if p in N[before]:marks[p,before].add(BE if p in A else AL)
    if shape in ((3,3),(3,5)):
        u,v=big;shared=N[u]&N[v];s=len(shared);stats[f'{shape} shared {s}']+=1
        D={};K=P-used[v];C={co[e] for e in core[v]}
        if shape==(3,3) and s>=4:
            marked=next(m for m in combinations(sorted(shared),s-3) if (N[u]-set(m))&set(A) and len((N[u]-set(m))&set(B))>=2 and not any(AL in marks[x,u] for x in m))
            if small:
                assert not (set(marked)&set(witnesses.values()))
                stats['(3,3,2,1) D_x mark excludes witness']+=1
        elif shape==(3,5):marked=tuple(sorted(shared-spared))[:3]
        else:marked=()
        for x in marked:
            S=set.intersection(*(K-avail((y,v)) for y in N[v]-{x}))-{AL,BE}
            assert len(S)<=3 and S<=C and not any(S&old for old in D.values())
            D[x]=S
            if marks[x,u]&{AL,BE}:stats['alpha and D_x on same edge']+=1
            if S:stats['nonempty D_x']+=1
            if marks[x,u]&{AL,BE} and S:stats['alpha plus nonempty D_x']+=1
            marks[x,u]|=S
    stats['W shape '+str(tuple(sorted((d[w] for w in W if d[w]),reverse=True)))]+=1
    for w in route+[w for w in W if d[w]==1]:
        L=star(w)
        if shape==(3,5) and w==big[0]:
            stats['two protected A leaves']+=1;K=P-used[w]
            for group in combinations(L,9):
                assert spared&{e[0] for e in group}
                assert len(common(K,{e:L[e] for e in group}))<=2
                stats['nine-leaf protected checks']+=1
        reply=match(L);assert reply is not None,(T,H,L,d,w)
        install(reply)
    availab={e:avail(e) for e in ab};assert all(len(s)>=3 for s in availab.values())
    install(residual(availab,stats))
    assert co.keys()==set(all_long)|missing
    seen=Counter(p for e in co for p in combinations(e,2));assert seen==Counter(combinations(X,2))
    for x in X:
        colors=[c for e,c in co.items() if x in e];assert len(colors)==len(set(colors))
    stats['literal controls']+=1;stats['pair owners']+=len(seen)

def three(T,H,all_long,missing,ab,ww,N,d,stats):
    hi=[w for w in W if d[w]==3];dense=[w for w in W if not d[w]]
    assert len(hi)==3 and len(dense)==2
    outside=[w for w in hi if all(w not in e for e in H)]
    mode='K5' if not H else 'two-exterior' if len(H)==1 and len(H[0])==3 and len(outside)==2 else 'other'
    stats['three hubs '+mode]+=1
    co={};used=[set() for _ in X]
    def add(e,c):
        assert e not in co and all(c not in used[x] for x in e)
        co[e]=c
        for x in e:used[x].add(c)
    def avail(e):return P-set.union(*(used[x] for x in e))
    def install(M):
        assert M is not None
        for e,c in M.items():add(e,c)
    add(A,AL);add(B,BE)
    reserved={}
    if mode=='K5':
        u,v,z=hi;route=hi
        reserved={next(e for e in T if e[2]==v):11,next(e for e in T if e[2]==z):12}
        x=max(N[u]&N[v]);y=max((N[v]&N[z])-{x})
    elif mode=='two-exterior':
        u,v=outside;z=next(w for w in hi if w not in outside);route=[u,v,z]
        reserved={next(e for e in T if e[2]==v):12}
        x=max(N[u]&N[v])
    else:route=outside+[w for w in hi if w not in outside]
    avoid=set(reserved.values());install(reserved)
    for e,c in zip((e for e in T if e[2] in dense),sorted(set(range(13))-avoid)):add(e,c)
    for e in T:
        if e not in co:add(e,max((avail(e)&set(range(13)))-avoid))
    for c,e in zip((AL,BE),H):add(e,c)
    pair=lambda a,b:tuple(sorted((a,b)))
    if mode=='K5':
        r,s=dense
        for p,q,c in ((u,v,AL),(z,r,AL),(u,z,BE),(v,r,BE)):add(pair(p,q),c)
        e=pair(r,s);add(e,min(avail(e)-avoid))
        install(match({e:avail(e)-avoid for e in ww if s in e and e not in co}))
        for e in ww:
            if e not in co:add(e,min(avail(e)-avoid))
    elif mode=='two-exterior':
        add(pair(u,v),AL)
        add(pair(u,H[0][2]),BE);add(pair(v,H[0][1]),BE)
        install(list_color_graph({e:avail(e)-avoid for e in ww if e not in co}))
    else:install(list_color_graph({e:avail(e) for e in ww}))
    for w in route:
        if mode=='K5' and w==u:add((x,u),11)
        if mode=='K5' and w==v:add((y,v),12)
        if mode=='two-exterior' and w==u:add((x,u),12)
        L={(p,w):avail((p,w)) for p in sorted(N[w]) if (p,w) not in co}
        if mode=='K5' and w==u and (y,u) in L:
            L[y,u].discard(12);assert d[y]==3
            stats['linked K5 reserve protected at first hub']+=1
        if mode=='K5' and w==v:assert len(L[x,v])>=5
        if mode=='K5' and w==z:assert len(L[y,z])>=6
        if mode=='two-exterior' and w==v:assert len(L[x,v])>=6
        if w==route[-1] and mode=='other':
            K=P-used[w]
            for p in range(5,7):
                for subset in combinations(L,p):
                    common=set.intersection(*(K-L[e] for e in subset))
                    assert len(common&AN)<=(1 if p==5 else 0)
                    stats['third hub anchor checks']+=1
        install(match(L))
    F={e:avail(e) for e in ab};assert all(len(s)>=3 for s in F.values())
    install(residual(F,stats))
    assert co.keys()==set(all_long)|missing
    seen=Counter(p for e in co for p in combinations(e,2));assert seen==Counter(combinations(X,2))
    for x in X:
        colors=[c for e,c in co.items() if x in e];assert len(colors)==len(set(colors))
    stats['literal controls']+=1;stats['pair owners']+=len(seen)

def main():
    rng=random.Random(15082)
    alt=((0,1,2,3,4),(1,0,3,4,2),(2,3,4,0,1),(3,4,1,2,0),(4,2,0,1,3))
    latin=[[(a,b,W[M[a][b-5]]) for a,b in product(A,B)] for M in (tuple(tuple((a+b)%5 for b in range(5)) for a in A),alt)]
    defs={}
    patterns=[q for q in combinations_with_replacement(range(6),5) if sum(q)==9]
    for full in latin:
        by={w:[e for e in full if e[2]==w] for w in W}
        for part in patterns:
            for _ in range(300):
                drop=tuple(e for c,w in zip(rng.sample(part,5),W) for e in rng.sample(by[w],c))
                d=Counter(x for e in drop for x in e)
                if max(d[x] for x in A+B)>3:continue
                shape=tuple(tuple(sorted(d[x] for x in g)) for g in (A,B,W))
                hubs=[w for w in W if d[w]>=2]
                Ns={w:{x for e in drop if w in e for x in e[:2]} for w in hubs}
                marked=tuple(sorted((tuple(sorted((d[u],d[v]))),len(Ns[u]&Ns[v])) for u,v in combinations(hubs,2)))
                defs.setdefault((shape,marked),(full,drop))
    fixtures=[set(full)-set(drop) for full,drop in defs.values()]
    moved=[]
    for T in fixtures:
        options=[(e,(e[0],e[1],w)) for e in sorted(T) for w in W if w!=e[2] and all(len(set(q)&{e[0],e[1],w})<=1 for q in T-{e})]
        if options:
            e,f=rng.choice(options);moved.append((T-{e})|{f})
    stats=Counter()
    for H in torsos():
        for T in fixtures+moved:
            t=sorted(T);rng.shuffle(t);check(t,H,stats)
    print(json.dumps({'fixtures':len(fixtures),'compatible moves':len(moved),'stats':dict(sorted(stats.items()))},indent=2))

if __name__=='__main__':main()
