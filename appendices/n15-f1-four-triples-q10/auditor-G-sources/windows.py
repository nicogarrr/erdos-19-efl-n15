from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from hashlib import sha256
import csv,itertools,subprocess
with open('coverage.tsv',newline='') as f: rows=list(csv.DictReader(f,delimiter='\t'))

def run(args):
    r,b=args
    a,e=int(r['lo']),int(r['hi']);p=Path('out',f'p{a:07}-{e:07}.tsv');w=Path('out',f's{a:07}-{e:07}.tsv')
    assert sha256(b).hexdigest()==r['parent_chunk_sha256'],a
    p.write_bytes(b)
    with w.open('wb') as f:
        proc=subprocess.run(['./audit-cover',str(p),'0',str(e-a)],stdout=f,stderr=subprocess.PIPE,timeout=10,check=True)
    text=w.read_bytes();assert sha256(text).hexdigest()==r['signature_sha256'],(a,sha256(text).hexdigest(),r['signature_sha256'])
    ls=text.splitlines(); assert len(ls)==int(r['signatures']) and sum(l.startswith(b'4 10 0 ') for l in ls)==int(r['z0']) and sum(l.startswith(b'4 10 1 ') for l in ls)==int(r['z1'])
    p.unlink()
    return e

def chunks():
    with open('t3/witnesses.tsv','rb') as f:
        for r in rows:
            a,e=int(r['lo']),int(r['hi']);yield r,b''.join(itertools.islice(f,e-a))
        assert f.read()==b''
with ThreadPoolExecutor(max_workers=2) as ex:
    for k,e in enumerate(ex.map(run,chunks()),1):
        if k%25==0 or k==len(rows):print(f'{k}/{len(rows)} exact window digests through {e}',flush=True)
