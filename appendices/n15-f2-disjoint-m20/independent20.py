from independent import A,B,W,X,P,AL,BE,torsos,match,list_color_graph,split_hubs
from collections import Counter,defaultdict
from itertools import combinations,product
import json,random

def degeneracy(E):
    todo=set(E);order=[]
    while todo:
        e=min(todo,key=lambda e:sum(bool(set(e)&set(f)) for f in todo))
        assert sum(bool(set(e)&set(f)) for f in todo)<=3
        order.append(e);todo.remove(e)
    return order[::-1]

def check(T,H,stats):
    long=(A,B,*T,*H)
    covered=set()
    for e in long:
        pairs=set(combinations(e,2));assert not(covered & pairs);covered |= pairs
    missing=set(combinations(X,2))-covered
    check_lines=set(long)|missing
    rw=sorted(e for e in missing if e[0] in W)
    pw=sorted(e for e in missing if e[0] not in W and e[1] in W)
    ab=sorted(missing-set(rw)-set(pw))
    assert len(T)==20 and len(ab)==5 and len(pw)==10
    d={x:5-sum(x in e for e in T) for x in X}
    for block in (A,B,W):assert sum(d[x] for x in block)==5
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
        for e,c in res.items():add(e,c)
    def star(w):return lists(e for e in pw if w in e and e not in co)
    def hall(ls):
        for r in range(1,len(ls)+1):
            for group in combinations(ls,r):assert len(set.union(*(ls[e] for e in group)))>=r
        return match(ls)
    def common(K,L):return set.intersection(*(K-s for s in L.values()))
    def neighbors(w):return {e[0] for e in pw if e[1]==w}
    add(A,AL);add(B,BE)
    h=next((x for x in A+B if d[x]>=4),None)
    wide=next((w for w in W if d[w] in (3,4)),None)
    core=[]
    if h is None and wide is not None:
        N=neighbors(wide);core=[e for e in T if {e[0],e[1]}<=N];assert len(core)<=13
    C=set(range(len(core)));install(dict(zip(core,sorted(C))))
    for e in T:
        if e not in co:add(e,max(lists([e])[e]&set(range(13))))
    own=AL if h is None or h in A else BE
    opp=AL+BE-own
    marks={}
    if h is not None:
        singleton=[w for w in W if (h,w) in pw and d[w]==1]
        if len(H)==2 and set(singleton)<=set(H[1]):H=H[::-1]
        allowed=dict(zip((own,opp),H))
        walpha=None
        if d[h]==5:
            walpha=max(w for w in singleton if w not in allowed.get(own,()))
            marks[walpha]=own
        wbeta=min(w for w in singleton if w!=walpha and w not in allowed.get(opp,()))
        marks[wbeta]=opp
    for e,c in zip(H,(own,opp)):add(e,c)
    wl=lists(rw)
    for e,s in wl.items():
        s.difference_update(marks[w] for w in e if w in marks)
        assert len(s)>=5-len(H)
    install(list_color_graph(wl))
    assert all(c not in used[w] for w,c in marks.items())
    assert all(len(s)>=sum(d[x] for x in e) for e,s in lists(pw).items())
    if h is not None:
        stats[f'private {d[h]} on {"A" if h in A else "B"}']+=1
        add((h,wbeta),opp)
        if d[h]==4:
            install(hall(star(wbeta)))
            if any(d[w]==2 for w in W):
                stats['private 4 plus W 2']+=1
                install(hall(star(next(w for w in W if d[w]==2))))
        else:
            install(hall(lists(e for e in pw if h in e and e not in co)))
            e=next(e for e in pw if walpha in e and h not in e)
            add(e,own)
            b0=e[0]
        for w in W:install(hall(star(w)))
        final=lists(e for e in ab if h in e)
        assert all(len(s)>=4 for s in final.values())
        if d[h]==5:
            special=next(e for e in final if b0 in e)
            assert len(final[special])>=5
            stats['double overlap']+=1
        install(hall(final))
        for e,s in lists(e for e in ab if e not in co).items():add(e,min(s))
    else:
        hubs=sorted((w for w in W if d[w]>=2),key=lambda w:(d[w],w))
        shape=tuple(sorted((d[w] for w in hubs),reverse=True));stats['W '+str(shape)]+=1
        if shape==(2,2):
            v,u=hubs;install(split_hubs(star(v),star(u),v,u,stats))
        elif shape==(3,2):
            v,u=hubs;U0=star(u);V=star(v);K=P-used[u]
            assert not common(K,U0)
            sh=len(neighbors(v)&neighbors(u));stats[f'W (3,2) shared {sh}']+=1
            if sh==4:
                assert len(C)==4
                at_v=used[v]&{AL,BE};stats['force outside C '+('with anchor' if at_v else 'without anchor')]+=1
                e=next(e for e,s in V.items() if s-C)
                c=min(V[e]-C);add(e,c);install(hall(star(v)))
            else:install(hall(V))
            U=star(u)
            assert min(map(len,U.values()))>=4
            assert len(common(K,U))<=3
            for group in combinations(U,5):assert len(common(K,{e:U[e] for e in group}))<=4
            install(hall(U))
        elif hubs:
            w=hubs[0];K=P-used[w];L=star(w)
            if d[w]==5:
                for group in combinations(L,8):
                    c=common(K,{e:L[e] for e in group})
                    assert len(c)<=(3 if sum(e[0] in A for e in group)==4 else 0)
                    stats['W 5 eight leaves balanced' if sum(e[0] in A for e in group)==4 else 'W 5 eight leaves unbalanced']+=1
            install(hall(L))
        for w in W:
            if d[w]==1:
                L=star(w);assert len(L)==2 and min(map(len,L.values()))>=2
                install(hall(L))
        assert min(map(len,lists(ab).values()))>=3
        for e in degeneracy(ab):add(e,min(lists([e])[e]))
    assert co.keys()==check_lines
    seen=Counter(p for e in co for p in combinations(e,2));assert seen==Counter(combinations(X,2))
    for x in X:
        cs=[c for e,c in co.items() if x in e];assert len(cs)==len(set(cs))
    stats['partitions and colorings']+=1;stats['pair owners']+=len(seen)

