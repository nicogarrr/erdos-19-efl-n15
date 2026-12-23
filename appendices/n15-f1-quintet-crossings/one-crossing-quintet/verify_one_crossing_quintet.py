#!/usr/bin/env python3
from math import comb

def main():
    if not __debug__: raise SystemExit('do not run with -O')
    def f(h):
        return min(comb(a,2)+comb(b,2)+comb(h-a-b,2)
                   for a in range(h+1) for b in range(h-a+1))
    assert 96-5*2==86 and 86>=84
    assert 4*5+6==26 and 6*5+1==31
    assert comb(6,2)+2*12==52-13==39
    for h in range(8): assert max(0,h-2)<=f(h)+1
    for h in range(3): assert max(0,h-2)<=f(h)
    assert comb(7,2)+13==34
    assert comb(8,2)==28 and 2*comb(9,2)==72
    eq=[]
    for h in range(11):
        d=max(0,h-5)
        assert 9*d<=4*f(h)
        if f(h)>0 and 9*d==4*f(h): eq.append(h)
    assert eq==[9] and (f(9),9-5)==(9,4)
    assert [(a,b,9-a-b) for a in range(10) for b in range(10-a)
            if comb(a,2)+comb(b,2)+comb(9-a-b,2)==9]==[(3,3,3)]
    assert comb(10,2)==5*f(9) and 9%2==1
    print('PASS unit slack for beta at every cut; only positive equality h=9, cost=9')

if __name__=='__main__': main()
