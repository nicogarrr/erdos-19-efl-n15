#!/usr/bin/env python3
from collections import Counter
from csv import DictReader
from pathlib import Path
from math import comb
D = Path(__file__).resolve().parent

def rows(filename):
    with (D / filename).open(newline="", encoding="utf-8") as stream:
        data = list(DictReader(stream, delimiter="\t"))
    by_key = {row["key"]: row for row in data}
    if len(by_key) != len(data):
        raise ValueError(f"Duplicate key in {filename}")
    return by_key

base, overlay = rows("base-2167.tsv"), rows("overlay-76-F3-W9.tsv")
assert len(base) == 2167 and overlay.keys() <= base.keys()
assert Counter(item["evidence_predicate"].split()[0] for item in overlay.values()) == {"F3": 30, "W9": 46}
union, parity = set(), set()
for key in base:
    ms, zs, counts = key.split("/")
    m, z = int(ms), int(zs)
    a = dict(enumerate(map(int, counts.split(".")), 3))
    assert len(a) == 13 and 0 <= z <= 15 and min(a.values()) >= 0
    h = 15 - z
    leave = comb(h, 2) - sum(comb(k, 2) * n for k, n in a.items())
    assert leave >= 0 and leave == m - sum(a.values()) - z*h - comb(z, 2)
    if a[6] >= 1 and a[5] >= 4:
        union.add(key)
    even_incidence = sum(k*n for k, n in a.items() if k % 2 == 0)
    if h % 2 == 0 and 2*leave < h - even_incidence:
        parity.add(key)
assert not (union & parity) and not ((union | parity) & overlay.keys())
assert (len(union), len(parity)) == (51, 25)
assert len(base.keys() - overlay.keys() - union - parity) == 2015
print("2167 base - 76 promotions = 2091; - 51 union - 25 parity = 2015 residual arithmetic keys")
