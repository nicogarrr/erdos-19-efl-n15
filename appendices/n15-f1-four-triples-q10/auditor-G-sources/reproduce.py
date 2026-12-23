from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import csv,itertools,subprocess as sp,sys
scratch=Path('/tmp/gt4-muse')

def run(job):
    idx,r,chunk=job;a=int(r['lo']);b=int(r['hi']);n=b-a
    assert sha256(chunk).hexdigest()==r['domain_chunk_sha256']
    d=scratch/f'enc-{idx:02}';p=scratch/f'w-{idx:02}.tsv'
    try:
        with d.open('wb') as f:
            sp.run([str(scratch/'signature_input')],input=f'{n}\n'.encode()+chunk,stdout=f,check=True,timeout=20)
        with d.open('rb') as f:
            colors=sp.run([str(scratch/'colour')],stdin=f,stdout=sp.PIPE,check=True,timeout=20).stdout
    finally:
        d.unlink(missing_ok=True)
    ts=chunk.splitlines(); cs=colors.splitlines();assert len(ts)==len(cs)==n and all(len(c)==38 for c in cs)
    w=b''.join(s+b' '+c+b'\n' for s,c in zip(ts,cs));actual=sha256(w).hexdigest()
    assert actual==r['witness_sha256'],(idx,a,b,actual,r['witness_sha256'])
    p.write_bytes(w)
    return (idx,b)

lo,hi=map(int,sys.argv[1:]);rs=list(csv.DictReader(Path('literal.tsv').read_text().splitlines(),delimiter='\t'))

def jobs():
    with open('local-domain-lex.tsv','rb') as f:
        for i,r in enumerate(rs):
            size=int(r['hi'])-int(r['lo']);chunk=b''.join(itertools.islice(f,size))
            if lo<=i<hi:yield i,r,chunk
            if i==hi-1:break
with ThreadPoolExecutor(2) as ex:
    for i,e in ex.map(run,jobs()):
        if (i+1)%10==0 or i==hi-1: print(f'{i+1}/83 local literal chunk digest identical through {e}',flush=True)
