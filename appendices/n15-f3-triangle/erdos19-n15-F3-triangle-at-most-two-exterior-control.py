#!/usr/bin/env python3
"""Exact orbit coverage and direct verification of stored positive colourings."""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path

P = tuple(range(15))
Q = ((0,1,2,10,11), (3,4,5,9,11), (6,7,8,9,10))
E = {12, 13, 14}
TRIPLE_COORDS = tuple(product(range(3), repeat=3))
TRIPLES = tuple((a,3+b,6+c) for a,b,c in TRIPLE_COORDS)
INDICES = {t:i for i,t in enumerate(TRIPLES)}
S3 = tuple(permutations(range(3)))
COLOURS = '0123456789abcde'
TABLE = Path(__file__).with_name('erdos19-n15-F3-triangle-at-most-two-exterior-witness.tsv')


def transform_line(f, p):
    return tuple(sorted(p[v] for v in f))


def all_private_actions():
    """Point permutations without the independent permutation of E."""
    for axes in S3:
        for local in product(S3, repeat=3):
            priv = tuple(3*axes[j] + local[j][i] for j in range(3) for i in range(3))
            p = priv + tuple(9+j for j in axes)
            trans = tuple(INDICES[transform_line(t,p)] for t in TRIPLES)
            yield p, trans


def all_transversal_families():
    """Visit cells (a,b) of a partial Latin square, then choose c or empty."""
    def go(k, rows, cols, tag):
        if k == 9:
            yield tag
            return
        a,b = divmod(k,3)
        yield from go(k+1,rows,cols,tag)
        for c in range(3):
            d = 1 << c
            if (rows[a] | cols[b]) & d:
                continue
            rows[a] ^= d; cols[b] ^= d
            yield from go(k+1,rows,cols,tag | (1 << (3*k+c)))
            rows[a] ^= d; cols[b] ^= d
    return set(go(0,[0]*3,[0]*3,0))


def indices(tag):
    return [i for i in range(27) if (tag >> i) & 1]


def transform_family(support, action):
    return sum(1 << action[i] for i in support)


def private_representatives(actions):
    pending = all_transversal_families()
    assert len(pending) == 11776
    while pending:
        key = min(pending)
        support = indices(key)
        orbit = {transform_family(support,g) for _,g in actions}
        assert orbit <= pending
        pending -= orbit
        yield key, support


def all_exterior_candidates():
    return [f for r in (3,4) for f in combinations(P,r)
            if set(f)&E and all(len(set(f)&set(A))<=1 for A in Q)]


def exterior_representatives(key, support, actions, candidates):
    core = [set(TRIPLES[i]) for i in support]
    choices = {f for f in candidates if all(len(set(f)&s)<=1 for s in core)}
    stabilizer = [p + tuple(12+j for j in e) for p,g in actions
                  if transform_family(support,g)==key for e in S3]
    lookup = {}
    fixed = {}
    pending = set(choices)
    yield ()
    while pending:
        f = min(pending)
        fixed[f] = []
        for p in stabilizer:
            dest = transform_line(f,p)
            assert dest in choices
            pending.discard(dest)
            if dest == f:
                fixed[f].append(p)
            lookup[dest] = (f,p)  # p maps the representative to dest
        yield (f,)
    assert set(lookup) == choices
    for f in fixed:
        first = set(f)
        rem = {g for g in choices if lookup[g][0] >= f and len(first.intersection(g))<=1}
        while rem:
            g = min(rem)
            rem.difference_update(transform_line(g,p) for p in fixed[f])
            r,p = lookup[g]
            if r == f:
                inv = tuple(p.index(v) for v in P)
                # Swapping the two marks can keep the same first orbit.
                # Map g to f, then canonicalize the old f under Stab(f).
                swapped = min(transform_line(transform_line(f,inv),h) for h in fixed[f])
                if swapped < g:
                    continue
            yield f,g


def witness_table():
    result = {}
    with TABLE.open() as stream:
        assert next(stream).rstrip('\n') == 'private_mask\touter_masks\tcolors'
        for row in stream:
            t, s, colours = row.rstrip('\n').split('\t')
            masks = tuple(map(int,s.split(','))) if s != '-' else ()
            ext = tuple(tuple(v for v in P if (m>>v)&1) for m in masks)
            assert all(m==sum(1<<v for v in f) for m,f in zip(masks,ext))
            key = int(t),ext
            assert key not in result
            result[key] = colours
    return result


def literal(support, ext, string):
    lines = list(Q) + [TRIPLES[i] for i in support] + list(ext)
    pairs = [p for F in lines for p in combinations(F,2)]
    already = set(pairs)
    assert len(pairs) == len(already)
    lines.extend(p for p in combinations(P,2) if p not in already)
    assert len(lines) == len(string) and set(string) <= set(COLOURS)
    incident = [0]*15
    covered = set()
    for F,c in zip(lines,string):
        b = 1 << COLOURS.index(c)
        for v in F:
            assert not incident[v]&b
            incident[v] |= b
        for p in combinations(F,2):
            assert p not in covered
            covered.add(p)
    assert covered == set(combinations(P,2))


def main():
    data = witness_table()
    actions = list(all_private_actions())
    assert len(actions) == 1296 and len({p for p,_ in actions})==1296
    candidates = all_exterior_candidates()
    assert len(candidates) == 346
    totals=Counter()
    for key,support in private_representatives(actions):
        for ext in exterior_representatives(key,support,actions,candidates):
            literal(support,ext,data.pop((key,ext)))
            totals[len(support),len(ext)] += 1
    assert not data
    assert [sum(totals[t,e] for t in range(10)) for e in range(3)] == [39,1090,29190]
    print('Private triples | zero exterior | one exterior | two exterior')
    for t in range(10):
        print(t, *(totals[t,e] for e in range(3)))
    print('Literal colourings checked:',sum(totals.values()))
    print('PASS: exact coverage of the marked cores with at most two exterior long lines.')


if __name__ == '__main__':
    main()
