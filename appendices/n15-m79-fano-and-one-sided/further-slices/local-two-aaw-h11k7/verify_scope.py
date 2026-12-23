from itertools import combinations_with_replacement
profiles={''.join(map(str,reversed(r))) for r in combinations_with_replacement(range(5),7) if sum(r)==11 and sum(x>0 for x in r)==4}
assert profiles=={'4421000','4331000','4322000','3332000'}
print('PASS h11/k7 profile domain:',*sorted(profiles,reverse=True))
