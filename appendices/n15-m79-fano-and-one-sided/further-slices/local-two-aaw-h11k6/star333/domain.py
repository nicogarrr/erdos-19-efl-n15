from itertools import combinations,product
import json

V=range(15)

def records():
    inner=((7,8,9,10),(7,9,8,10),(7,10,8,9))
    core=[(a,x,y) for a,(i,j,k,l) in enumerate(inner) for x,y in ((i,j),(k,l),(11,12+a))]
    leaves=range(12,15)
    available=list(product(range(7,11),leaves))+list(combinations(leaves,2))
    assert len(available)==15
    for m in range(4,7):
        n,o=[j for j in (4,5,6) if j!=m]
        for i,x in enumerate(available):
            for j,y in enumerate(available):
                if i==j:continue
                yield {'id':f'star333-{m}-{i:02d}-{j:02d}','triples':sorted(core+[(3,m,11),(n,o,11),(3,*x),(4,*y)])}

if __name__=='__main__':
    for r in records():print(json.dumps(r,separators=(',',':')))
