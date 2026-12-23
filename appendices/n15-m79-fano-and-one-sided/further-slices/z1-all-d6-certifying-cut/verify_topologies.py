from pathlib import Path

# An alternating component with b blue edges uses r=b red edges in a cycle,
# or r=b+1 in a path. The minimum cycle is an alternating quadrilateral.
# Trivial red edges fill out the six red edges and need no label.
kinds=sorted([(f'C{b}',b,b) for b in range(2,7)]+[(f'P{b}',b,b+1) for b in range(1,6)])

def lists(j,u,r,s):
    if u:
        yield (u,s)
    for i in range(j,len(kinds)):
        label,b,red=kinds[i]
        if r+red<=6:
            yield from lists(i,u+b,r+red,s+label)

expected=list(lists(0,0,0,''))
assert len(expected)==len(set(expected))==28
raw=[row.split() for row in Path('counts.tsv').read_text().splitlines()]
assert all(int(n)>0 for _,_,n in raw)
assert len(raw)==28 and sum(int(n) for _,_,n in raw)==6077829
want={(int(u),t) for u,t,_ in raw}
assert set(expected)==want
shape_file={(int(u),t) for u,t in (row.split() for row in Path('shapes.txt').read_text().splitlines())}
assert shape_file==want
print('verified all 28 alternating-component multisets')
