from verify import geometry,verify,W
from collections import Counter
import json
from pathlib import Path
for tag in ('joint','one','pre','w7'):
    x=json.loads(Path(f'm79-h11-extra-{tag}.json').read_text());r,c=x['geometry'],x['witness'];verify(r,c)
    G=geometry(r)[3];deg=Counter(v for e in G for v in e);h9=c['special_lifts'][1];required7={w for w in W if deg[w]==7};pre={w for w in (set(h9)&W if h9 else ()) if deg[w]==6};
    if tag=='joint':assert required7 and pre
    if tag=='one':assert h9 is None
    if tag=='pre':assert pre and not required7
    if tag=='w7':assert required7 and not pre
    assert required7|pre<={e[1] for e in c['matching8']}
    print(tag,r['id'],'W7',sorted(required7),'W6 preabsorption',sorted(pre),'matching8',c['matching8'],'PASS')
