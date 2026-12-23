#!/usr/bin/env python3
"""Verificador independiente (Python, implementacion distinta del C++):
- soluciones (s,t,q) para R=0,1 en F2 m=19 y R=11 imposible / R=12 sin elevadas
- clasificacion de candidatas largas extra en raiz disjunta
- testigos exportados en salida.txt: particion 105, colores incidentes
  distintos, m=19, R literal, exactamente quintetos A,B, tipos de elevadas
- recuento propio de rejillas+torso de cada representante con rejilla
  (DFS MRV en Python) contra las cifras del C++
Uso: python3 verifica-r01.py salida.txt
"""
import itertools, re, sys
from collections import Counter

fails = []
def check(cond, msg):
    print(("OK  " if cond else "FAIL"), msg)
    if not cond: fails.append(msg)

# 1) soluciones
for R, expect in [(1, {(1,3,0),(4,1,0),(2,1,1),(0,1,2)}),
                  (0, {(6,0,0),(3,2,0),(0,4,0),(4,0,1),(1,2,1),(2,0,2),(0,0,3)})]:
    got = {(s,t,q) for s in range(7) for t in range(5) for q in range(4)
           if 2*s+3*t+4*q == 12-R}
    check(got == expect, f"R={R} tipos {sorted(got)}")
check(not [(s,t,q) for s in range(7) for t in range(5) for q in range(4)
           if 2*s+3*t+4*q == 1], "R=11 imposible (2s+3t+4q=1 sin soluciones)")
check({(s,t,q) for s in range(7) for t in range(5) for q in range(4)
       if 2*s+3*t+4*q == 0} == {(0,0,0)}, "R=12 <=> sin elevadas")

# 2) clasificacion candidatas: lineas largas extra != A,B, |L| in 3,4,
#    cortan A y B en <=1
A, B, W = set(range(5)), set(range(5,10)), set(range(10,15))
cnt = Counter()
for sz in (3,4):
    for L in itertools.combinations(range(15), sz):
        s = set(L); a,b,w = len(s&A), len(s&B), len(s&W)
        if a>1 or b>1: continue
        if (a,b,w)==(1,1,1): cnt['transversal']+=1
        elif (a,b,w) in [(1,0,2),(0,1,2)]: cnt['s']+=1
        elif (a,b,w) in [(1,0,3),(0,1,3)]: cnt['t']+=1
        elif (a,b,w)==(1,1,2): cnt['q']+=1
        elif (a,b,w) in [(0,0,3),(0,0,4)]: cnt['torso']+=1
        else: cnt[f'OTRA{a}{b}{w}']+=1
check(cnt==Counter({'transversal':125,'s':100,'t':100,'q':250,'torso':15}),
      f"candidatas {dict(cnt)}")

# 3) testigos + recuento rejillas/torso por representante con rejilla
text = open(sys.argv[1] if len(sys.argv)>1 else 'salida.txt').read()
rep_lines = [l for l in text.splitlines() if l.startswith('REP ')]
print(f"representantes con rejilla en salida: {len(rep_lines)}")

def kind_of(e):
    a=len([p for p in e if p<5]); b=len([p for p in e if 5<=p<10]); w=len([p for p in e if p>=10])
    return {(1,0,2):'s',(0,1,2):'s',(1,0,3):'t',(0,1,3):'t',(1,1,2):'q'}[(a,b,w)]

