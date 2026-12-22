from itertools import product, permutations, combinations
from collections import Counter
P=list(permutations(range(3)))
S=set()
for grid in product(range(-1,3), repeat=9):
    if all(len([x for x in a if x>=0])==len({x for x in a if x>=0}) for a in (*[grid[i:i+3] for i in range(0,9,3)],*[grid[i::3] for i in range(3)])):
        S.add(frozenset((i//3,i%3,x) for i,x in enumerate(grid) if x>=0))
assert len(S)==11776
R=[]
while S:
    t=next(iter(S)); R.append(t)
    images={frozenset((a[x[i]],b[x[j]],c[x[k]]) for x in t) for (i,j,k) in P for a,b,c in product(P,repeat=3)}
    assert images <= S
    S.difference_update(images)
assert Counter(map(len,R))==dict(enumerate((1,1,2,5,8,9,7,4,1,1)))

def orbit(s):
    return {frozenset((a[x[i]],b[x[j]],c[x[k]]) for x in s) for (i,j,k) in P for a,b,c in product(P,repeat=3)}

def code(s):return sum(1<<(9*a+3*b+c) for a,b,c in s)
def egraph(s):return {(u,v) for u,v in combinations(range(len(s)),2) if set(enumerate(s[u])) & set(enumerate(s[v]))}
def allowed_poly(s,k):
    C=Counter()
    ed=sorted(egraph(s))
    rem=[2+(i==k) for i in range(len(s))]
    def walk(j,sign):
        if j==len(ed):C[tuple(rem)]+=sign;return
        u,v=ed[j]
        for i,r in ((u,-1),(v,1)):
            if rem[i]:
                rem[i]-=1;walk(j+1,sign*r);rem[i]+=1
    walk(0,1)
    return any(C.values())

full=frozenset((a,b,(a+b)%3) for a,b in product(range(3),repeat=2))
latins=orbit(full); assert len(latins)==12
H={min(map(code,orbit(t))):t for t in R if len(t)>=7}
assert set(H)=={305418,2656417,2656529,2664705,2664609,22102794}
assert {m for m,s in H.items() if any(s<=f for f in latins)}=={305418,2656417,2664609,22102794}
T=[s for s in orbit(H[2664705]) if code(s)==2664705][0]
assert allowed_poly(sorted(T),0)
D=[s for s in orbit(H[2656529]) if code(s)==2656529][0]
row=sorted(D); assert row[0]==(0,0,0)
assert [sum(x[i]==0 for x in D) for i in range(3)]==[3]*3
E=egraph(row); assert {(0,j) for j in range(1,7)}<=E
# Discover a decomposition of the prism into its two triangular faces.
partitions=[]
for a in combinations(range(1,7),3):
    b=tuple(set(range(1,7))-set(a))
    if all(tuple(sorted(p)) in E for group in (a,b) for p in combinations(group,2)):
        if all(sum(tuple(sorted((i,j))) in E for j in (b if i in a else a))==1 for i in range(1,7)):
            partitions.append((a,b))
assert len(partitions)==2

def on_line(t,p):return len(set(enumerate(t))&set(enumerate(p)))>=2
assert all(any(on_line(t,p) for t in D) for p in product(range(3),repeat=3))
fake=[(0,0,1),(1,1,0),(2,2,2)]
assert all({u[i] for u in fake}=={0,1,2} for i in range(3))
assert sum(on_line(t,p) for t in full for p in fake)==9
assert all(sum(on_line(t,p) for p in fake)==1 for t in full)

cell=[[None],[0,None],[1,None],[2,None],[0,1,2,None]]
patterns=[]
for opts in product(cell,repeat=3):
    fixed=[choice[0] for choice in opts if len(choice)==2]
    if len(set(fixed))!=len(fixed):continue
    variants=[(p,{(i,x) for i,x in enumerate(p) if x is not None}) for p in product(*opts)]
    variants=[(p,S) for p,S in variants if len({x for _,x in S})==len(S)]
    degree=sum({1:1,2:2,4:3}[len(c)] for c in opts)
    assert any(not S & U and max(0,len(S)-1)+max(0,len(U)-1)>=degree-5 for _,S in variants for _,U in variants)
    patterns.append(opts)
assert len(patterns)==86
# The T8 exception is two restricted private points whose suitable-row sets
# share no SDR. It cannot occur in any assignment of the three free pairs.
high=0
for ab,ac,bc in product((None,0,1,2),repeat=3):
    if any((ab,ac,bc).count(i)==2 for i in range(3)):continue
    high+=1
    allowed=[set(range(3))-{p,q} for p,q in [(ab,ac),(ab,bc),(ac,bc)]]
    assert all(any(u!=v for u in a for v in b) for a,b in combinations(allowed,2))
assert high==37
print('PASS independently: six high orbits, 12 Latin completions, T7 AT, prism, nine modular pairs, 86+37 allocation patterns')
