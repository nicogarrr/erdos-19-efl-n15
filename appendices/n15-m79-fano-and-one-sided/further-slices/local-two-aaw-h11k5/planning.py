from itertools import combinations,product
import json
A=range(7)
PROFILES=((2,2,2,2,2,1,0),(3,2,2,2,1,1,0),(3,3,2,1,1,1,0),(4,2,2,1,1,1,0),(4,3,1,1,1,1,0))

def plan(counts,ex):
    empty=counts.index(0);heavy=next((a for a in A if counts[a]==4),None);tri=next((a for a in A if counts[a]==3),None)
    base=list(counts);base[empty]=1;es=[sum(a in E for E in ex) for a in A]
    if heavy is not None:assert not es[heavy]
    hard=heavy is not None and tri is not None and not es[tri]
    if hard:
        order=(1,0) if es[empty]==1 and empty in ex[0] else (0,1);base[heavy]-=2;base[tri]-=1
        assert sorted(base,reverse=True)==[2,2,1,1,1,1,1]
        return order,([heavy],[tri,heavy]),base
    for a,b in product(A,repeat=2):
        if min(counts[a],counts[b])<2 or a in ex[0] or b in ex[1] or (a==b and counts[a]!=4):continue
        y=base.copy();y[a]-=1;y[b]-=1
        if tuple(sorted(y,reverse=True)) not in ((2,2,2,1,1,1,1),(3,2,1,1,1,1,1)):continue
        if all(y[v]<=2+es[v] for v in A):return (0,1),([a],[b]),y
    raise AssertionError((counts,ex))

if __name__=='__main__':
    i=0
    for h in PROFILES:
        for E in combinations(combinations(A,2),2):
            if h[0]==4 and 0 in (*E[0],*E[1]):continue
            o,s,r=plan(list(h),E);print(json.dumps(dict(id=i,profile=h,excluded=E,hue_order=o,special_rows=s,ordinary_rows=r)));i+=1
    assert i==840
