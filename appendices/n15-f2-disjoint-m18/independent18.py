from independent import A,B,W,X,P,AL,BE,torsos,match,list_color_graph,split_hubs
from collections import Counter,defaultdict
from itertools import combinations,product
import json,random

def check(T,H,stats):
    longs=(A,B,*T,*H); covered=set()
    for e in longs:
        pairs=set(combinations(e,2));assert not covered&pairs;covered|=pairs
    missing=set(combinations(X,2))-covered
    rw=sorted(e for e in missing if e[0] in W)
    pw=sorted(e for e in missing if e[0] not in W and e[1] in W)
    ab=sorted(missing-set(rw)-set(pw))
    d={x:5-sum(x in e for e in T) for x in X}
    assert len(T)==18 and len(ab)==7 and len(pw)==14
    for g in (A,B,W):assert sum(d[x] for x in g)==7
    for x in X:
        assert sum(x in e for e in pw)==(2 if x in W else 1)*d[x]
        if x not in W:assert sum(x in e for e in ab)==d[x]
    used=[set() for _ in X];co={}
    def add(e,c):
        assert e not in co and all(c not in used[x] for x in e)
        co[e]=c
        for x in e:used[x].add(c)
    def lists(es):return {e:P-set.union(*(used[x] for x in e)) for e in es}
    def install(res):
        assert res is not None
        for e,c in res.items():add(e,c)
    def star(w):return lists(e for e in pw if w in e and e not in co)
    def hall(L):
        for r in range(1,len(L)+1):
            for group in combinations(L,r):assert len(set.union(*(L[e] for e in group)))>=r, (T,H,L,group)
        return match(L)
    def common(K,L):return set.intersection(*(K-s for s in L.values()))
    def neighbors(w):return {a for a,z in pw if z==w}
    hubs=sorted((w for w in W if d[w]>=2),key=lambda w:(d[w],w))
    shape=tuple(d[w] for w in hubs)
    h=next((x for x in A+B if d[x]>=4),None)
    C=set()
    def all_core(w):
        N=neighbors(w);return [e for e in T if set(e[:2])<=N]
    add(A,AL);add(B,BE)
    if (h is None or d[h]==4) and hubs and d[hubs[-1]] in (3,4):
        core=all_core(hubs[-1]);assert len(core)<=15
        pre=core[:13]
        if shape==(3,3) and len(neighbors(hubs[0])&neighbors(hubs[1]))==2:
            pre += [e for e in all_core(hubs[0]) if e not in pre][:5]
        assert len(pre)<=13
        for i,e in enumerate(pre):add(e,i)
    else:core=[]
    for e in T:
        if e not in co:add(e,max(lists([e])[e]&set(range(13))))
    C={co[e] for e in core}
    own=AL if h is None or h in A else BE
    opp=AL+BE-own
    marks={}
    if h is not None:
        if d[h]==4 and shape==(2,2,2):
            possible=[w for w in hubs if (h,w) in pw];assert len(possible)==3
        else:possible=[w for w in W if (h,w) in pw and d[w]==1]
        if len(H)==2 and set(possible)<=set(H[1]):H=H[::-1]
        avoid=dict(zip((own,opp),H))
        walpha=None
        if d[h]==5:
            pairs=[(w,b) for w,b in product(W,possible) if w!=b and w not in avoid.get(own,()) and b not in avoid.get(opp,())]
            walpha,wbeta=max(pairs,key=lambda wb: (int(d[wb[0]]>=2),wb))
            marks[walpha]=own
        else:wbeta=min(w for w in possible if w not in avoid.get(opp,()))
        marks[wbeta]=opp
    for e,c in zip(H,(own,opp)):add(e,c)
    wl=lists(rw)
    for e,s in wl.items():
        s.difference_update(marks[w] for w in e if w in marks)
        assert len(s)>=5-len(H)
    install(list_color_graph(wl))
    assert all(c not in used[w] for w,c in marks.items())
    if h is not None:
        add((h,wbeta),opp)
        if d[h]==5:
            b0=min(b for b,w in pw if w==walpha and (b in A)!=(h in A))
            add((b0,walpha),own)
            stats['private 5, hub mark '+('own' if d[walpha]==2 else 'opposite' if d[wbeta]==2 else 'neither')]+=1
        for w in sorted(hubs,key=lambda w:(w!=wbeta,-d[w],h in neighbors(w),w)):
            L=star(w)
            if d[h]==4 and d[w]==3 and h in neighbors(w):
                a=(h,w);assert len(L[a])>=6
                assert len(set.union(*(s for e,s in L.items() if e!=a)))>=5
                stats['private 4 plus W 3: five-list Hall check']+=1
            if d[h]==4 and shape==(2,2,2):
                if w==wbeta:
                    assert sorted(map(len,L.values()))[0]>=2
                    assert sorted(map(len,L.values()))[1]>=3
                    stats['editorial fix mark high W']+=1
                else:assert len(L[h,w])>=4
            install(hall(L))
    elif shape==(2,2):
        u,v=hubs;install(split_hubs(star(u),star(v),u,v,stats))
    elif shape==(2,2,2):
        first=next((w for w in hubs if used[w]&{AL,BE}),None)
        if first is not None:
            stats['three W 2 with anchor']+=1
            for w in (first,*(w for w in hubs if w!=first)):install(hall(star(w)))
        else:
            stats['three W 2 without anchor']+=1
            b=max(B,key=lambda b:sum(b in neighbors(w) for w in hubs));assert d[b]>=2
            hits=[w for w in hubs if b in neighbors(w)]
            u,v=hits[0],hits[-1];q=next(w for w in hubs if w not in (u,v))
            for w in (u,q):
                L=star(w)
                if (b,w) in L:L[b,w].discard(AL)
                install(hall(L))
            install(hall(star(v)))
    elif shape==(2,2,3):
        a,b,w=hubs;f=next(iter(sorted(neighbors(a)&neighbors(b)&set(B))),None)
        for z in (w,a,b):
            L=star(z)
            if f is not None and z!=b and (f,z) in L:L[f,z].discard(AL)
            install(hall(L))
        stats['W (3,2,2) protected B' if f is not None else 'W (3,2,2) disjoint B']+=1
    elif shape in ((2,3),(3,3)):
        u,v=hubs;K=P-used[v];N=neighbors(u)&neighbors(v);s=len(N)
        U,V=star(u),star(v)
        assert not common(K,V)
        stats[str(shape)+' shared '+str(s)]+=1
        if shape==(2,3) and s==4:
            x=max(N);danger=(set.intersection(*(K-col for e,col in V.items() if e[0]!=x))-{AL,BE})
            assert len(danger)<=3
            if danger:stats['danger color exists']+=1
            if U[x,u]&danger:stats['danger color occurs on marked edge']+=1
            U[x,u]-=danger
        if shape==(3,3):
            assert s>=2 and len(core)<=10-s
            if s>=4:
                marked=next(mark for mark in combinations(sorted(N),s-3) if len({x//5 for x in neighbors(u)-set(mark)})==2)
                taken=set()
                for x in marked:
                    D=(set.intersection(*(K-col for e,col in V.items() if e[0]!=x))-{AL,BE})
                    assert len(D)<=3 and D<=C and not taken&D
                    taken|=D;U[x,u]-=D
                    if D:stats['(3,3,1) nonempty D_x']+=1
                stats['D_x disjoint, marks '+str(s-3)]+=1
        install(hall(U));V=star(v)
        assert len(common(K,V))<=3
        for group in combinations(V,5):assert len(common(K,{e:V[e] for e in group}))<=4
        install(hall(V))
    else:
        for w in (hubs[::-1] if shape==(2,5) else hubs):
            L=star(w);K=P-used[w]
            if shape==(3,4) and d[w]==3:
                assert len(all_core(w))<=6
                stats['W (4,3) painted 3 before 4']+=1
            if d[w]==4:
                for group in combinations(L,7):assert len(common(K,{e:L[e] for e in group}))<=2
                assert len(common(K,L))<=1
            install(hall(L))
    for w in W:
        if d[w]==1:install(hall(star(w)))
    assert min(map(len,lists(ab).values()))>=3
    if h is not None:
        F=lists(e for e in ab if h in e)
        assert min(map(len,F.values()))>=4
        if d[h]==5:
            assert len(next(s for e,s in F.items() if b0 in e))>=5
            stats['private 5 double anchor overlap']+=1
        R=lists(e for e in ab if h not in e)
        G=set.intersection(*(set(e) for e in R)) if len(R)==3 else set()
        if G:
            r=G.pop(); same=(r in A)==(h in A)
            stats['AB triangle '+('same' if same else 'opposite')+' side']+=1
            if not same:
                ar=tuple(sorted((h,r)));S=set.union(*R.values())
                if len(S)==3 and ar in F:
                    assert len(F[ar]-S)>=1
                    F[ar]-=S
                    stats['opposite triangle forced outside terna']+=1
                install(hall(F))
            else:
                F0=hall(F)
                linked={e:next((f for f in F if set(e)&set(f)),None) for e in R}
                remain={e:s-({F0[linked[e]]} if linked[e] is not None else set()) for e,s in R.items()}
                if len(set.union(*remain.values()))==2:
                    S=set.union(*remain.values());assert all(f is not None for f in linked.values())
                    f=next((f for f in linked.values() if F[f]-set(F0.values())),None)
                    if f is not None:F0[f]=min(F[f]-set(F0.values()))
                    else:
                        f,g=sorted(linked.values())[:2];F0[f],F0[g]=F0[g],F0[f]
                    stats['same triangle had to change SDR']+=1
                install(F0)
            install(hall(lists(R)))
        else:
            install(hall(F));install(list_color_graph(lists(R)))
    else:
        todo=set(ab);trail=[]
        while todo:
            e=min(todo,key=lambda e:sum(bool(set(e)&set(f)) for f in todo))
            if sum(bool(set(e)&set(f)) for f in todo)>3:break
            trail.append(e);todo.remove(e)
        if todo:
            left={a for a,b in todo};right={b for a,b in todo}
            assert sorted([len(left),len(right)])==[2,3] and todo==set(product(left,right))
            stats['AB prism core']+=1
            install(list_color_graph(lists(sorted(todo))))
        for e in trail[::-1]:add(e,min(lists([e])[e]))
    assert co.keys()==set(longs)|missing, (T,H,shape,h, sorted((set(longs)|missing)-co.keys()), sorted(co.keys()-(set(longs)|missing)))
    seen=Counter(p for e in co for p in combinations(e,2));assert seen==Counter(combinations(X,2))
    for x in X:
        colors=[c for e,c in co.items() if x in e];assert len(colors)==len(set(colors))
    stats['literal controls']+=1;stats['pair owners']+=len(seen)

def main():
    rng=random.Random(96339)
    alt=((0,1,2,3,4),(1,0,3,4,2),(2,3,4,0,1),(3,4,1,2,0),(4,2,0,1,3))
    latin=[[(a,b,W[M[a][b-5]]) for a,b in product(A,B)] for M in (tuple(tuple((a+b)%5 for b in range(5)) for a in A),alt)]
    defs=defaultdict(list)
    for full in latin:
        for drop in combinations(full,7):
            d=Counter(x for e in drop for x in e)
            shape=tuple(tuple(sorted(d[x] for x in g)) for g in (A,B,W))
            y=[w for w in W if d[w]>=2]
            shared=len(set.intersection(*({x for e in drop if w in e for x in e[:2]} for w in y))) if len(y)==2 else 0
            key=(shape,shared)
            if len(defs[key])<12:defs[key].append((full,drop))
    fixtures=[set(full)-set(drop) for group in defs.values() for full,drop in rng.sample(group,min(1,len(group)))]
    for full in latin:
        for r in (2,3):
            base={e for e in full if e[0]>=r or e[1]>=5+5-r}
            fixtures.append(base-{min(base)})
    moved=[]
    for T in fixtures:
        for i in range(2):
            candidates=[(e,(e[0],e[1],w)) for e in sorted(T) for w in W if w!=e[2] and all(len(set(q)&{e[0],e[1],w})<=1 for q in T-{e})]
            if not candidates:break
            e,f=rng.choice(candidates);T=(T-{e})|{f};moved.append(T)
    stats=Counter()
    for H in torsos():
        for T in fixtures+moved:
            t=sorted(T);rng.shuffle(t);check(t,H,stats)
    print(json.dumps({'fixtures':len(fixtures),'compatible moves':len(moved),'initial signatures':len(defs),'stats':dict(sorted(stats.items()))},indent=2))

if __name__=='__main__':main()
