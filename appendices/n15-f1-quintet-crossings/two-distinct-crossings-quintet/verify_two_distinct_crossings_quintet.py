#!/usr/bin/env python3
from itertools import combinations_with_replacement
from math import comb

def main():
    if not __debug__: raise SystemExit('do not run with -O')
    def f(h):
        return min(comb(a,2)+comb(b,2)+comb(h-a-b,2)
                   for a in range(h+1) for b in range(h-a+1))
    small=[]; maxcharge=0
    for length in range(4):
        for S in combinations_with_replacement((2,3,4),length):
            h=sum(S)
            if h>10: continue
            p=sum(comb(a,2) for a in S); d=max(0,h-5)
            maxcharge=max(maxcharge,p)
            assert 4*p>=9*d
            if d and 4*p-9*d<=1: small.append((S,p,d,4*p-9*d))
    assert maxcharge==13 and 2*maxcharge+13<45
    assert sorted(small)==[((2,3,3),7,3,1),((3,3,3),9,4,0)]
    assert 19*9<=4*43<20*9 and (4*43-9*19)==1
    assert 4*9+7==43 and 4*4+3==19 and 2+2*(45-43)<10
    assert 6*5//2==15 and 5%2==1
    assert 3*5+6==21 and 3*5+2*6==27
    assert comb(6,2)+2*11==37 and 50-12==38
    assert 7*8+3<34+2*13
    assert comb(8,2)<=30-2
    assert [h for h in range(10) if f(h)>0 and 3*max(0,h-4)==2*f(h)]==[6]
    assert [S for S in combinations_with_replacement(range(7),3)
            if sum(S)==6 and sum(comb(a,2) for a in S)==f(6)]==[(2,2,2)]
    assert 12*f(6)==comb(9,2) and 12*(6-4)==24 and 9//2==4
    print('PASS pair charges, equality types, and two-unit cut bounds')

if __name__=='__main__': main()
