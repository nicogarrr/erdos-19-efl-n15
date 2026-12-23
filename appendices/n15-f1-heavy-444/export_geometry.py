#!/usr/bin/env python3
"""Export complete exterior lines, in the exact order used by the verified root."""
import argparse,gzip,itertools,json
p=argparse.ArgumentParser();p.add_argument('cores');a=p.parse_args()
with gzip.open(a.cores,'rt') as fp: data=json.load(fp)
P=list(itertools.combinations(range(10),2));print(len(data))
for raw,*_ in data:
  hit={x for b in raw for x in itertools.combinations(b,2)}
  full=raw+[x for x in P if x not in hit]
  print(len(full),*(sum(1<<v for v in l) for l in full))
