from collections import Counter
from fractions import Fraction

checked = Counter()
for t in range(13):
    for q in range(7):
        p = 36 - 3*t - 6*q
        if p < 0:
            continue
        m = t + q + p
        U = 3*t + 8*q
        if m < 15:
            assert t + q >= 1
            assert p + 2*t + 3*q + 5 <= 40
            assert t + 2*q + 5 <= 35
            assert q + 5 <= 30
            assert 5 <= 25
            checked['m<15'] += 1
        elif U >= 14:
            assert t+q >= 2
            assert t+q > 2 or q == 2
            assert U + 2 >= 16
            assert 49-U <= 35
            for n in (8,9):
                assert Fraction(5, n-2)*(49-U) <= 5*(14-n)
                for M in range(n+1):
                    assert max(0,M-n+5) <= Fraction(5,n-2)*max(0,M-2)
            checked['m>=15,U>=14'] += 1
        else:
            k = 15-t-q
            assert k >= 11 and p > 2*k
            assert t <= 4 and (q == 0 or (q == 1 and t <= 1))
            assert p - 2*k == 6-t-4*q >= 1
            assert p - 1 - 2*(k-2) >= 4
            checked['m>=15,U<=13'] += 1
for band in sorted(checked):
    print(band, checked[band])
print('Arithmetic profiles checked:', sum(checked.values()))
print('No realizability, coloring, or census claim is made by this checker.')
