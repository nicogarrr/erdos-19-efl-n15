#!/usr/bin/env python3
"""Independent #19 audit: complete via higher incidence cells, not growth of point sets."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
import sys

N, M = 13, 53
EXPECTED = {(5,4,4,3,3,3):2726,(6,4,3,3,3):215,(5,5,4,3):24,(4,4,4,4,4):18,(6,5,3):8,(7,4):2}
POINT_PAIRS = tuple(combinations(range(N), 2))
PAIR_ID = {p:i for i,p in enumerate(POINT_PAIRS)}
PAIR_FULL = (1 << len(POINT_PAIRS))-1

def demand(p, *msg):
    if not p:
        raise ValueError(msg)

@cache
def renamings(profile):
    k = len(profile)
    groups = [[i for i,s in enumerate(profile) if s==t] for t in sorted(set(profile))]
    result = []
    for order in product(*(permutations(g) for g in groups)):
        image = dict((i,j) for block,new in zip(groups,order) for i,j in zip(block,new))
        result.append(tuple(sum(1<<image[i] for i in range(k) if m>>i&1) for m in range(1<<k)))
    return tuple(result)

def key_of(profile, labels):
    images = renamings(profile)
    hist = Counter(labels)
    # Construct a fixed-length string of 13 symbols. All candidate masks use
    # one byte, including mask zero; lex order is the receipt's ASCII order.
    return min(bytes(v+48 for v in sorted(t[m] for m,n in hist.items() for _ in range(n))) for t in images).decode('ascii')

@cache
def generate(profile):
    # Any point on >=2 long lines occupies a high cell. Such a cell can hold
    # only one point, and two high cells cannot consume the same pair of
    # lines. Enumerate the set of these occupied high cells directly. The
    # singleton cells then have forced capacities from the line sizes.
    k = len(profile)
    pairs = {ij:s for s,ij in enumerate(combinations(range(k),2))}
    choices = []
    for m in range(1<<k):
        ix = tuple(j for j in range(k) if m>>j&1)
        if len(ix) >= 2:
            occupied = sum(1<<pairs[ij] for ij in combinations(ix,2))
            choices.append((m,ix,occupied))
    keys = set()
    feasible_cell_sets = 0
    all_cell_sets = 0
    left = list(profile)
    high = []
    def walk(start, used):
        nonlocal feasible_cell_sets, all_cell_sets
        all_cell_sets += 1
        empty = N - len(high) - sum(left)
        if empty >= 0:
            feasible_cell_sets += 1
            labels = [0]*empty + high + [1<<i for i,c in enumerate(left) for _ in range(c)]
            keys.add(key_of(profile, labels))
        for j in range(start,len(choices)):
            m,ix,spent = choices[j]
            if not used&spent and all(left[i]>0 for i in ix):
                for i in ix: left[i]-=1
                high.append(m)
                walk(j+1,used|spent)
                high.pop()
                for i in ix: left[i]+=1
    walk(0,0)
    return keys,feasible_cell_sets,all_cell_sets

@cache
def pairs_covered(m):
    return sum(1<<i for (x,y),i in PAIR_ID.items() if m>>x&1 and m>>y&1)

def witness(profile, receipt_key, values):
    demand(len(values)==2*M, 'wrong witness size',profile,receipt_key)
    vertices_seen = 0
    pair_seen = 0
    colors = [0]*N
    longs = []
    geom = set()
    for m,c in zip(values[::2],values[1::2]):
        demand(0<m<1<<N and m.bit_count()>=2 and m not in geom, 'bad line',profile,receipt_key,m)
        demand(0<=c<N and not colors[c]&m,'bad color',profile,receipt_key,m,c)
        geom.add(m)
        colors[c] |= m
        ps = pairs_covered(m)
        demand(not ps&pair_seen,'double pair',profile,receipt_key,m)
        pair_seen |= ps
        if m.bit_count()>2:
            longs.append(m)
            vertices_seen |= m
    demand(pair_seen==PAIR_FULL,'missing pair',profile,receipt_key)
    demand(len(longs)==len(profile),'bad profile length',profile,receipt_key)
    longs.sort(key=lambda m:(-m.bit_count(),m))
    demand(tuple(m.bit_count() for m in longs)==profile,'bad profile',profile,receipt_key)
    labels = [sum(1<<i for i,m in enumerate(longs) if m>>v&1) for v in range(N)]
    demand(key_of(profile,labels)==receipt_key,'wrong id',profile,receipt_key)
    demand(labels.count(0)==N-vertices_seen.bit_count(),'zero mask mismatch',profile,receipt_key)
    return labels.count(0)

def run(path):
    keys = defaultdict(set)
    summary = {}
    witnesses = defaultdict(dict)
    ends = {}
    negative = None
    for lineno,line in enumerate(path.read_text().splitlines(),1):
        action,pr,*body = line.split()
        profile = tuple(map(int,pr.split(',')))
        demand(profile in EXPECTED,'unexpected profile',lineno)
        if action=='K':
            k,encoded = body
            j = int(k)
            demand(1<=j<=len(profile),'bad depth',lineno)
            subset = keys[profile,j]
            demand(len(encoded)==N and encoded not in subset,'duplicate or bad key',lineno)
            demand(all(48<=ord(c)<48+(1<<j) for c in encoded),'mask outside range',lineno)
            subset.add(encoded)
        elif action=='P':
            j,parents,tests,passing,children = map(int,body)
            demand((profile,j) not in summary and 1<=j<=len(profile),'bad depth summary',lineno)
            demand(0<children<=passing<=tests and tests==parents*comb(N,profile[j-1]),'bad tests',lineno)
            summary[profile,j] = (parents,tests,passing,children)
        elif action=='W':
            key,*raw = body
            demand(key not in witnesses[profile],'duplicate witness',lineno)
            vals=tuple(map(int,raw))
            witnesses[profile][key] = witness(profile,key,vals)
            if negative is None:
                negative=(profile,key,vals)
        elif action=='T':
            t,fail,peak=map(int,body)
            demand(profile not in ends and fail==0 and 0<peak<=100000,'fail or bad peak',lineno)
            ends[profile]=(t,peak)
        else:
            raise ValueError(('unresolved or unexpected record',lineno,action))
    must={(p,j) for p in EXPECTED for j in range(1,len(p)+1)}
    demand(set(summary)==set(keys)==must and set(witnesses)==set(ends)==set(EXPECTED),'missing profile/depth')
    total_tested=0
    for p,want in EXPECTED.items():
        last = 1
        depths = []
        raw_feasible=[]
        for j in range(1,len(p)+1):
            actual,feasible,seen=generate(p[:j])
            have=keys[p,j]
            nr,nt,np,nc=summary[p,j]
            demand(actual==have and nc==len(actual) and nr==last,'coverage mismatch',p,j,len(actual),len(have))
            depths.append(nc)
            raw_feasible.append((feasible,seen))
            last=nc
            total_tested += nt
        n,peak=ends[p]
        demand(last==want==n and set(witnesses[p])==actual,'final not exact',p,last,want)
        zeros=Counter(witnesses[p].values())
        print('profile',','.join(map(str,p)),'depths',depths,'literally_verified',last,'zero_mask_point_hist',dict(sorted(zeros.items())),'raw_cells_final',raw_feasible[-1],'producer_peak',peak)
    p,k,v = negative
    z=list(v)
    for i,j in combinations(range(M),2):
        if z[2*i]&z[2*j]:
            z[2*j+1]=z[2*i+1]
            break
    try:
        witness(p,k,z)
    except ValueError:
        pass
    else:
        raise ValueError('mutation not rejected')
    print('PASS distinct high-cell generation, all exact prefix keys, all 2993 literals, caps/omissions zero, improper color rejected; producer vertex tests',total_tested)

if __name__=='__main__':
    run(Path(sys.argv[1]))
