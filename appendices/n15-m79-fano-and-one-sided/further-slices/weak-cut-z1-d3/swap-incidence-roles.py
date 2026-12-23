#!/usr/bin/env python3
"""Put the fourteen points before the thirteen triple vertices in graph6."""
import sys

pairs = [(u, v) for v in range(1, 27) for u in range(v)]
index = {p: i for i, p in enumerate(pairs)}
old = [*range(13, 27), *range(13)]
permutation = [index[tuple(sorted((old[u], old[v])))] for u, v in pairs]
for row in sys.stdin.buffer:
    record = row.rstrip(b'\n')
    assert len(record) == 60 and record[0] == 63 + 27
    assert all(63 <= code <= 126 for code in record[1:])
    bits = [((record[1 + i // 6] - 63) >> (5 - i % 6)) & 1 for i in permutation]
    bits.extend([0] * ((-len(bits)) % 6))
    payload = bytes(63 + sum(bits[i + j] << (5 - j) for j in range(6))
                    for i in range(0, len(bits), 6))
    sys.stdout.buffer.write(record[:1] + payload + b'\n')
