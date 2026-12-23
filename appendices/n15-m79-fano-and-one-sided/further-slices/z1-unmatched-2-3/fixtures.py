import csv,json,sys,subprocess
from pathlib import Path
from collections import Counter,defaultdict

src,folder=sys.argv[1:3]; targets=defaultdict(dict); other=Counter()
for row in csv.DictReader(open(src),delimiter='\t'):
    t=[tuple(sorted(x)) for x in json.loads(row['triples_json'])];d=Counter(v for triple in t for v in triple)
    z=15-len(d); top=max(d.values());unique=list(d.values()).count(top)==1
    assert z==int(row['z']) and top==int(row['max_ternary_degree']) and list(d.values()).count(top)==int(row['number_at_max'])
    if not(z==1 and top==6 and unique):other[z,top]+=1;continue
    root=next(v for v in d if d[v]==6); base=sorted(tuple(v for v in a if v!=root) for a in t if root in a)
    un=next(iter(set(d)-{root}-{v for p in base for v in p})); degree=d[un]
    assert degree==int(row['unmatched_support_degree_if_unique_six'])
    ids={v:i for i,v in enumerate(v for p in base for v in p)}; ids[un]=12
    extra=sorted(sum(1<<ids[v] for v in a) for a in t if root not in a)
    output=subprocess.run(['./locate'],input=' '.join(map(str,extra)),text=True,capture_output=True,check=True).stdout.split()
    assert len(output)==8
    targets[degree,output[0]][' '.join(output[1:])]= (row['input_line_1based'],row['fixture_id'])
assert sum(len(x) for x in targets.values())==8 and sum(other.values())==11
for (degree,k),t in sorted(targets.items()):
    file=Path(folder)/f'm79-u{degree}-{k}.tsv'; found=set()
    for i,row in enumerate(open(file),1):
        row=row.rstrip('\n')
        if row in t:
            assert row not in found; found.add(row); print('fixture',*t[row],'degree',degree,'type',k,'sorted catalogue row',i)
    assert len(found)==len(t)
print('controls outside this theorem:',dict(sorted(other.items())))
