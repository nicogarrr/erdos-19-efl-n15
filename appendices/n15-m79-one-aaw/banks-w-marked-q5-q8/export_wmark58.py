#!/usr/bin/env python3
import itertools as I,json,sys
V=tuple(range(8)); E=tuple(I.combinations(V,2)); G=list(I.permutations(V)); root=(0,1,2)
output=sys.argv[-1]
def put(f,row):print(json.dumps(row,separators=(',',':')),file=f)
def transport(H,g):return tuple(sorted(tuple(sorted(g[v] for v in t)) for t in H))
def dfs(W,free,counts):
    if not W:return []
    w,*tail=W
    for c in free[w]:
        if counts[c]>=4:continue
        counts[c]+=1;rest=dfs(tail,free,counts);counts[c]-=1
        if rest is not None:return [c,*rest]
    return None
bank=sorted((r for path in sys.argv[1:-1] for r in map(json.loads,open(path)) if len(r["pure"]) in range(5,9)),key=lambda r:(len(r['pure']),r['pure']))
with open(output+'/wmark58-palette.jsonl','w') as fp,open(output+'/wmark58-orbits.jsonl','w') as fo,open(output+'/wmark58-reserve.jsonl','w') as fr:
    for i,row in enumerate(bank):
        H=tuple(map(tuple,row['pure']));q=len(H);assert q in range(5,9)
        L=sorted(list(H)+[e for e in E if not any(set(e)<=set(t) for t in H)])
        col=row['bank'][0];free=[sorted(set(V)-{c for l,c in zip(L,col) if w in l}) for w in V]
        orb={}
        for g in G:
            HH=transport(H,g)
            orb.setdefault(HH,g)
        nroot=sum(HH[0]==root for HH in orb)
        put(fp,dict(id=i,q=q,pure=H,line=L,col=col,free=free,orbit=len(orb),rooted=nroot))
        for HH,g in sorted(orb.items()):
            if HH[0]==root:put(fo,dict(q=q,pure012=HH,rep=i,rep_to_pure012=g))
        done={}
        for orient,M in (("D",((0,1),(2,3))), ("A",((0,1),(0,2))), ("W",((0,1),(2,3)))):
            contacts=((w,w) for w in V) if orient=="W" else I.permutations(V,2)
            for x,y in contacts:
                omit=(x, next(v for v in V if v!=x)) if x==y else (x,y)
                cols=tuple(w for w in V if w not in omit)
                for mark in (t for t in L if len(t)==2):
                    k=col[L.index(mark)]
                    key=(cols,k)
                    if key not in done:
                        before=[0]*8;before[k]=1
                        c=dfs(cols,free,before)
                        assert c is not None,(q,H,orient,x,y,mark)
                        done[key]=c
                    c=done[key]
                    for a in range(7):
                        if (a in M[0] and x in mark) or (a in M[1] and y in mark):continue
                        r=list(cols);r.insert(a,None)
                        colours=c.copy();colours.insert(a,k)
                        put(fr,dict(q=q,pure=H,rep=i,orientation=orient,contacts=[x,y],omittedW=omit,pairA=M,
                                    markA=a,markW=mark,markHue=k,W_by_A=r,col_by_A=colours))
