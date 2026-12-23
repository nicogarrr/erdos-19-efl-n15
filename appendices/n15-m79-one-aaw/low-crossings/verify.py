from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
import csv, json, sys

def need(v,why):
    if not v: raise ValueError(why)

def bits(b):
    while b:
        j=(b&-b).bit_length()-1
        yield j
        b^=1<<j

def masks(n,k,sort=False):
    vals=[sum(1<<v for v in s) for s in combinations(range(n),k)]
    return sorted(vals) if sort else vals

def line_data(n,sort,avoid=0):
    E=masks(n,2,sort)
    T=[t for t in masks(n,3,sort) if not avoid or t&avoid!=avoid]
    ow={t:sum(1<<i for i,e in enumerate(E) if e&t==e) for t in T}
    return E,T,ow

def literal_packs(T,ow,length):
    out=set()
    def dfs(start,c,owned,p):
        if not c:
            out.add(p);return
        for j in range(start,len(T)-c+1):
            o=ow[T[j]]
            if not o&owned:dfs(j+1,c-1,owned|o,p|(1<<j))
    dfs(0,length,0,0)
    return out

def lines(P,M,E,T,ow):
    pure=[T[j] for j in bits(P)]; marks=[E[j] for j in bits(M)]; used=0
    for t in pure:
        need(not used&ow[t],'pure pair collision'); used|=ow[t]
    need(not used&M,'marked pair collision')
    return marks+pure+[e for j,e in enumerate(E) if not ((M|used)>>j&1)],len(marks)

def proper(L,code,n):
    need(len(L)==len(code) and all(x in '01234567' for x in code),'colour encoding')
    colors=list(map(int,code)); seen=[0]*n
    for l,c in zip(L,colors,strict=True):
        for v in bits(l):
            need(not seen[v]>>c&1,'improper literal colouring')
            seen[v]|=1<<c
    return colors,seen

def left(dir):
    E,T,ow=line_data(7,False,3); I={t:i for i,t in enumerate(T)}
    forms={}
    for k in range(4):
     for e in range(3):
        ends=set(range(2-e,2)); special=set(range(2,2+max(0,k+e-2))); ordinary=set(range(2,7))-special
        for x in product(range(4),repeat=7):
            if sum(x)!=k or any(x[i] for i in set(range(7))-ends-ordinary):continue
            et=[x[i] for i in sorted(ends)]; ot=[x[i] for i in sorted(ordinary)]
            if et!=sorted(et,reverse=True) or ot!=sorted(ot,reverse=True):continue
            if e+sum(a>0 for a in ot)>5-k:continue
            forms[k,e,x]=special
    pure={p:literal_packs(T,ow,p) for p in range(7)}
    domains={}
    for k,e,x in forms:
     for p in pure:
        domains[p,k,e,x]={P for P in pure[p] if all(sum(T[j]>>v&1 for j in bits(P))>=a-1 for v,a in enumerate(x) if a>=2)}
    stat=Counter(); omitted=defaultdict(list); good=defaultdict(set)
    for row in (dir/'marked-a.tsv').read_text().splitlines():
        p,k,e,x,P,code=row.split();p,k,e,P=map(int,(p,k,e,P));x=tuple(map(int,x));key=p,k,e,x
        need(key in domains and P in domains[key],'A representative missing, duplicate, or out of scope')
        domains[key].remove(P); stat[k]+=1
        if code=='-':omitted[key].append(P);continue
        L,_=lines(P,1,E,T,ow); c,use=proper(L,code,7);special=forms[k,e,x]
        need(c[0]==7,'wrong AAW colour'); i=0
        for v in range(7):
            if v in special:
                need(not use[v]>>7&1,'lost A colour-7 reserve');continue
            if v<2-e:continue
            for _ in range(1+x[v]):
                need(not use[v]>>i&1,'lost ordinary A row slot');i+=1
        need(i==min(7,5+k+e),'wrong A ordinary slot count');good[key].add(P)
    need(not any(domains.values()),'A coverage incomplete')
    repaired=0
    for key,ps in sorted(omitted.items()):
        p,k,e,x=key
        need((k,e,x)==(3,1,(0,0,0,0,3,0,0)),'unexpected A fixed-choice placeholder')
        # Permute only truly empty candidate rows; endpoints and the filled row stay fixed.
        # This transports the solved packing back with a potentially different special-row set.
        var=tuple(v for v in range(2,7) if x[v]==0);g=[]
        for seq in permutations(var):
            act=dict(zip(var,seq,strict=True));g.append(tuple(I[sum(1<<act.get(i,i) for i in bits(t))] for t in T))
        for P in ps:
            need(any(transport(P,img) in good[key] for img in g),'A special-reserve choice not repaired');repaired+=1
    print('A templates over',len(forms),'forms by k:', sorted(stat.items()),'; total',sum(stat.values()))
    print('A alternate special-row choices:',repaired)

def transport(P,images):
    return sum(1<<images[i] for i in bits(P))

def w_condition(L,h,code,root):
    c,use=proper(L,code,8); mc=set(c[:h]);
    need(len(mc)==h,'W marks not separated')
    misses={i:{w for w,v in enumerate(use) if not v>>i&1} for i in range(8) if i not in mc}
    return all(misses.values()) and any(root in ws and len(ws)>=max(2,h-1) for ws in misses.values())

