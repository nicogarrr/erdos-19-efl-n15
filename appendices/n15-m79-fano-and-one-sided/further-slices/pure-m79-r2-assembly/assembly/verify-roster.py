#!/usr/bin/env python3
from pathlib import Path
import sys
assert __debug__
F=Path(sys.argv[1])
registry=Path(sys.argv[2]).read_text()
fields={tuple(map(int,line.split('\t')[:2])):line.split('\t')[2]
        for line in F.read_text().splitlines() if line}
expected=set()
for z in range(6):
    n=15-z
    for d in range((39+n-1)//n,(n-1)//2+1):
        expected.add((z,d))
assert len(fields)==18 and set(fields)==expected
for line in Path('COVERAGE-SHA256SUMS').read_text().splitlines():
    hash_,_,file=line.partition('  ')
    assert len(hash_)==64 and file in fields.values()
import re
expected_bands=set(re.findall(r'\| \.h(8|9|10|11)k(\d+) =>',registry))
rows=[tuple(line.split('\t')[:2]) for line in Path('LOCAL-R2-ROSTER.tsv').read_text().splitlines() if line]
assert len(rows)==21 and set(rows)==expected_bands
print('OK 18 support/degree cases and 21 distinct high-r2 local bands')