def recount(elev):
    forbA=[set() for _ in range(5)]; forbB=[set() for _ in range(5)]; blocked=set()
    for e in elev:
        a=[p for p in e if p<5]; b=[p-5 for p in e if 5<=p<10]; ws=[p-10 for p in e if p>=10]
        for w in ws:
            if a: forbA[a[0]].add(w)
            if b: forbB[b[0]].add(w)
        if a and b: blocked.add((a[0],b[0]))
    grid={}; rowS=[set() for _ in range(5)]; colS=[set() for _ in range(5)]
    grids=0
    cells=[(a,b) for a in range(5) for b in range(5)]
    def dfs(filled, empties):
        nonlocal grids
        if filled==19: grids+=1; return
        unknown=[c for c in cells if c not in grid]
        if filled+len(unknown)<19 or empties>6: return
        # MRV
        best=None; bestopts=None
        for (a,b) in unknown:
            opts=[] if (a,b) in blocked else [s for s in range(5)
                if s not in rowS[a] and s not in colS[b] and s not in forbA[a] and s not in forbB[b]]
            if bestopts is None or len(opts)<len(bestopts): best,bestopts=(a,b),opts
            if len(opts)==0: break
        a,b=best
        for s in bestopts:
            grid[(a,b)]=s; rowS[a].add(s); colS[b].add(s)
            dfs(filled+1,empties)
            del grid[(a,b)]; rowS[a].discard(s); colS[b].discard(s)
        if empties<6 and filled+len(unknown)-1>=19:
            grid[(a,b)]=-1; dfs(filled,empties+1); del grid[(a,b)]
    dfs(0,0)
    # torso: subconjuntos disjuntos en pares de elevadas y entre si
    elev_pairs={tuple(sorted(p)) for e in elev for p in itertools.combinations(e,2)}
    torso=[L for sz in (3,4) for L in itertools.combinations(range(10,15),sz)]
    opts=0
    def trec(i,used):
        nonlocal opts
        if i==len(torso): opts+=1; return
        trec(i+1,used)
        pr={tuple(sorted(p)) for p in itertools.combinations(torso[i],2)}
        if not pr&used: trec(i+1,used|pr)
    trec(0,elev_pairs)
    return grids, opts

for line in rep_lines:
    m=re.match(r'REP (R\d+_s(\d+)t(\d+)q(\d+)) (\d+) orbit=(\d+) elev=\[(.*?)\] torsoOpts=(\d+) grids=(\d+) completions=(\d+) colored=(\d+) witness=\[(.*)\]',line)
    check(m is not None, f"parse REP {line[:60]}")
    if not m: continue
    case,s,t,q,ri,orbit,elev_s,torso_n,grids_n,comp_n,col_n,wit_s = m.groups()
    R=int(case[1]); s,t,q=int(s),int(t),int(q)
    elev=[tuple(int(x) for x in e.split(',')) for e in re.findall(r'\{([\d,]+)\}',elev_s)]
    kinds=Counter(kind_of(e) for e in elev)
    check(kinds==Counter({'s':s,'t':t,'q':q})-Counter({k:0 for k in 'stq' if Counter({'s':s,'t':t,'q':q})[k]==0}) or
          all(kinds[k]==v for k,v in zip('stq',(s,t,q))),
          f"{case} rep{ri} tipos elevadas {dict(kinds)} vs s{s}t{t}q{q}")
    # testigo literal
    wit=[(tuple(int(x) for x in pts.split(',')),int(c))
         for pts,c in re.findall(r'\{([\d,]+)\}:(\d+)',wit_s)]
    pairs=[tuple(sorted(p)) for pts,_ in wit for p in itertools.combinations(pts,2)]
    check(sorted(pairs)==[tuple(sorted(p)) for p in itertools.combinations(range(15),2)],
          f"{case} rep{ri} testigo particion 105 pares")
    ok=True
    for p in range(15):
        cols=[c for pts,c in wit if p in pts]
        if len(cols)!=len(set(cols)): ok=False
    check(ok, f"{case} rep{ri} testigo colores incidentes distintos")
    quintets=sorted(pts for pts,_ in wit if len(pts)==5)
    check(quintets==[(0,1,2,3,4),(5,6,7,8,9)], f"{case} rep{ri} quintetos exactamente A,B")
    m19=sum(1 for pts,_ in wit if len(pts)==3 and
            len([p for p in pts if p<5])==1 and len([p for p in pts if 5<=p<10])==1)
    cov={tuple(sorted(p)) for pts,_ in wit if len(pts)>=3 for p in itertools.combinations(pts,2)}
    Rlit=sum(1 for x in range(10) for y in range(10,15) if (x,y) not in cov)
    check(m19==19 and Rlit==R, f"{case} rep{ri} testigo m={m19} R={Rlit}")
    check(set(elev)<= {pts for pts,_ in wit}, f"{case} rep{ri} elevadas en testigo")
    # recuento propio
    g,opts=recount(elev)
    check(g==int(grids_n) and opts==int(torso_n) and g*opts==int(comp_n)==int(col_n),
          f"{case} rep{ri} recuento rejillas={g} torso={opts} comp={g*opts} vs C++ {grids_n}/{torso_n}/{comp_n}/{col_n}")