def main():
    rng=random.Random(602540)
    alt=((0,1,2,3,4),(1,0,3,4,2),(2,3,4,0,1),(3,4,1,2,0),(4,2,0,1,3))
    latin=[[(a,b,W[M[a][b-5]]) for a,b in product(A,B)] for M in (tuple(tuple((a+b)%5 for b in range(5)) for a in A),alt)]
    defs=defaultdict(list)
    for full in latin:
        for drop in combinations(full,5):
            n=Counter(x for e in drop for x in e)
            shape=tuple(tuple(sorted(n[x] for x in block)) for block in (A,B,W))
            y=[w for w in W if n[w]]
            shared=len(set.intersection(*({x for e in drop if w in e for x in e[:2]} for w in y))) if sorted(n[w] for w in y)==[2,3] else 0
            defs[shape,shared].append((full,drop))
    fixtures=[set(full)-set(drop) for group in defs.values() for full,drop in rng.sample(group,min(len(group),2))]
    moved=[]
    for T in fixtures:
        for i in range(3):
            candidates=[(e,(e[0],e[1],w)) for e in sorted(T) for w in W if w!=e[2] and all(len(set(q)&{e[0],e[1],w})<=1 for q in T-{e})]
            if not candidates:break
            e,f=rng.choice(candidates);T=(T-{e})|{f};moved.append(T)
    stats=Counter()
    for H in torsos():
        for T in fixtures+moved:
            t=sorted(T);rng.shuffle(t);check(t,H,stats)
    for ab in combinations(product(A,B),5):
        deg=Counter(x for e in ab for x in e)
        if max(deg.values())<=3:
            degeneracy(ab);stats['AB shapes checked with max degree 3 or less']+=1
    print(json.dumps({'fixtures':len(fixtures),'compatible moves':len(moved),'initial signatures':len(defs),'stats':dict(sorted(stats.items()))},indent=2))

if __name__=='__main__':main()
