from itertools import permutations
from w_palette import rr
n=sum(rr(a,b)==rr(c,d) for a,b,c,d in permutations(range(8),4));assert n==336
print('W guard PASS: 336/1680 cyclic coincidences for a disjoint pair comparison, four-comparison bound 4/5')