# 4) totales de salida
tot=re.search(r'TOTAL completions=(\d+) colored=(\d+) greedy=(\d+) dsatur=(\d+) unresolved=(\d+) uncolourable=(\d+)',text)
check(tot is not None, "linea TOTAL presente")
if tot:
    comp,col,gr,ds,un,uc=map(int,tot.groups())
    check(comp==col and gr+ds==col and un==0 and uc==0, f"TOTAL {tot.groups()}")
    res=re.findall(r'RESULT (\S+) universeRaw=(\d+) universeCap=(\d+) reps=(\d+) repsWithGrid=(\d+) grids=(\d+) completions=(\d+) colored=(\d+)',text)
    check(len(res)==11, f"11 tipos RESULT (7 R0 + 4 R1) got {len(res)}: {[r[0] for r in res]}")
    check(sum(int(r[6]) for r in res)==comp, "suma completions por tipo = TOTAL")

# 5) tipos con universeCap=0 y universo bruto >0: enumeracion propia de TODOS
#    los conjuntos etiquetados con linea fijada; conteo = universeRaw y todos
#    violan alguna cota de capacidad necesaria para rejilla de 19.
def pairmask(L):
    m=0
    for x,y in itertools.combinations(L,2):
        m|=1<<(x*15-x*(x+1)//2+(y-x-1))
    return m
CAND={'s':[],'t':[],'q':[]}
for a in range(5):
    for ws in itertools.combinations(range(10,15),2):
        CAND['s'].append((a,)+ws); CAND['s'].append((a+5,)+ws)
    for ws in itertools.combinations(range(10,15),3):
        CAND['t'].append((a,)+ws); CAND['t'].append((a+5,)+ws)
    for b in range(5,10):
        for ws in itertools.combinations(range(10,15),2):
            CAND['q'].append((a,b)+ws)
PM={k:[pairmask(c) for c in v] for k,v in CAND.items()}

def capacity_ok(elev):
    fA=[set() for _ in range(5)]; fB=[set() for _ in range(5)]; blk=set()
    for e in elev:
        a=[p for p in e if p<5]; b=[p-5 for p in e if 5<=p<10]; ws=[p-10 for p in e if p>=10]
        for w in ws:
            if a: fA[a[0]].add(w)
            if b: fB[b[0]].add(w)
        if a and b: blk.add((a[0],b[0]))
    capR=sum(min(sum(1 for b in range(5) if (a,b) not in blk),5-len(fA[a])) for a in range(5))
    capC=sum(min(sum(1 for a in range(5) if (a,b) not in blk),5-len(fB[b])) for b in range(5))
    capS=0
    for s in range(5):
        rows=sum(1 for a in range(5) if s not in fA[a] and
                 any((a,b) not in blk and s not in fB[b] for b in range(5)))
        cols=sum(1 for b in range(5) if s not in fB[b] and
                 any((a,b) not in blk and s not in fA[a] for a in range(5)))
        cells=sum(1 for a in range(5) for b in range(5)
                  if (a,b) not in blk and s not in fA[a] and s not in fB[b])
        capS+=min(rows,cols,cells)
    return capR>=19 and capC>=19 and capS>=19

res_all=re.findall(r'RESULT (R\d+_s(\d+)t(\d+)q(\d+)) universeRaw=(\d+) universeCap=(\d+)',text)
for case,s,t,q,raw,cap in res_all:
    s,t,q,raw,cap=int(s),int(t),int(q),int(raw),int(cap)
    if cap!=0 or raw==0: continue
    fixed_kind='t' if t>=1 else ('q' if q>=1 else 's')
    fixed={'t':(0,10,11,12),'q':(0,5,10,11),'s':(0,10,11)}[fixed_kind]
    need={'s':s,'t':t,'q':q}; need[fixed_kind]-=1
    kinds=[k for k in 'stq' if need[k]>0]
    ctr=[0,0]; chosen=[fixed]
    def rec(ki,used):
        if ki==len(kinds):
            ctr[0]+=1
            if capacity_ok(chosen): ctr[1]+=1
            return
        k=kinds[ki]
        def pick(pos,left,u):
            if left==0: rec(ki+1,u); return
            for i in range(pos,len(CAND[k])):
                if len(CAND[k])-i<left: break
                if PM[k][i]&u: continue
                chosen.append(CAND[k][i]); pick(i+1,left-1,u|PM[k][i]); chosen.pop()
        pick(0,need[k],used)
    rec(0,pairmask(fixed))
    check(ctr[0]==raw and ctr[1]==0,
          f"{case} cap0: enumerados {ctr[0]} (raw {raw}), pasan capacidad {ctr[1]}")

print("FAILS",len(fails))
sys.exit(1 if fails else 0)
