import sys
from collections import Counter,defaultdict
from itertools import combinations,product

N=15; pairs=list(combinations(range(N),2)); ix={p:i for i,p in enumerate(pairs)}
owned={sum(1<<p for p in t):sum(1<<ix[e] for e in combinations(t,2)) for t in combinations(range(N),3)}
ends=[(1<<a)|(1<<b) for a,b in pairs];incident=[sum(1<<i for i,(a,b) in enumerate(pairs) if v in (a,b)) for v in range(N)]
allpairs=(1<<105)-1

def need(c,m='verification failed'):
    if not c:raise ValueError(m)

def partitions(n):
    for k in range(4):
        for a in combinations(range(4,4+14+k),k):
            c=tuple(x-i for i,x in enumerate(a))
            if sum(c)==n and not any(x%2 for x in c):yield c

def shapes(f):
    n=13-f
    # Enumerate all path component descriptors and retain exact vertex/edge colour counts.
    paths=[(v,c) for v in range(1,n+1) for c in range(2) if v%2==0 or c==0]
    opts={}
    for P in product(paths,repeat=1+f):
        for C in partitions(n-sum(v for v,c in P)):
            red=sum((v-1+(c==0))//2 for v,c in P)+sum(C)//2
            blue=sum((v-1+(c==1))//2 for v,c in P)+sum(C)//2
            if red!=6-f or blue!=6-f:continue
            if f and P[0][1]>P[1][1]:continue
            if f and P[0][1]==P[1][1] and P[0][0]>P[1][0]:continue
            kind=0 if all(v%2 for v,c in P) else 1
            opts[kind,P,C]=None
    for k in sorted(opts):yield k[1:]

def layout(f,P,C):
    edges=[set(),set()]; off=2+f
    for v,c in P:
        for j in range(2):
            edges[j].update((a,a+1) for a in range(off+(c!=j),off+v-1,2))
        off+=v
    for v in C:
        edges[0].update((a,a+1) for a in range(off,off+v,2)); edges[1].add((off,off+v-1))
        edges[1].update((a,a+1) for a in range(off+1,off+v-1,2));off+=v
    need(off==15,'bad type')
    base={((1<<j)|(1<<a)|(1<<b)) for j in range(2) for a,b in edges[j]}
    if f:base.add(7)
    need(len(base)==12-f,'bad base size')
    return base

def target(f):
    for P,C in shapes(f):
        base=layout(f,P,C); used=sum(owned[t] for t in base); have=0
        for t in base:have|=t
        cand=[t for t in owned if not t&3 and not used&owned[t]]
        # Root caps are automatic: each other vertex has ≤2 base triples and ≤2 extras.
        if f: count=sum(1 for x,y in combinations(cand,2) if have|x|y==32767 and not owned[x]&owned[y])
        else:count=sum(1 for x in cand if have|x==32767)
        yield (base,count)

def verify(ts,data):
    blank=(1<<15)-1; cover=0; owned_sofar=0
    need(len(set(ts))==13 and len(ts)==13)
    for t in ts:
        bits=owned.get(t,0);need(bits and not owned_sofar&bits,'triple geometry');owned_sofar|=bits;cover|=t
    need(cover==blank and sum(bool(t&1) for t in ts)==6 and sum(bool(t&2) for t in ts)==6,'support and pencil degrees')
    need(all(sum(bool(t&(1<<i)) for t in ts)<=6 for i in range(2,15)),'max degree')
    palette=data[:13];need(len(palette)==13 and max(palette)<7 and sorted(Counter(palette).values())==[1]+[2]*6,'palette')
    cols=[0]*7
    for c,t in zip(palette,ts):
        need(not cols[c]&t,'intersecting triples');cols[c]|=t
    at=13
    for c in range(7):
        need(at<len(data),'truncated');n=data[at];at+=1;need(at+n<=len(data),'truncated')
        for e in data[at:at+n]:
            need(e<105 and not (owned_sofar>>e&1) and not cols[c]&ends[e],'pair colouring')
            owned_sofar|=1<<e;cols[c]|=ends[e]
        at+=n
    need(at==len(data),'trailing data')
    rem=allpairs^owned_sofar
    delta=max((rem&i).bit_count() for i in incident);need(delta<=7,'Vizing bound')
    return delta

if __name__=='__main__':
    D={};V=Counter()
    for f in (0,1):
        targets=list(target(f));need(len(targets)==(23 if f else 11),'topology count')
        for j,(b,n) in enumerate(targets):D[(f,j)]=(b,n)
    seen=defaultdict(set); corrupt=None
    with open(sys.argv[1]) as raw, open(sys.argv[2],'rb') as src:
        for i,line in enumerate(raw):
            f,j,*T=map(int,line.split()); b,n=D[f,j]
            nbase=12-f; extra=tuple(sorted(T[nbase:]));need(set(T[:nbase])==b and len(extra)==1+f and extra not in seen[f,j],'wrong template or duplicate')
            seen[f,j].add(extra); N=src.read(1);need(bool(N),'missing record');data=src.read(N[0]);need(len(data)==N[0],'short record')
            if corrupt is None:corrupt=(T,data)
            try:V[f,verify(T,data)]+=1
            except ValueError as e:raise ValueError(f'line {i+1}: {e}') from e
        need(not src.read(1),'extra records')
    need(all(len(seen[k])==n for k,(b,n) in D.items()),'omitted classes')
    need(sum(V.values())==285915,'unexpected total')
    for f in (0,1):print('PASS branch',f,{D:z for (a,D),z in sorted(V.items()) if a==f})
    for wrong in (corrupt[1][:-1],b'\x07'+corrupt[1][1:],corrupt[1]+b'\x00'):
        try:verify(corrupt[0],wrong)
        except ValueError as e: print('REJECT',e)
        else:raise ValueError('corruption accepted')
