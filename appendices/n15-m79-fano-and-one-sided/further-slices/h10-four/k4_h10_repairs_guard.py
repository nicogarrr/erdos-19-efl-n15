from itertools import combinations
from k3_h10_repair import E,T,OWN,eq_parts,search,bits,lines
from collections import defaultdict

def groups4(D,types=15):
    result={}
    for shape,flag in [((2,2,2,2),1),((3,2,2),2),((3,3),4),((4,2),8)]:
        if not types&flag:continue
        def rec(shape,avail,g0,F):
            if not shape:
                result[F]=g0;return
            for g in combinations(avail,shape[0]):
                if g0 and len(g)==len(g0[-1]) and g<=g0[-1]:continue
                eq=tuple(combinations(g,2))
                if all(a in D for a in eq):rec(shape[1:],tuple(j for j in avail if j not in g),g0+(g,),F|sum(D[a] for a in eq))
        rec(shape,tuple(range(10)),(),0)
    return result

def main():
    todo={(int(q),int(p),int(m)) for q in range(4) for l in open(f'k4_W{q}_producer.log') if l.startswith('UNRESOLVED') for _,q,h,p,m,n in [l.split()]}
    good=defaultdict(set)
    for q in range(4):
     for l in open(f'k4_W{q}.tsv'):
        q,h,p,m,n,C=l.split();k=tuple(map(int,(q,p,m)))
        if k not in todo or C=='-':continue
        M=[E[i] for i in bits(k[2])];D,_=eq_parts(M);good[k].add(sum(b for (i,j),b in D.items() if C[i]==C[j]))
    N=0
    for q,p,m in sorted(todo):
        L=lines(p,m,T,E,OWN);M=L[:10];D,gg=eq_parts(M);patterns=groups4(D);cov=0
        for e in M:cov|=e
        assert cov!=255
        def ok(F,S):
            if F&S:return False
            if q!=2 or F.bit_count()!=4:return True
            repeated={j for g in patterns[F] for j in g}
            fused={j for a,b in D.items() if S&b for j in a}
            return len(fused-repeated)<=1
        missing=[F for F in patterns if not any(ok(F,S) for S in good[q,p,m])]
        assert missing
        for F in sorted(missing):
            C=None
            for S,G in gg:
                if len(G)!=2 or not ok(F,S):continue
                merged={j for g in G for j in g}
                for k in range(10):
                    if k in merged:continue
                    C=search(L,G,k,cov^255)
                    if C:break
                if C:break
            if not C: print('FAIL',q,p,m,F,file=__import__('sys').stderr)
            else:print(q,p,m,F,k,C);N+=1
    print('REPAIRED',N,file=__import__('sys').stderr)
if __name__=='__main__':main()
