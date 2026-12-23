#!/usr/bin/env python3
"""Replay each module without changing shipped inputs."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse,lzma,os,shutil,subprocess,sys
D=Path(__file__).resolve().parent
MODULES=('h8k2','h8k3','h8k4','h8k5','h8k6','h9k3','h9k4','h9k5','h9k6-441','h9k6-432','h9k6-333','h10k4','h10k5')
CERT={'h8k2':('a3','a3'),'h8k3':('a3','a3'),'h8k4':('a3_ten','a3-ten'),'h8k5':('a22','a22'),'h9k4':('a2','a2')}

def work(name):
    p=D/name; log=[];env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
    def run(*a):
        r=subprocess.run(a,cwd=p,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,check=False)
        txt=r.stdout.decode();log.append(txt)
        if r.returncode:raise RuntimeError((name,a,r.returncode,txt))
        return r.stdout
    py=sys.executable
    if name=='h9k6-333':run(py,'check.py')
    else:
        got=run(py,'planner.py');assert got==(p/'plans.jsonl').read_bytes(),name
        log[-1]='Literal plan stream matches generation\n'
    for s in ('w_previous.py','w_palette.py','w_guard4.py','w3.py'):
        if (p/s).exists():run(py,s)
    v='verify_ordinary.py' if name=='h9k6-333' else 'verify.py'
    for prefix in ('','hard-','hard-three-'):
        if (p/f'{prefix}fixtures.jsonl').exists():
            args=(f'{prefix}fixtures.jsonl',f'{prefix}witnesses.jsonl');run(py,v,*args) if name=='h9k6-441' else run(py,v,'--fixtures',args[0],'--witnesses',args[1])
    if (p/'negatives.py').exists():run(py,'negatives.py')
    if name in CERT:
        mod,stub=CERT[name];run(py,f'{mod}_domain_check.py')
        with TemporaryDirectory() as dr:
            b=Path(dr)/'witnesses.bin';ex=Path(dr)/'verify';
            with lzma.open(p/f'{stub}-witnesses.bin.xz') as reader,b.open('wb') as output:shutil.copyfileobj(reader,output)
            run('c++','-std=c++17','-O3',f'{mod}_verify.cpp','-o',str(ex));run(str(ex),f'{stub}-domain.txt',str(b))
    return ''.join(log)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('modules',nargs='*');p.add_argument('--jobs',type=int,default=2);p.add_argument('--write-receipts',action='store_true');a=p.parse_args();modules=a.modules or MODULES
    assert set(modules)<=set(MODULES)
    with ThreadPoolExecutor(max_workers=a.jobs) as ex:
        for n,res in zip(modules,ex.map(work,modules)):
            if a.write_receipts:(D/n/'receipt.txt').write_text(res)
            print(f'PASS {n}')
