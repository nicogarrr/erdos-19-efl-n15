from itertools import combinations, product
from collections import Counter, defaultdict
import random, json
A, B, W = (tuple(range(i,i+5)) for i in (0,5,10))
X=A+B+W
P=set(X)
AL,BE=13,14

def torsos():
    yield ()
    tr=list(combinations(W,3))
    yield from ((e,) for e in combinations(W,4))
    yield from ((e,) for e in tr)
    yield from ((e,f) for e,f in combinations(tr,2) if len(set(e)&set(f))==1)

def match(lists):
    out={}
    def augment(e,seen):
        for c in sorted(lists[e]):
            if c in seen:continue
            seen.add(c)
            if c not in out or augment(out[c],seen):
                out[c]=e
                return True
        return False
    for e in lists:
        if not augment(e,set()):return None
    return {e:c for c,e in out.items()}

def list_color_graph(lists):
    original={e:set(s) for e,s in lists.items()}
    def rec(L):
        if not L:return {}
        e=min(L,key=lambda e:len(L[e]))
        for c in sorted(L[e]):
            tail=rec({f:(s-{c} if set(e)&set(f) else s) for f,s in L.items() if f!=e})
            if tail is not None:return {e:c,**tail}
        return None
    res=rec(original)
    assert res is not None
    return res

