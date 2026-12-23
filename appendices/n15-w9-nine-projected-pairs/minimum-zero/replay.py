#!/usr/bin/env python3
"""Independent exact-cover replay over one fixed leave, with symmetry and controls."""
from itertools import combinations

V = frozenset(range(9))
E = frozenset(combinations(sorted(V), 2))

def pairs(block):
    return frozenset(combinations(sorted(block), 2))

BLOCKS = {
    size: [(b, pairs(b)) for b in combinations(sorted(V), size)]
    for size in (3, 4)
}

def search(leave, q):
    allowed = E - leave
    quad = [(b,e) for b,e in BLOCKS[4] if e <= allowed]
    tri = [(b,e) for b,e in BLOCKS[3] if e <= allowed]
    by_edge = {e:[(b,B) for b,B in tri if e in B] for e in allowed}
    stats = dict(quad_families=0, triangle_nodes=0, solutions=0)
    def triples(left):
        stats['triangle_nodes'] += 1
        if not left:
            stats['solutions'] += 1
            return
        eligible = min(([B for _,B in by_edge[e] if B <= left] for e in sorted(left)), key=len)
        for B in eligible:
            triples(left-B)
    def quads(left, start, todo):
        if todo == 0:
            stats['quad_families'] += 1
            triples(left)
            return
        for j in range(start, len(quad)):
            B = quad[j][1]
            if B <= left:
                quads(left-B,j+1,todo-1)
    quads(allowed,0,q)
    return stats

def affine_blocks():
    return sorted({tuple(sorted({3*((r+k*dr)%3)+(c+k*dc)%3 for k in range(3)}))
                   for r in range(3) for c in range(3)
                   for dr,dc in ((0,1),(1,0),(1,1),(1,2))})

def verify_cover(leave, blocks):
    used = set()
    for block in blocks:
        if len(block) not in (3,4) or not set(block) <= V or len(set(block)) != len(block):
            return False
        B = pairs(block)
        if used & B or leave & B:
            return False
        used.update(B)
    return used == E-leave

def main():
    affine = affine_blocks()
    if len(affine) != 12 or not verify_cover(frozenset(), affine):
        raise RuntimeError('invalid independent affine fixture')
    through0 = [b for b in affine if 0 in b]
    for removed_count, status in ((3, 'P9, min s=1'), (4, 'P12, min s=0')):
        removed = through0[:removed_count]
        leave = frozenset().union(*(pairs(b) for b in removed))
        witness = [b for b in affine if b not in removed]
        assert len(leave) == 3*removed_count and verify_cover(leave, witness)
        assert not verify_cover(leave, witness[:-1])
        assert not verify_cover(leave, witness+[witness[0]])
        result = search(leave,0)
        assert result['solutions'] > 0
        print(f'CONTROL {status}: {result}; omitted and duplicated blocks rejected')
    # Any leave of size nine at a point of s=0 is the 0-star plus an edge.
    # All choices of the extra edge are equivalent by relabeling 1,...,8.
    leave = frozenset((0,i) for i in range(1,9)) | {(1,2)}
    print('TARGET P9, s(0)=0: fixed 0-star plus edge (1,2)')
    for q in range(5):
        t=9-2*q
        result=search(leave,q)
        print(f't={t} q={q}: {result}')
        assert result['solutions'] == 0, (t,q,result)
    print('PASS: all five arithmetic cases rejected')

if __name__ == '__main__':
    main()
