import json,collections,pathlib
p=pathlib.Path('.worktmp/bridge-audit/intersect')
R=list(map(json.loads,open('.worktmp/erdos19-intersecting-a/h10/orbits.jsonl')))
C=collections.Counter();Actual=collections.Counter()
for l in (p/'h10-negatives.tsv').read_text().splitlines():
 i,s=l.split();i=int(i);C[i]+=1
 if R[i]['profile_id']!=2:
  assert i in (5,58) and len(set(s[-4:]))==1
  Actual[i]+=1
assert Actual=={5:87,58:87}
assert R[5]['p']==0 and R[58]['p']==1
assert all(R[i]['profile']==[2,2,2,1,1,1,1] for i in Actual)
assert sum(v for i,v in C.items() if R[i]['profile_id']==2)==208
for r in R:
 if r['profile_id']==2:assert any(0 in e for e in r['Q'])
assert sum(r['profile_id']!=2 for r in R)==113 and sum(r['orbit_size'] for r in R if r['profile_id']!=2)==4830
print('PASS h10 actual guard exactly',dict(Actual),'heavy4 relaxed negatives 208; 113 actual orbits 4830 labelled')
