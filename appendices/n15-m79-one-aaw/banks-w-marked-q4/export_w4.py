#!/usr/bin/env python3
import itertools as I,json,sys
V=tuple(range(8)); E=tuple(I.combinations(V,2)); G=list(I.permutations(V)); root=(0,1,2)
output=sys.argv[2]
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
bank=sorted((r for r in map(json.loads,open(sys.argv[1])) if len(r["pure"])==4),key=lambda r:(len(r['pure']),r['pure']))
with open(output+'/w4-palette.jsonl','w') as fp,open(output+'/w4-orbits.jsonl','w') as fo,open(output+'/w4-reserve.jsonl','w') as fr:
    for i,row in enumerate(bank):
        H=tuple(map(tuple,row['pure']));q=len(H);assert q == 4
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
        M=((0,1),(0,2))
        for x,y in I.permutations(V,2):
            cols=[w for w in V if w not in (x,y)]
            for mark in (t for t in L if len(t)==2):
                k=col[L.index(mark)]
                before=[0]*8;before[k]=1
                c=dfs(cols,free,before)
                assert c is not None,(q,H,x,y,mark)
                for a in range(7):
                    if (a in M[0] and x in mark) or (a in M[1] and y in mark):continue
                    r=cols.copy();r.insert(a,None)
                    colours=c.copy();colours.insert(a,k)
                    put(fr,dict(q=q,pure=H,rep=i,contacts=[x,y],omittedW=[x,y],pairA=M,
                                markA=a,markW=mark,markHue=k,W_by_A=r,col_by_A=colours))