def right(dir):
    E,T,ow=line_data(8,True); U={t:i for i,t in enumerate(T)}; V={e:i for i,e in enumerate(E)}
    pms=list(permutations(range(8)))
    def image(b,p):return sum(1<<p[i] for i in bits(b))
    t_act=[tuple(U[image(t,p)] for t in T) for p in pms]
    repairs={}
    for row in (dir/'root-w-repairs.tsv').read_text().splitlines():
        q,h,P,M,w,C=row.split();key=tuple(map(int,(q,h,P,M,w)))
        need(key not in repairs,'duplicate W repair'); repairs[key]=C
    W=defaultdict(lambda:defaultdict(dict)); stat=Counter(); roots=Counter(); fixed=Counter()
    for row in (dir/'base-w.tsv').read_text().splitlines():
        q,h,P,M,n,C=row.split();q,h,P,M,n=map(int,(q,h,P,M,n))
        need(1<=q<=8 and 0<=h<=5 and 6<=q+h<=12 and P.bit_count()==q and h==M.bit_count(),'out-of-band W input')
        need(M not in W[q,P][h],'duplicate W orbit witness'); W[q,P][h][M]=n
        L,_=lines(P,M,E,T,ow)
        for w in range(8):
            roots[q]+=1; key=(q,h,P,M,w)
            if w_condition(L,h,C,w):
                need(key not in repairs,'unneeded repair supplied')
            else:
                need(key in repairs,'missing rooted W repair'); c=repairs.pop(key)
                need(w_condition(L,h,c,w),'invalid rooted W repair'); fixed[q]+=1
    need(not repairs,'unused W repair')
    for q in range(1,9):
        full=literal_packs(T,ow,q)
        for qq,P in sorted(W):
            if qq!=q:continue
            orbit=set(); pa=[]
            for j,g in enumerate(t_act):
                Q=transport(P,g); orbit.add(Q)
                if P==Q:pa.append(j)
            need(orbit<=full and len(orbit)*len(pa)==len(t_act),'pure W coverage collision or bad stabilizer');full-=orbit
            e_act=[tuple(V[image(e,pms[j])] for e in E) for j in pa]
            Ppairs=0
            for j in bits(P):Ppairs|=ow[T[j]]
            for h in range(max(0,6-q),min(5,12-q)+1):
                seen=set()
                for M,n in W[q,P][h].items():
                    orb={transport(M,g) for g in e_act}
                    need(len(orb)==n and not orb&seen and all(not Ppairs&m for m in orb),'W mark orbit wrong')
                    seen|=orb; stat[q]+=1
                need(len(seen)==comb(28-3*q,h),'W mark coverage incomplete')
        need(not full,'pure W coverage incomplete')
    print('W marked orbits by q:',dict(sorted(stat.items())),'; total',sum(stat.values()))
    print('W labelled roots checked on marked representatives:',sum(roots.values()))
    print('W supplementary rooted witnesses:',sum(fixed.values()))

def literal(dir):
    rows=list(csv.DictReader((dir/'literal-input.tsv').open(),delimiter='\t'))
    rec=[r for r in rows if r['id']=='z0-no-cut']; need(len(rec)==1,'expected literal z0 input'); rec=rec[0]
    triples={tuple(sorted(t)) for t in json.loads(rec['13_literal_triples'])}
    need(len(triples)==13 and all(len(set(t))==3 and 0<=t[0]<t[-1]<15 for t in triples),'bad triple list')
    P=set()
    for t in triples:
        p=set(combinations(t,2)); need(not p&P,'input is not linear'); P|=p
    genuine=set(combinations(range(15),2))-P
    d=[sum(v in t for t in triples) for v in range(15)]
    need(min(d)>=1 and max(d)<=5 and d==json.loads(rec['triple_degrees_v0_to_v14']),'wrong degree band')
    cuts={}; cnt=Counter(); unilateral=0
    for A in combinations(range(15),7):
        X=set(A); counts=defaultdict(list)
        for t in triples:counts[len(set(t)&X)].append(t)
        if not counts[2]:unilateral+=1
        if len(counts[2])!=1:continue
        h=len(counts[1]);cnt[h]+=1
        rows=[next(iter(set(t)&X)) for t in counts[1]]; ends=set(counts[2][0])&X
        R=7-len(set(rows)|ends); k=h-len(set(rows)); p=len(counts[3]);q=len(counts[0]);
        if h==5 and (p,q,k,R) in ((3,4,0,1),(4,3,1,2)):cuts[A]=p,q,k,R
    need(unilateral==0 and dict(cnt)=={5:2,6:6,7:10,8:28,9:22,10:13},'literal cut denominator drift')
    for witness in json.loads((dir/'literal-h5-witnesses.json').read_text()):
        A=tuple(witness['A']);need(A in cuts,'invalid or duplicate h5 cut');cuts.pop(A)
        X=set(A); seen=set(); active=[0]*15
        for L,c in witness['small_palette']:
            L=tuple(L);need(L not in seen and L in triples|genuine and 0<=c<8,'invalid literal witness line')
            for v in L:need(not active[v]>>c&1,'improper witness');active[v]|=1<<c
            seen.add(L)
        need(triples<=seen,'uncoloured triple')
        un=genuine-seen
        need(all(len(set(p)&X)==1 for p in un),'uncoloured internal pair')
        need(all(sum(v in p for p in un)<=7 for v in range(15)),'remaining bipartite degree >7')
    need(not cuts,'literal h5 witness omitted')
    print('Literal z=0: 6435 cuts, none unilateral, 81 exactly one AAW. Both h=5 witnesses pass.')

if __name__=='__main__':
    d=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
    left(d); right(d); literal(d);print('PASS: 0<=h<=5 with local A load cap; no census of order 15.')
