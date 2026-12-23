#!/usr/bin/env python3
"""Swap the two 13-vertex incidence parts in undirected graph6 records."""
import sys

pairs = [(u, v) for v in range(1, 26) for u in range(v)]
index = {p: i for i, p in enumerate(pairs)}
permutation = [index[tuple(sorted(((u + 13) % 26, (v + 13) % 26)))] for u, v in pairs]
for record in sys.stdin.buffer:
    record = record.rstrip(b'\n')
    assert len(record) == 56 and record[0] == 63 + 26
    assert all(63 <= code <= 126 for code in record[1:])
    bits = [((record[1 + i // 6] - 63) >> (5 - i % 6)) & 1 for i in permutation]
    bits.extend([0] * ((-len(bits)) % 6))
    payload = bytes(63 + sum(bits[i + j] << (5 - j) for j in range(6))
                    for i in range(0, len(bits), 6))
    sys.stdout.buffer.write(record[:1] + payload + b'\n')
