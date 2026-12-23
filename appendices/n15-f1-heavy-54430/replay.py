#!/usr/bin/env python3
"""Rebuild and replay F1 (5,4,4,3,0) with a per-core receipt comparison."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
WINDOWS = (0, 25, 50, 75, 100, 125, 150, 175, 200, 245, 290, 335, 390, 450,
           520, 620, 750, 900, 1100, 1400, 1750, 2200, 2900, 3600, 4300, 4919)
NEGATIVE = [(330, 390), (1350, 1550)]
HEADER = 'core\tfull\torbits\tpairs\tquadruple\texact\tgap'
BANK = '42b624f14f9c667c9a044ff366d5e5172b4ef074d20643fdc7a53ab4b6c39566'


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def receipt(name):
    header, *body = (root / name).read_text().splitlines()
    require(header == HEADER, f'bad receipt header: {name}')
    result = {}
    for row in body:
        i, *tail = map(int, row.split('\t'))
        require(len(tail) == 6 and i not in result, f'bad receipt row: {row}')
        result[i] = row
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode', choices=('positive', 'negative', 'verify'), nargs='?', default='positive')
    p.add_argument('bounds', type=int, nargs='*', metavar='START END')
    p.add_argument('--jobs', type=int, default=1)
    p.add_argument('--bank-out', type=Path)
    a = p.parse_args()
    require(a.jobs >= 1 and len(a.bounds) in (0, 2), 'invalid arguments')
    require(not a.bounds or a.mode == 'positive' and 0 <= a.bounds[0] < a.bounds[1] <= 4919,
            'bounds must satisfy 0 <= START < END <= 4919, positive mode only')
    subprocess.run(['sha256sum', '-c', 'SHA256SUMS'], cwd=root, check=True)
    with TemporaryDirectory(prefix='f1-54430-') as work:
        w = Path(work)
        shutil.copytree(root / 'chain', w / 'chain')
        shutil.copy2(root / 'reconstruir-54430.sh', w)
        subprocess.run(['sh', str(w / 'reconstruir-54430.sh')], check=True)
        ch = w / 'chain'
        bank = ch / 'bank-54420.txt'
        digest = hashlib.sha256()
        with bank.open('rb') as f:
            for block in iter(lambda: f.read(1 << 20), b''):
                digest.update(block)
        require(digest.hexdigest() == BANK, 'wrong baseline')
        subprocess.run([sys.executable, str(root / 'verify_bank.py'), str(bank)], check=True)
        subprocess.run([sys.executable, str(root / 'verify_exact.py'), str(bank),
                        str(root / 'exact-witnesses.txt'), str(root / 'recibo-54430.tsv')], check=True)
        if a.bank_out:
            with bank.open('rb') as f, a.bank_out.open('xb') as out:
                shutil.copyfileobj(f, out)
        if a.mode == 'verify':
            print('PASS verify')
            return

        expected = receipt('recibo-54430.tsv')
        require(list(expected) == list(range(4919)), 'incomplete positive receipt')
        if a.mode == 'negative':
            expected = receipt('recibo-control-54440.tsv')
            bank = ch / 'bank-54440.txt'
            windows = NEGATIVE
        else:
            windows = [tuple(a.bounds)] if a.bounds else list(zip(WINDOWS, WINDOWS[1:]))
        binpath = w / 'checker'
        subprocess.run([os.environ.get('CXX', 'g++'), '-std=c++17', '-Wall', '-Wextra',
                        '-O3', *shlex.split(os.environ.get('CXXFLAGS', '')), '-DF1_TRACE_EXACT',
                        str(root / 'f1_54430.cpp'), '-o', str(binpath)], check=True)

        def run(win):
            lo, hi = win
            with bank.open() as f:
                res = subprocess.run([str(binpath), str(hi), str(lo), '2',
                                      str(ch / 'f1_exterior_automorphisms.txt')], stdin=f,
                                     capture_output=True, text=True)
            rows, last = res.stdout.splitlines()[:-1], res.stdout.splitlines()[-1:]
            want_fail = a.mode == 'negative'
            require(res.returncode == int(want_fail), f'bad exit for {lo}:{hi}: {res.returncode}')
            require(rows == ['CORE\t'+expected[i] for i in range(lo, hi)], f'bad trace {lo}:{hi}')
            require(len(last) == 1 and last[0].startswith(f'TOTAL CORES {hi-lo} '),
                    f'bad interval total {lo}:{hi}')
            labels = {'EXACTPASS', 'FAIL'} if want_fail else {'EXACTPASS'}
            require(all(line.split()[0] in labels for line in res.stderr.splitlines()),
                    f'unexpected diagnostics {lo}:{hi}')
            print(f'{lo}:{hi} {last[0]}', flush=True)
            label = 'FAIL ' if want_fail else 'EXACTPASS '
            return [line for line in res.stderr.splitlines() if line.startswith(label)]

        with ThreadPoolExecutor(a.jobs) as pool:
            literals = [s for window in pool.map(run, windows) for s in window]
        if a.mode == 'negative':
            require(literals == (root / 'solicitudes-control-54440.txt').read_text().splitlines(),
                    'negative requests differ')
        else:
            lo, hi = a.bounds or (0, 4919)
            require(literals == [s for s in (root / 'exact-witnesses.txt').read_text().splitlines()
                                 if lo <= int(s.split()[1]) < hi], 'exact witness trace differs')
        print(f'PASS {a.mode}')


if __name__ == '__main__':
    main()