def split_hubs(U,V,u,v,stats):
    U={e[1] if e[0]==u else e[0]:s for e,s in U.items()}
    V={e[1] if e[0]==v else e[0]:s for e,s in V.items()}
    common=U.keys()&V.keys()
    stats['two hubs shared '+str(len(common))]+=1
    drop=lambda first:{x:s-({first[x]} if x in first else set()) for x,s in V.items()}
    if not common:first=match(U)
    elif V.keys()-common:
        x=min(common);s=V[min(V.keys()-common)]
        bad={c for c in V[x] if len(s)==3 and V[x]-{c}==s}
        if bad:stats['avoidance color actually in U' if U[x]&bad else 'avoidance color not in U']+=1
        c=min(U[x]-bad)
        rest={y:t-{c} for y,t in U.items() if y!=x}
        if len(common)==1:
            assert len({y//5 for y in rest})==2
            assert not(len(set.union(*rest.values()))<3)
        first={x:c,**match(rest)}
    else:
        first=match(U)
        S=set.union(*drop(first).values())
        if len(S)==3:
            stats['four shared SDR changed']+=1
            colors=set(first.values())
            for x in U:
                if U[x]-colors:
                    first[x]=min(U[x]-colors)
                    stats['SDR changed by replacement']+=1
                    break
            else:
                x,y=sorted(U)[:2];first[x],first[y]=first[y],first[x]
                stats['SDR changed by swap']+=1
    second=match(drop(first));assert second is not None
    return {**{tuple(sorted((u,x))):c for x,c in first.items()},**{tuple(sorted((v,x))):c for x,c in second.items()}}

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
    assert len(ab)==4 and len(pw)==8 and len(T)==21
    d={x:5-sum(x in e for e in T) for x in X}
    assert all(sum(d[x] for x in block)==4 for block in (A,B,W))
    assert all(sum(x in e for e in pw)==(2 if x in W else 1)*d[x] for x in X)
    assert all(sum(x in e for e in ab)==d[x] for x in A+B)
    used=[set() for _ in X]; co={}
    def add(e,c):
        assert e not in co and all(c not in used[x] for x in e)
        co[e]=c
        for x in e:used[x].add(c)
    def lists(es):return {e:P-set.union(*(used[x] for x in e)) for e in es}
    def install(res):
        for e,c in res.items():add(e,c)
    add(A,AL);add(B,BE)
    core=[e for e in T if d[e[0]] and d[e[1]]];assert len(core)<=12
    install(dict(zip(core,range(13))))
    for e in T:
        if e not in co:add(e,max(lists([e])[e]&set(range(13))))
    h=next((x for x in A+B if d[x]==4),None)
    block_anchor=AL if h is None or h in A else BE
    other_anchor=AL+BE-block_anchor
    for e,c in zip(H,(block_anchor,other_anchor)):add(e,c)
    w0=next((w for w in W if d[w] and other_anchor not in used[w]),None) if h is not None else None
    if h is not None:assert w0 is not None
    wl=lists(rw)
    if w0 is not None:
        for e,s in wl.items():
            if w0 in e:s.discard(other_anchor)
    install(list_color_graph(wl))
    pl=lists(pw);bl=lists(ab)
    assert all(len(s)>=sum(d[x] for x in e) for e,s in pl.items())
    assert all(len(s)>=3+sum(d[x] for x in e) for e,s in bl.items())
    if h is not None:
        stats['private defect four torso '+str(tuple(map(len,H)))]+=1
        add((h,w0),other_anchor)
        install(match(lists(e for e in pw if h in e and e not in co)))
        for w in W:
            install(match(lists(e for e in pw if w in e and e not in co)))
        assert min(map(len,lists(ab).values()))>=4
        install(match(lists(ab)))
    else:
        hubs=[w for w in W if d[w]>=2]
        if len(hubs)==2:
            u,v=hubs
            install(split_hubs(lists(e for e in pw if u in e),lists(e for e in pw if v in e),u,v,stats))
        elif hubs:
            w=hubs[0];L=lists(e for e in pw if w in e)
            stats['single W hub defect '+str(d[w])]+=1
            for r in range(1,len(L)+1):
                for group in combinations(L,r):
                    assert len(set.union(*(L[e] for e in group)))>=r
            if d[w]>=3:
                for group in combinations(L,6):
                    assert not(set.intersection(*(P-used[w]-L[e] for e in group)))
            install(match(L))
        else:stats['no hub']+=1
        for w in W:
            if d[w]==1:
                L=lists(e for e in pw if w in e);assert len(L)==2 and min(map(len,L.values()))>=2
                install(match(L))
        assert all(len(s)>=3 for s in lists(ab).values())
        order=sorted(ab,key=lambda e:-max(d[x] for x in e))
        for e in order:add(e,min(lists([e])[e]))
    assert co.keys()==check_lines
    owners={p:[] for p in combinations(X,2)}
    for e,c in co.items():
        for p in combinations(e,2):owners[p].append(e)
    assert all(len(li)==1 for li in owners.values())
    for x in X:
        cs=[c for e,c in co.items() if x in e];assert len(cs)==len(set(cs))
    stats['complete checked']+=1
    stats['pair owners checked']+=len(owners)

def main():
    rng=random.Random(68207)
    cyc=[(a,b,W[(a+b)%5]) for a,b in product(A,B)]
    alt=((0,1,2,3,4),(1,0,3,4,2),(2,3,4,0,1),(3,4,1,2,0),(4,2,0,1,3))
    ac=[(a,b,W[alt[a][b-5]]) for a,b in product(A,B)]
    defs=defaultdict(list)
    for drop in combinations(cyc,4):
        n=Counter(x for e in drop for x in e)
        defs[tuple(tuple(sorted(n[x] for x in block)) for block in (A,B,W))].append(drop)
    fixtures=[(set(cyc)-set(drop)) for choices in defs.values() for drop in rng.sample(choices,min(3,len(choices)))]
    fixtures.extend(set(ac)-set(rng.sample(ac,4)) for i in range(90))
    fixtures.append({e for e in ac if e[0]>=2 or e[1]>=7})
    # A cell can be recolored whenever the new symbol is absent from both its row and column.
    # Enforce pair uniqueness after each move; do not require Latin completion.
    moved=[]
    for T in fixtures:
        for _ in range(4):
            candidates=[(e,(e[0],e[1],w)) for e in sorted(T) for w in W if w!=e[2] and all(len(set(q)&{e[0],e[1],w})<=1 for q in T-{e})]
            if not candidates:break
            e,new=rng.choice(candidates);T=(T-{e})|{new}
            moved.append(T)
    stats=Counter()
    for H in torsos():
        for T in fixtures+moved:
            t=sorted(T);rng.shuffle(t);check(t,H,stats)
    targeted=Counter()
    # Controlled list fixture: the initial SDR in U necessarily fails on V, forcing the change.
    vertices=(0,1,5,6)
    for extras in (set(),{7}):
        U={(x,10):set(range(4)) | (extras if x==0 else set()) for x in vertices}
        first=match({x:U[x,10] for x in vertices})
        V={(x,11):{4,5,6,c} for x,c in first.items()}
        split_hubs(U,V,10,11,targeted)
    assert targeted['SDR changed by replacement']==targeted['SDR changed by swap']==1
    # One shared private: deliberately put the one avoided color in its first list.
    U={(0,10):{2,3,4,14},(1,10):{0,1,14},(5,10):{3,4,13},(6,10):{3,6,13}}
    V={(0,11):{0,1,2,14},(2,11):{0,1,14},(7,11):{1,2,13},(8,11):{2,3,13}}
    result=split_hubs(U,V,10,11,targeted)
    assert targeted['avoidance color actually in U']==1 and result[0,10]!=2
    print(json.dumps({'candidates':len(fixtures),'compatible_moves':len(moved),'cyclic_defect_signatures':len(defs),'stats':dict(sorted(stats.items())),'targeted_list_fixture':dict(targeted)},indent=2))

if __name__=='__main__': main()
