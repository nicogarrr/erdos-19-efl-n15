from itertools import combinations_with_replacement
expected = {
    4: '4211111 3311111 3221111 2222111',
    5: '4311110 4221110 3321110 3222110 2222210',
    6: '4411100 4321100 4222100 3331100 3322100 3222200',
    7: '4421000 4331000 4322000 3332000',
    8: '4430000',
}
actual = {}
for p in combinations_with_replacement(range(5), 7):
    if sum(p) == 11:
        actual.setdefault(11 - 7 + p.count(0), []).append(''.join(map(str, p[::-1])))
assert {k: ' '.join(sorted(v, reverse=True)) for k, v in actual.items()} == expected
assert sum(map(len, actual.values())) == 20
for k, slots in sorted(actual.items()):
    print(11, k, ' '.join(sorted(slots, reverse=True)))
