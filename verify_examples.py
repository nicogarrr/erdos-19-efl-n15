#!/usr/bin/env python3
"""Verify the bundled examples with Python 3; no dependencies."""
import itertools
import json
from pathlib import Path

POINTS = set(range(15))
PAIR_SET = set(itertools.combinations(range(15), 2))


def require(condition, explanation):
    if not condition:
        raise ValueError(explanation)


def verify(path):
    data = json.loads(path.read_text(encoding='utf-8'))
    palette = data['palette']
    case = data['case']
    require(case in {'isolated-seven', 'two-sixes', 'two-sixes-with-outside-line'}, 'unknown case')
    require(palette == (14 if case == 'two-sixes-with-outside-line' else 15), 'wrong palette')
    seen = set()
    at_point = [set() for _ in range(15)]
    lines = []
    for entry in data['lines']:
        raw, color = entry['points'], entry['color']
        require(len(raw) >= 2 and len(raw) == len(set(raw)), 'invalid line size or duplicate point')
        require(all(type(p) is int and p in POINTS for p in raw), 'invalid point')
        require(type(color) is int and 0 <= color < palette, 'invalid colour')
        for pair in itertools.combinations(sorted(raw), 2):
            require(pair not in seen, f'point pair {pair} appears twice')
            seen.add(pair)
        for p in raw:
            require(color not in at_point[p], f'colour {color} repeated at point {p}')
            at_point[p].add(color)
        lines.append(set(raw))
    require(seen == PAIR_SET, 'not a pair-covered space')
    marked = [set(line) for line in data['marked']]
    require(all(line in lines for line in marked), 'marked line missing')
    if case == 'isolated-seven':
        require(len(marked) == 1 and len(marked[0]) == 7, 'no marked 7-line')
        require(all(len(line) < 3 or line == marked[0] or line.isdisjoint(marked[0]) for line in lines), '7-line not isolated')
    else:
        require(len(marked) == 2 and all(len(line) == 6 for line in marked), 'no two marked 6-lines')
        require(marked[0].isdisjoint(marked[1]), '6-lines not disjoint')
        if case == 'two-sixes-with-outside-line':
            outside = POINTS - marked[0] - marked[1]
            require(any(outside <= line for line in lines), 'no line containing all three outside points')
    print(f'{path.name}: {len(lines)} lines, {len(seen)} unique pairs, proper {palette}-palette, {case}')


if __name__ == '__main__':
    files = sorted(Path(__file__).resolve().parent.joinpath('examples').glob('*.json'))
    require(len(files) == 5, 'expected five bundled examples')
    for path in files:
        verify(path)
