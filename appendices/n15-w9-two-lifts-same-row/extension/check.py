from fractions import Fraction
from collections import Counter
seen=Counter()
for t in range(13):
 for q in range(7):
  p=36-3*t-6*q
  if p<0:continue
  m=t+q+p
  U=3*t+8*q
  F=t+2*q
  for r in range(6):
   if r>2 and F<7:continue
   if U<=15 and r<=2:
    k=15-t-q
    assert p>=2*k and k>=10 and t<=5
    assert 2*(k-2)>14
    assert k-4>5
    seen['dispersa']+=1
    continue
   assert F-2>=r and F+1>=3+r and F>=1+r
   if m<15:
    assert p+2*t+3*q+5+r<=40
    assert t+2*q+5+r<=35
    assert q+5+r<=30 and 5+r<=25
    seen['individual']+=1
   else:
    assert U+2>=16+r
    for n in (8,9):
     assert (Fraction(5*(49-U),n-2).__floor__())+r<=5*(14-n)
    seen['densa']+=1
print(dict(seen))
print('Sólo cotas aritméticas; T/Q/r no identifica realizaciones.')
