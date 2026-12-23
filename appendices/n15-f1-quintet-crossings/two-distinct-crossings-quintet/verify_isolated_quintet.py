#!/usr/bin/env python3
"""Finite arithmetic in the isolated quintet proof; no solver or census."""
from math import comb


def main():
    if not __debug__: raise SystemExit('do not run with -O')
    cases=tight=0
    for k in range(11):
        for a in range(k+1):
            for b in range(min(k-a,7)+1):
                if k+3*a+4*b>43: continue
                extra=min(x+(a-x+1)//2+(2*(b-x)+2)//3 for x in range(min(a,b)+1))
                assert k+extra<=15,(k,a,b,extra)
                tight+=k+extra==15; cases+=1
    print(f'PASS balancing groups: cases={cases} tight={tight}')
    def cost(h):
        return min(comb(a,2)+comb(b,2)+comb(h-a-b,2)
                   for a in range(h+1) for b in range(h-a+1))
    for h in range(1,7): assert h-1<=cost(h)+2
    for s,num,den,add in [(7,1,1,1),(8,1,1,0),(9,2,3,0),(10,4,9,0)]:
        for h in range(s+1): assert den*max(0,h-s+5)<=num*cost(h)+den*add,(s,h)
        assert num*comb(s,2)+den*14*add <= den*(70-5*s),s
    assert comb(6,2)+2*12 <= 70-5*6
    assert 54-14 == 53-13 == 70-5*6
    print('PASS all finite cut inequalities')

if __name__=='__main__': main()
