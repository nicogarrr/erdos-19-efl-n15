#!/usr/bin/env python3
from pathlib import Path
from itertools import product
import sys

assert not sys.flags.optimize
want = {(a,b,c,e) for a,b,c,e in product(range(10),repeat=4)
        if a+b+c+e == 9 and c+3*e <= 10 and 5 <= b+2*c+3*e <= 20
        and 3*a+b <= 24 and 2*b+2*c <= 40}
got = [tuple(map(int, row.split())) for row in Path(sys.argv[1]).read_text().splitlines()]
assert len(got) == len(want) == 131 and set(got) == want
print('OK all 131 residual-type tuples')
