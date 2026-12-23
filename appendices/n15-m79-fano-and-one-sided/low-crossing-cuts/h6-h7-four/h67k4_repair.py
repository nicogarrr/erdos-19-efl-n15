from collections import defaultdict
from itertools import combinations
from verify_one_sided import literal_domain,bits,lines
E,T,OWN,_=literal_domain(8,sorted,6)

def dd(M):return {a:1<<i for i,a in enumerate((i,j) for i,j in combinations(range(7),2) if not M[i]&M[j])}

def row_patterns(M,D):
    def go(pos,B,eq,last):
        if not pos:yield eq;return
        for g in combinations(B,pos[0]):
            if last is not None and len(last)==len(g) and last>=g:continue
            old=tuple(combinations(g,2))
            if all(a in D for a in old):
                yield from go(pos[1:],tuple(v for v in B if v not in g),eq|sum(D[a] for a in old),g)
    for shape in ((2,2,2),(3,2),(4,)):
        yield from go(shape,tuple(range(7)),0,None)

def search(L,group):
    h=7; a=[0]*8; out=[-1]*len(L); nc=0
    for k in range(h):
        if len(group)==2 and k==group[1]:out[k]=out[group[0]]
        else:out[k]=nc;nc+=1
        for v in bits(L[k]):a[v]|=1<<out[k]
    vert=list(map(bits,L));deg=[sum(bool(x&y) for y in L) for x in L]
    matching=None
    def star():
        nonlocal matching
        reserve=list(range(nc,8));match={}
        def aug(c,seen):
            for v,u in enumerate(a):
                if u>>c&1 or v in seen:continue
                seen.add(v)
                if v not in match or aug(match[v],seen):
                    match[v]=c;return True
            return False
        if not all(aug(c,set()) for c in reserve):return False
        for c in range(nc):
            if c!=out[group[0]] and aug(c,set()) and len(match)==4:
                matching=tuple(sorted((c,v) for v,c in match.items()));return True
        return False
    def rec(todo,visited):
        if not todo:return star()
        k0=-1; sc=1000; allowed=0
        for k in todo:
            used=0
            for v in vert[k]:used|=a[v]
            r=(8-used.bit_count())*32-deg[k]
            if r<sc:sc=r;k0=k;allowed=255^used
        rest=todo-{k0};allowed&=(1<<min(visited+1,8))-1
        while allowed:
            b=allowed&-allowed;allowed^=b;out[k0]=b.bit_length()-1
            for v in vert[k0]:a[v]^=b
            if rec(rest,max(visited,out[k0]+1)):return True
            for v in vert[k0]:a[v]^=b
        out[k0]=-1;return False
    return (''.join(map(str,out)),matching) if rec(set(range(h,len(L))),nc) else None

def main():
    gaps=[tuple(map(int,(q,s,m))) for l in open('h67k4_W0.log') if l.startswith('FAIL ') for _,q,s,m in [l.split()] if int(q)>0]
    N=0
    for q,p,m in sorted(gaps):
        L=lines(p,m,T,E,OWN);D=dd(L[:7]); todo=set()
        def go(sh,B,F,last):
            if not sh:todo.add(F);return
            for g in combinations(B,sh[0]):
                if last is not None and len(last)==len(g) and last>=g:continue
                a=list(combinations(g,2))
                if all(p in D for p in a):go(sh[1:],tuple(v for v in B if v not in g),F|sum(D[p] for p in a),g)
        for sh in ((3,2,2),(3,3),(4,2)):go(sh,tuple(range(7)),0,None)
        rest=todo.copy()
        for g,F in D.items():
            target={i for i in rest if not i&F}
            if not target:continue
            w=search(L,g)
            if w is None:continue
            C,match=w;print(q,p,m,C,''.join(str(c)+str(v) for c,v in match));N+=1;rest-=target
        if rest:print('FAIL',q,p,m,len(rest),file=__import__('sys').stderr)
        elif not todo:print('ORBIT NO_PATTERN',q,p,m,file=__import__('sys').stderr)
    print('REPAIRED',N,file=__import__('sys').stderr)
if __name__=='__main__':main()
