#!/usr/bin/env python3
"""Validate receipt metadata only. Never claims to replay geometries."""
from csv import DictReader
from hashlib import sha256
from pathlib import Path
import argparse, io, json, re, tarfile

if not __debug__: raise SystemExit('do not run with -O')

PARENT='c5eddeb33eee890013a0271e0b29584c43900904bdd137989fa1125c32007062'
DOMAIN='13ed36ca8a315142ee7cbc6e52ff8bdf423c24a9bdf99ac58d1e18abdcc47b1f'
WIT='6740c75a67b589e027b4674c6a5939e547dcff634a357dfa1731b41b6e51090d'
KIT='08f8cb3a2970dc5b8bd65332d4f7f92d63d576bd04f1049ec0ade0df9e4a1b6a'
PLAN='6e19932392fb6ef6fa47fcab6e4ef1903504b848aa586f98c3029aa257bb842e'
SUMS='9dd026709dd8f909fbd41e0550456a2eb87b8aaf602fbea21f719f708defefcd'
TAR='0f4f563088a601063c48a2f1f1f699b6911eeb641976d35e899661dd78162687'


def digest(buf): return sha256(buf).hexdigest()


def files(path,expected):
    assert digest(path.read_bytes())==expected,path
    with tarfile.open(path) as t:
        out={}
        for m in t:
            if m.isfile():
                name=m.name.removeprefix('./'); assert name not in out
                out[name]=t.extractfile(m).read()
    return out


def readtsv(b,delim='\t'):return list(DictReader(io.StringIO(b.decode('ascii')),delimiter=delim))


def main():
    p=argparse.ArgumentParser();p.add_argument('kit',type=Path);p.add_argument('receipts',type=Path);a=p.parse_args()
    k=files(a.kit,KIT); r=files(a.receipts,TAR)
    assert digest(k['PLAN.json'])==PLAN and digest(k['SHA256SUMS'])==SUMS
    for line in k['SHA256SUMS'].decode('ascii').splitlines():
        h,f=line.split(); assert digest(k[f])==h,f
    assert set(r)=={'INPUT.json','CONTROL.json','coverage.tsv','literal.tsv','SUMMARY.json','MANIFEST.tsv'},set(r)
    source=json.loads(r['INPUT.json']); assert source['kit_manifest_sha256']==SUMS and source['plan_sha256']==PLAN and source['parent_sha256']==PARENT and not source['smoke_only']
    plan=json.loads(k['PLAN.json']); assert json.loads(r['CONTROL.json'])==json.loads(k['CONTROL-PIN.json'])
    cov=readtsv(r['coverage.tsv']); lit=readtsv(r['literal.tsv']); assert len(cov)==221 and len(lit)==83
    assert [[int(c[x]) for x in ('lo','hi')] for c in cov]==plan['generation_windows']
    rx=re.compile(r'[0-9a-f]{64}\Z')
    for c in cov:
        assert int(c['hi'])-int(c['lo'])==int(c['parents'])
        assert int(c['z0'])+int(c['z1'])==int(c['signatures'])
        assert all(rx.fullmatch(c[x]) for x in ('parent_chunk_sha256','signature_sha256'))
    assert cov[0]['signature_sha256']==json.loads(r['CONTROL.json'])['signature_sha256']
    assert sum(int(c['signatures']) for c in cov)==15743430
    assert digest(r['coverage.tsv'])=='c95f78150584864864046525c39df2fa376915e1fd58fac673e0fc249bf46828'
    assert digest(r['literal.tsv'])=='6f272faee674685d5da65d58891837e3e6683b63ef1223bf04a0464a1aff8a4e'
    assert digest(r['SUMMARY.json'])=='89bc84280ab64b84a1a5b7df00735a49294610515fb9d00c854ecec43ad70353'
    assert digest(r['MANIFEST.tsv'])=='5fec8f1b0f2d879c3a872375cb61f8068ddc0f8ff8ad13373cee480fe4fc533c'
    end=pp=inc=0
    for l in lit:
        lo,hi,n,npp,ninc=[int(l[x]) for x in ('lo','hi','checked','pair_owners','colour_incidences')]
        assert lo==end and lo<hi and n==hi-lo and npp==105*n and ninc==103*n
        assert hi-lo<=plan['literal_chunk_rows']
        assert all(rx.fullmatch(l[x]) for x in ('domain_chunk_sha256','witness_sha256'))
        end=hi; pp+=npp; inc+=ninc
    assert (end,pp,inc)==(4137860,434475300,426199580)
    s=json.loads(r['SUMMARY.json'])
    for x,v in {'parent_sha256':PARENT,'parent_rows':2208399,'generation_windows':221,'literal_windows':83,
                'by_z':{'0':4137839,'1':21},'orbits':end,'pair_owners':pp,'colour_incidences':inc,
                'domain_sha256':DOMAIN,'witnesses_sha256':WIT}.items(): assert s[x]==v,(x,s[x],v)
    for row in readtsv(r['MANIFEST.tsv']):
        path=row['path']; size=int(row['bytes']); h=row['sha256']
        if path in r: assert size==len(r[path]) and h==digest(r[path])
        else: assert (path,size,h) in {('domain.tsv',325394525,DOMAIN),('witnesses.tsv',486771065,WIT)}
    print(f'PASS receipt metadata only: 221 + 83 complete windows; {end} orbits, {pp} pairs, {inc} point-colour incidences')

if __name__=='__main__': main()
