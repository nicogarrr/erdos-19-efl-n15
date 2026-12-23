from itertools import combinations
from collections import defaultdict
from verify_one_sided import literal_domain,lines,bits
E,T,OWN,_=literal_domain(8,sorted,3)

def eq_parts(M):
    h=len(M); dd={a:1<<i for i,a in enumerate((i,j) for i,j in combinations(range(h),2) if not M[i]&M[j])}; e=list(dd); g=[]
    for a,b in combinations(e,2):
        if not set(a)&set(b):g.append((dd[a]|dd[b],(a,b)))
    for t in combinations(range(h),3):
        p=list(combinations(t,2))
        if all(x in dd for x in p):g.append((sum(dd[x] for x in p),(t,)))
    return dd,g

def row_patterns(M,dd):
    h=len(M);p={}; e=list(dd)
    for t in combinations(range(h),4):
        t2=list(combinations(t,2))
        if all(x in dd for x in t2):p[sum(dd[x] for x in t2)]=(t,)
    for t in combinations(range(h),3):
        t2=list(combinations(t,2))
        if all(x in dd for x in t2):
            for a in e:
                if not set(a)&set(t):p[sum(dd[x] for x in t2)+dd[a]]=(t,a)
    for a,b,c in combinations(e,3):
        if len(set(a+b+c))==6:p[dd[a]+dd[b]+dd[c]]=(a,b,c)
    return p

def search(L,G,special,iso):
    h=10; a=[0]*8; out=[-1]*len(L); C=0; partner={i:g[0] for g in G for i in g[1:]}
    for k in range(h):
        if k in partner:out[k]=out[partner[k]]
        else:out[k]=C;C+=1
        for v in bits(L[k]):a[v]|=1<<out[k]
    assert C==8
    for v in bits(iso):a[v]|=1<<out[special]
    vert=list(map(bits,L));deg=[sum(bool(x&y) for y in L) for x in L]
    def rec(todo):
        if not todo:return True
        k0=-1;sc=1000;allowed=0
        for k in todo:
            used=0
            for v in vert[k]:used|=a[v]
            r=(9-used.bit_count())*32-deg[k]
            if r<sc:sc=r;k0=k;allowed=511^used
        rest=todo-{k0}
        while allowed:
            b=allowed&-allowed;allowed^=b;out[k0]=b.bit_length()-1
            for v in vert[k0]:a[v]^=b
            if rec(rest):return True
            for v in vert[k0]:a[v]^=b
        out[k0]=-1;return False
    return ''.join(map(str,out)) if rec(set(range(h,len(L)))) else None

def main():
    todo={(int(q),int(p),int(m)) for l in open('k3_h10_nine_receipt.txt') if l.startswith('UNRESOLVED') for _,q,h,p,m,n in [l.split()]}
    good=defaultdict(set)
    for l in open('k3_h10_nine_cert.tsv'):
        q,h,p,m,n,C=l.split();k=tuple(map(int,(q,p,m)))
        if k not in todo or C=='-':continue
        M=[E[i] for i in bits(k[2])];dd,_=eq_parts(M);good[k].add(sum(b for (i,j),b in dd.items() if C[i]==C[j]))
    N=0
    for q,p,m in sorted(todo):
        L=lines(p,m,T,E,OWN);M=L[:10];dd,g=eq_parts(M);forbidden=row_patterns(M,dd);cov=0
        for e in M:cov|=e
        missing=[F for F in forbidden if not any(not F&S for S in good[q,p,m])]
        for F in sorted(missing):
            C=None
            for S,G in g:
                if F&S:continue
                merged={j for gg in G for j in gg}
                for k in range(10):
                    if k in merged:continue
                    C=search(L,G,k,cov^255)
                    if C:break
                if C:break
            if not C: print('FAIL',q,p,m,F,file=__import__('sys').stderr)
            else:print(q,p,m,F,k,C);N+=1
    print('REPAIRED',N,file=__import__('sys').stderr)
if __name__=='__main__':main()
