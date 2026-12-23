from itertools import combinations,permutations
from collections import Counter
from pysat.solvers import Cadical195
import json,sys
from pathlib import Path
from planning import plan,PROFILES
from verify import A,W,V,pairs,geometry,verify

def mc(L,width):
    P=[[width*i+c+1 for c in range(width)] for i in range(len(L))];cl=list(P)
    for p in P:cl.extend((-a,-b) for a,b in combinations(p,2))
    for i,j in combinations(range(len(L)),2):
        if set(L[i])&set(L[j]):cl.extend((-a,-b) for a,b in zip(P[i],P[j]))
    with Cadical195(bootstrap_with=cl) as S:
        assert S.solve();return [(i-1)%width for i in S.get_model() if 0<i<=width*len(L)]

def deg(e):return Counter(v for t in e for v in t)

def match(e,need,ban):
    opt={a:[b for x,b in sorted(e) if x==a and b not in ban] for a in A-ban};vv=sorted(opt,key=lambda a:(a not in need,len(opt[a]),a));
    def go(at,miss,acc,use):
        if not miss:return acc
        if at==len(vv):return None
        a=vv[at]
        for b in opt[a]:
            if b in use:continue
            M=go(at+1,miss-{a,b},acc+[(a,b)],use|{b})
            if M is not None:return M
        return go(at+1,miss,acc,use) if a not in miss else None
    R=go(0,need,[],set());assert R is not None;return R

def produce(rec):
    T,e,marks,G,Ia,Iw,profile=geometry(rec);ex=[tuple(v for v in z if v in A) for z in e]; order,s,rr=plan(profile,ex);ec=[e[i] for i in order];B=[tuple(z for z in e0 if z in W)[0] for e0 in ec];regular=set(marks);d=[]
    for a in s:
        if a is None:d.append(None);continue
        opts=sorted(t for t in regular if t[0]==a and not set(t)&set(B));
        if len(opts)==0:
            i=len(d);opts=sorted(t for t in regular if t[0]==a and B[i] not in t)
        x=opts[0];regular.remove(x);d.append(x)
    # In the double removal from one row, use two of the at least two marks avoiding both exception contacts.
    if s[0] is not None and s[0]==s[1]:assert all(not set(t)&set(B) for t in d)
    Wrow={v:sorted(t for t in regular if t[0]==v) for v in A};chosen=None
    for perm in permutations(range(1,8)):
        labels=dict(zip(sorted(W),(0,*perm)))
        def C(p):x,y=p;return (labels[x]^labels[y])-1
        if all(len(set(C(t[1:]) for t in row))==len(row) for row in Wrow.values()):chosen={t:C(t[1:]) for t in regular};break
    assert chosen is not None; ban=[{chosen[t] for t in Wrow[a]} for a in range(7)];p=[[8*i+c+1 for c in range(8)] for i in range(len(Ia))];cl=list(p)
    for a,l in zip(p,Ia):
        cl.extend([-x,-y] for x,y in combinations(a,2)); cl.extend([-a[c]] for c in set().union(*(ban[v] for v in l)))
    for i,j in combinations(range(len(Ia)),2):
        if set(Ia[i])&set(Ia[j]):cl.extend([-x,-y] for x,y in zip(p[i],p[j]))
    with Cadical195(bootstrap_with=cl) as sol:
        assert sol.solve();cs=[(i-1)%8 for i in sol.get_model() if 0<i<=8*len(Ia)]
    ordinary={**dict(zip(Ia,cs)),**{t:C(t) for t in Iw},**chosen}
    sp=[[ec[i]]+([d[i]] if d[i] else []) for i in range(2)];b=[set().union(*map(set,f)) for f in sp]
    DD=deg(G);W7={w for w in W if DD[w]==7};other={w for w in (set(d[1])&W if d[1] else ()) if DD[w]==6};m8=match(G,W7|other,b[0]);G1=G-set(m8);DD1=deg(G1);assert max(DD1.values(),default=0)<=6
    X={v for v in V if DD1[v]==6};assert not X&b[1];m9=match(G1,X,b[1]);rest=sorted(G1-set(m9));assert max(deg(rest).values(),default=0)<=5
    final={**ordinary,**{t:8 for t in sp[0]+m8},**{t:9 for t in sp[1]+m9},**dict(zip(rest,[10+i for i in mc(rest,5)]))};out=dict(id=rec['id'],lines=list(final),colours=list(final.values()),special_lifts=d,matching8=m8,matching9=m9);verify(rec,out);return out

if __name__=='__main__':
    for l in Path(sys.argv[1]).read_text().splitlines(): print(json.dumps(produce(json.loads(l))))
