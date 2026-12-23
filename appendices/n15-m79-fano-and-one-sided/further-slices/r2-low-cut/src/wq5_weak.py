from whi import run
from wq5 import geometries
import json,sys
mode=sys.argv[1];rows={tuple(map(tuple,d['pure'])):d for d in map(json.loads,open(sys.argv[2]))};ct={}
if mode=='produce':
 from wstress import search_colors
else:search_colors=None
for H in geometries(5):
 row=rows.pop(H);r,n=run(H,row['bank'],search_colors)
 if mode=='produce':
  print(json.dumps(dict(pure=H,bank=r,counts=n),separators=(',',':')))
 else:assert n==row['counts'];print(H,len(r),dict(n))
assert not rows
