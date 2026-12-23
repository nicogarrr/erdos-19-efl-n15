#!/usr/bin/env python3
"""Exhaustive normalized cross-stage witnesses for h=1,r=2.
A=0..6; virtual mark owner 6; W=0..7, omitted columns 6,7.
E8 contact=7, mark=(6,v); reserve R={(i,i):i<6}.
Enumerate all locally consistent exceptional projections, E9 contact,
and second mark endpoint. Partition under simultaneous S6 on A/W 0..5.
Each representative gets exact matchings and 5-colour residual, verified.
No pure A/WWW geometry is equated by this table.
"""
from itertools import combinations, product
from pathlib import Path
import json

A=set(range(7)); W=set(range(8)); R={(i,i) for i in range(6)}
ALL=set(product(A,W))
A_PAIRS=list(combinations(sorted(A),2))

def parameters():
    for X8 in A_PAIRS:
      for X9 in A_PAIRS:
        if X8==X9: continue # pair-linearity
        for w9 in sorted(W):
          if w9==7 and set(X8)&set(X9): continue
          for v in [0,1,2,3,4,5,7]:
            F8={(x,7) for x in X8}
            F9={(x,w9) for x in X9}
            FM={(6,6),(6,v)}
            F=F8|F9|FM
            if len(F)!=6 or F&R: continue
            yield X8,X9,w9,v

def adjacent(s,k):
    def f(i):
        if i==k:return k+1
        if i==k+1:return k
        return i
    X8,X9,w9,v=s
    return tuple(sorted(map(f,X8))),tuple(sorted(map(f,X9))),f(w9),f(v)

def ismatch(M):
    return len(M)==len({a for a,w in M})==len({w for a,w in M})

def match(G,As,Ws):
    """Saturate As and Ws. Search matching over all rows in As only."""
    row={a:sorted(w for x,w in G if x==a) for a in As}
    todo=sorted(As,key=lambda a:(len(row[a]),a))
    def go(i,used,M):
        if len(Ws-used)>len(todo)-i:return None
        if i==len(todo):
            return M if Ws<=used else None
        a=todo[i]
        for w in row[a]:
            if w not in used:
                out=go(i+1,used|{w},M+[(a,w)])
                if out is not None:return out
        return None
    return go(0,set(),[])

def full_residual(H):
    """Regularize a 7x8 bipartite graph to a 5-regular 8x8 multigraph.
    Extract five perfect matchings then erase all dummy edges."""
    assert all(sum(x==a for x,w in H)<=5 for a in A)
    assert all(sum(y==w for a,y in H)<=5 for w in W)
    C=[[int((a,w) in H) for w in range(8)] for a in range(8)]
    da=[5-sum(row) for row in C]
    dw=[5-sum(C[a][w] for a in range(8)) for w in range(8)]
    assert sum(da)==sum(dw)
    for a in range(8):
        for w in range(8):
            c=min(da[a],dw[w]);C[a][w]+=c;da[a]-=c;dw[w]-=c
    assert not any(da+dw)
    pending=set(H);parts=[]
    for hue in range(5):
        supp={(a,w) for a in range(8) for w in range(8) if C[a][w]}
        M=match(supp,set(range(8)),set(range(8)))
        assert M is not None
        P=[]
        for a,w in M:
            C[a][w]-=1
            if (a,w) in pending:P.append((a,w));pending.remove((a,w))
        parts.append(sorted(P))
    assert not pending and not any(sum(row) for row in C)
    return parts

def get_witness(s):
    X8,X9,w9,v=s
    F={(a,7) for a in X8}|{(a,w9) for a in X9}|{(6,6),(6,v)}
    G=ALL-F; H=G-R
    assert len(G)==50 and len(H)==44
    assert all(sum(y==w for a,y in H)<=6 for w in W)
    Y={w for w in W if sum(y==w for a,y in H)==6}
    Y8=set(sorted(Y)[:max(0,len(Y)-4)])
    M8=match({(a,w) for a,w in H if a not in X8 and w!=7},A-set(X8),Y8)
    assert M8 is not None
    H-=set(M8)
    Y9={w for w in W if sum(y==w for a,y in H)==6}
    assert len(Y9)<=4
    M9=match({(a,w) for a,w in H if a not in X9 and w!=w9},A-set(X9),Y9)
    assert M9 is not None
    H-=set(M9)
    assert len(H)==34
    P=full_residual(H)
    return dict(E8=[list(X8),7],E9=[list(X9),w9],mark=[6,v],M8=sorted(M8),M9=sorted(M9),remaining=P)

def verify(row):
    X8,w8=row["E8"];X9,w9=row["E9"];m=row["mark"]
    assert w8==7 and m[0]==6 and m[1]!=6
    F={(a,w8) for a in X8}|{(a,w9) for a in X9}|{(6,w) for w in m}
    assert len(F)==6 and not F&R
    G=ALL-F
    used=set(R)
    for X,w,k in [(X8,w8,"M8"),(X9,w9,"M9")]:
        M={tuple(e) for e in row[k]}
        assert len(M)==5 and ismatch(M)
        assert {a for a,b in M}==A-set(X)
        assert w not in {b for a,b in M}
        assert M<=G-used
        used|=M
    assert len(row["remaining"])==5
    for part in row["remaining"]:
        M={tuple(e) for e in part}
        assert len(M)==len(part) and ismatch(M)
        assert M<=G-used
        used|=M
    assert used==G

def main():
    S=set(parameters());seen=set();rows=[];count=0;by_type={}
    for s in sorted(S):
        if s in seen:continue
        orbit={s};todo=[s]
        for x in todo:
            for k in range(5):
                y=adjacent(x,k)
                assert y in S
                if y not in orbit: orbit.add(y);todo.append(y)
        assert not orbit&seen;seen|=orbit
        row=get_witness(s);verify(row)
        row["orbit"]=len(orbit);rows.append(row);count+=len(orbit)
        X8,X9,w9,v=s
        cl="aCommon" if set(X8)&set(X9) else ("wCommon" if w9==7 else "disjoint")
        n_o,n_label=by_type.get(cl,(0,0));by_type[cl]=(n_o+1,n_label+len(orbit))
    assert S==seen and count==len(S)
    print("normalized labelled cases",len(S),"orbits",len(rows),"orbit sum",count)
    for cl in sorted(by_type):print(cl,"orbits",by_type[cl][0],"labelled",by_type[cl][1])
    print("PASS every representative: 50 genuine cross edges = 6 reserves + 10 special matches + 34 residual edges, proper 5 hues")
    p=Path(__file__).with_name("R2-H1-CROSS-TABLES.json")
    out=json.dumps(rows,separators=(",",":"))+"\n"
    if "--check" in __import__("sys").argv:
        assert p.read_text()==out
        print("PASS tables byte-identical")
    else:p.write_text(out)
if __name__=="__main__":main()
