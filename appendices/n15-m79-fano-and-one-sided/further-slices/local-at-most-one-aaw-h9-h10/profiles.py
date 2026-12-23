from itertools import combinations_with_replacement
expected={
9:{2:'3111111 2211111',3:'4111110 3211110 2221110',4:'4211100 3311100 3221100 2222100',5:'4311000 4221000 3321000 3222000',6:'4410000 4320000 3330000'},
10:{3:'4111111 3211111 2221111',4:'4211110 3311110 3221110 2222110',5:'4311100 4221100 3321100 3222100 2222200',6:'4411000 4321000 4222000 3331000 3322000',7:'4420000 4330000'}}
for h,K in expected.items():
 actual={}
 for p in combinations_with_replacement(range(5),7):
  if sum(p)==h:actual.setdefault(h-7+p.count(0),[]).append(''.join(map(str,p[::-1])))
 assert {k:' '.join(sorted(v,reverse=True)) for k,v in actual.items()}==K
 for k,slots in sorted(actual.items()):print(h,k,' '.join(sorted(slots,reverse=True)))
