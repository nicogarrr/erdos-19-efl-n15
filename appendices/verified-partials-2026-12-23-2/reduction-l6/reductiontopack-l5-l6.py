#!/usr/bin/env python3
"""
Erdos #19 n=15, ReductionToPack frente 5: lineas largas L<=6 cerradas.

TEOREMA (verificado por este script): todo espacio lineal completo en 15
puntos con a lo sumo 6 lineas de tamano >=3 es 15-coloreable (coloreo propio
de lineas con 15 colores: lineas que se cortan, colores distintos).
En particular t=5 y t=6 triples puros, y cualquier clase con linea >=4 pero
total de lineas largas <=6. NO cierra t=7..12, t>13, ni linea>=4 con >=7
lineas largas, ni ReductionToPack universal, ni n15/#19.

Certificado simetrico: etiquetar puntos con Z15; linea larga i recibe centro
c_i y su conjunto de etiquetas es invariante por x -> 2c_i-x; centros de
lineas largas que se cortan distintos; cada linea-par {x,y} recibe el punto
medio (x+y)/2 mod 15. Propio: par-par que se cortan en x tienen puntos
medios distintos; larga-par {x,y} con x en la larga, y fuera: punto medio
c_i implicaria y=2c_i-x dentro de la larga, contradiccion; larga-larga por
centros distintos.

Enumeracion de patrones (completitud): un espacio con n lineas largas queda
determinado salvo isomorfismo por (C,a): C = conjuntos S_p de lineas por cada
punto p en >=2 lineas largas (|S|>=2, dos a dos |S cap T|<=1 porque dos
lineas se cortan en <=1 punto), a_i = puntos privados de la linea i,
tamano_i = deg_i + a_i >= 3, puntos totales |C|+sum a_i <= 15. El script
enumera todas las colecciones etiquetadas C por inclusion/exclusion sobre
subconjuntos, las reduce a representantes iso (forma canonica bajo
permutaciones que ordenan grados; invariante completo), genera todos los
vectores a admisibles y los reduce por el estabilizador de C. Todo espacio
concreto es iso a un patron generado. Para cada patron, un solver C embebido
busca certificado simetrico; el verificador Python (independiente de la
busqueda) comprueba el certificado. Los patrones sin certificado simetrico
se colorean explicitamente por DSATUR y el coloreo completo se verifica
linea a linea (particion de pares + propio). La correccion del teorema no
depende de que el solver C acierte UNSAT: solo de la enumeracion y de la
verificacion de cada certificado/coloreo.

Extras verificados: (i) Fano t=7 no tiene certificado simetrico (solver C
exhaustivo) pero su espacio completo si es 15-coloreable (DSATUR): la ruta
simetrica muere antes de t=7 en general. (ii) Contraejemplos a atajos de
restriccion: partir un triple t=14->13, partir una linea de 4, y anadir un
triple t=12->13, con coloreos explicitos del espacio transformado que no se
restringen/extienden sin recolorear. No refutan reducciones con eleccion
cuidadosa del triple/coloreo o con recoloreo.
Requiere cc para el solver embebido.
"""
import itertools, subprocess, tempfile, os, random, sys, time, zlib
from collections import defaultdict

FAILS = []
def check(cond, msg):
    if not cond:
        FAILS.append(msg); print('FAIL', msg)

# ---------- enumeracion de patrones ----------
def gen_patterns(n):
    subs = [frozenset(s) for r in range(2, n+1) for s in itertools.combinations(range(n), r)]
    colls = []
    def rec(idx, chosen):
        if idx == len(subs):
            colls.append(tuple(chosen)); return
        rec(idx+1, chosen)
        s = subs[idx]
        if all(len(s & t) <= 1 for t in chosen):
            chosen.append(s); rec(idx+1, chosen); chosen.pop()
    rec(0, [])
    def mask(s):
        m = 0
        for i in s: m |= 1 << i
        return m
    perm_cache = {}
    def perms_for_deg(deg):
        key = tuple(deg)
        if key in perm_cache: return perm_cache[key]
        sorted_deg = sorted(deg)
        pos_by_deg = defaultdict(list); src_by_deg = defaultdict(list)
        for j, d in enumerate(sorted_deg): pos_by_deg[d].append(j)
        for i, d in enumerate(deg): src_by_deg[d].append(i)
        groups = [(src_by_deg[d], pos_by_deg[d]) for d in sorted(src_by_deg)]
        perms = []
        def gen(g, pi):
            if g == len(groups): perms.append(tuple(pi)); return
            src, pos = groups[g]
            for perm in itertools.permutations(pos):
                for i, j in zip(src, perm): pi[i] = j
                gen(g+1, pi)
        gen(0, [0]*n); perm_cache[key] = perms; return perms
    iso = {}
    for c in colls:
        deg = [sum(i in s for s in c) for i in range(n)]
        best = min(tuple(sorted(mask({pi[i] for i in s}) for s in c)) for pi in perms_for_deg(deg))
        iso.setdefault(best, c)
    patterns = []; seen = set()
    for c in iso.values():
        deg = [sum(i in s for s in c) for i in range(n)]
        lo = [max(0, 3-d) for d in deg]
        rem = 15 - len(c) - sum(lo)
        if rem < 0: continue
        cmasks = tuple(sorted(mask(s) for s in c))
        by_deg = defaultdict(list)
        for i, d in enumerate(deg): by_deg[d].append(i)
        cand = []
        def gen_cand(groups, g, pi):
            if g == len(groups): cand.append(tuple(pi)); return
            grp = groups[g]
            for perm in itertools.permutations(grp):
                for i, j in zip(grp, perm): pi[i] = j
                gen_cand(groups, g+1, pi)
        gen_cand(list(by_deg.values()), 0, [0]*n)
        stab = [pi for pi in cand if tuple(sorted(mask({pi[i] for i in s}) for s in c)) == cmasks]
        inv_stab = []
        for pi in stab:
            inv = [0]*n
            for i, j in enumerate(pi): inv[j] = i
            inv_stab.append(tuple(inv))
        def gen(i, left, cur):
            if i == n:
                a = tuple(lo[j] + cur[j] for j in range(n))
                can = min(tuple(a[inv[j]] for j in range(n)) for inv in inv_stab)
                key = (cmasks, can)
                if key not in seen:
                    seen.add(key); patterns.append((c, can))
                return
            for v in range(left+1):
                cur.append(v); gen(i+1, left-v, cur); cur.pop()
        gen(0, rem, [])
    return colls, iso, patterns

def pattern_points(coll, a):
    points = [frozenset(s) for s in coll]
    for i in range(len(a)):
        for _ in range(a[i]): points.append(frozenset({i}))
    return points

def verify_pattern(coll, a):
    n = len(a)
    check(all(len(s) >= 2 for s in coll), 'subset size>=2')
    check(all(len(s & t) <= 1 for s, t in itertools.combinations(coll, 2)), 'pairwise |S cap T|<=1')
    deg = [sum(i in s for s in coll) for i in range(n)]
    check(all(deg[i] + a[i] >= 3 for i in range(n)), 'line size>=3')
    check(len(coll) + sum(a) <= 15, 'total points<=15')
    check(all(x >= 0 for x in a), 'a>=0')

def verify_symmetric(coll, a, centres, labels):
    n = len(a); points = pattern_points(coll, a)
    check(len(labels) == len(points), 'labels count')
    check(len(set(labels)) == len(labels) and all(0 <= x < 15 for x in labels), 'labels distinct in Z15')
    check(len(centres) == n and all(0 <= c < 15 for c in centres), 'centres in Z15')
    line_labels = []
    for i in range(n):
        S = {labels[p] for p, Sp in enumerate(points) if i in Sp}
        line_labels.append(S)
        check(all((2*centres[i] - x) % 15 in S for x in S), f'reflection invariance line {i}')
    for i, j in itertools.combinations(range(n), 2):
        if line_labels[i] & line_labels[j]:
            check(centres[i] != centres[j], 'intersecting long lines distinct centres')

# ---------- coloreo explicito DSATUR + verificacion completa ----------
def build_lines(coll, a):
    n = len(a); points = pattern_points(coll, a); N = len(points)
    long_lines = [frozenset(p for p, S in enumerate(points) if i in S) for i in range(n)]
    covered = set()
    for L in long_lines:
        for p in itertools.combinations(sorted(L), 2): covered.add(p)
    lines = list(long_lines)
    for x, y in itertools.combinations(range(15), 2):
        if (x, y) not in covered: lines.append(frozenset({x, y}))
    return lines

def verify_colouring(lines, colour):
    check(len(lines) == len(colour), 'colouring length')
    check(all(0 <= c < 15 for c in colour), 'colours in 0..14')
    seen_pairs = []
    for L in lines: seen_pairs.extend(itertools.combinations(sorted(L), 2))
    check(sorted(seen_pairs) == list(itertools.combinations(range(15), 2)), 'lines partition all 105 pairs')
    for (l1, c1), (l2, c2) in itertools.combinations(zip(lines, colour), 2):
        if l1 & l2: check(c1 != c2, 'proper colouring')

def dsatur_colour(lines, seed=0, node_limit=200000):
    m = len(lines); adj = [set() for _ in range(m)]
    for i, j in itertools.combinations(range(m), 2):
        if lines[i] & lines[j]: adj[i].add(j); adj[j].add(i)
    colour = [-1]*m; rng = random.Random(seed); nodes = [0]
    sys.setrecursionlimit(10000)
    def rec(done):
        nodes[0] += 1
        if nodes[0] > node_limit: raise TimeoutError
        if done == m: return True
        best = -1; bestkey = None
        for i in range(m):
            if colour[i] >= 0: continue
            sat = len({colour[j] for j in adj[i] if colour[j] >= 0})
            key = (sat, len(adj[i]))
            if bestkey is None or key > bestkey: bestkey = key; best = i
        i = best; forb = {colour[j] for j in adj[i] if colour[j] >= 0}
        cand = [c for c in range(15) if c not in forb]; rng.shuffle(cand)
        for c in cand:
            colour[i] = c
            if rec(done+1): return True
            colour[i] = -1
        return False
    ok = rec(0)
    return colour if ok else None

# ---------- solver C embebido (solo busqueda; verificacion en Python) ----------
C_SOURCE = r'''
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int opt_c[16][600]; static int opt_m[16][600]; static int opt_n[16];
static int n,m; static int subsets[64]; static int avec[16];
static int points_sub[64]; static int npts;
static int line_points[16][64]; static int line_npts[16]; static int sizes[16];
static int deg_[16]; static int order_[16];
static int label_[64]; static int centres[16];
static int used_mask; static int line_mask[16]; static int intersect_mask[16];
static long nodes;
static int compatible(int i,int c,int mm){
    for(int j=0;j<n;j++) if(centres[j]==c && ((intersect_mask[i]>>j)&1)) return 0;
    if((mm & line_mask[i]) != line_mask[i]) return 0;
    if(mm & (used_mask & ~line_mask[i])) return 0;
    return 1;
}
static int forward_ok(int nextk){
    for(int kk=nextk;kk<n;kk++){
        int j=order_[kk]; int ok=0;
        for(int o=0;o<opt_n[sizes[j]];o++)
            if(compatible(j,opt_c[sizes[j]][o],opt_m[sizes[j]][o])){ ok=1; break; }
        if(!ok) return 0;
    }
    return 1;
}
static int rec(int k){
    nodes++;
    if(k==n) return 1;
    int i=order_[k];
    for(int o=0;o<opt_n[sizes[i]];o++){
        int c=opt_c[sizes[i]][o]; int mm=opt_m[sizes[i]][o];
        if(k==0 && c!=0) continue; /* translation symmetry */
        if(!compatible(i,c,mm)) continue;
        int remaining[15]; int nr=0;
        for(int v=0;v<15;v++) if(((mm>>v)&1) && !((used_mask>>v)&1)) remaining[nr++]=v;
        int unlab_inter[64]; int ni=0; int unlab_priv[64]; int np=0;
        for(int t=0;t<line_npts[i];t++){ int p=line_points[i][t];
            if(label_[p]<0){ if(__builtin_popcount(points_sub[p])>=2) unlab_inter[ni++]=p; else unlab_priv[np++]=p; } }
        int perm[64]; int stack_next[64]; int depth=0; stack_next[0]=0;
        while(depth>=0){
            if(depth==ni){
                int changed[64]; int nch=0; int inperm[15]={0};
                for(int t=0;t<ni;t++){ label_[unlab_inter[t]]=perm[t]; changed[nch++]=unlab_inter[t]; inperm[perm[t]]=1; }
                int rest[15]; int nrest=0;
                for(int t=0;t<nr;t++) if(!inperm[remaining[t]]) rest[nrest++]=remaining[t];
                for(int t=0;t<np;t++){ label_[unlab_priv[t]]=rest[t]; changed[nch++]=unlab_priv[t]; }
                int old_used=used_mask; int old_line[16]; memcpy(old_line,line_mask,sizeof(line_mask));
                used_mask|=mm;
                for(int t=0;t<nch;t++){ int p=changed[t];
                    for(int j=0;j<n;j++) if((points_sub[p]>>j)&1) line_mask[j]|=1<<label_[p]; }
                centres[i]=c;
                if(forward_ok(k+1) && rec(k+1)) return 1;
                centres[i]=-1; used_mask=old_used; memcpy(line_mask,old_line,sizeof(line_mask));
                for(int t=0;t<nch;t++) label_[changed[t]]=-1;
                depth--; continue;
            }
            if(stack_next[depth]>=nr){ depth--; continue; }
            int cand=remaining[stack_next[depth]++];
            int dup=0; for(int t=0;t<depth;t++) if(perm[t]==cand) dup=1;
            if(dup) continue;
            perm[depth]=cand; depth++; stack_next[depth]=0;
        }
    }
    return 0;
}
int main(){
    for(int s=3;s<16;s++){
        int cnt=0;
        for(int c=0;c<15;c++){
            int pair_masks[7];
            for(int a=1;a<8;a++) pair_masks[a-1]=(1<<((c+a)%15))|(1<<(((c-a)%15+15)%15));
            for(int sub=0;sub<(1<<7);sub++) if(__builtin_popcount(sub)==s/2){
                int mm=(s%2)?(1<<c):0;
                for(int a=0;a<7;a++) if((sub>>a)&1) mm|=pair_masks[a];
                if(__builtin_popcount(mm)==s){ opt_c[s][cnt]=c; opt_m[s][cnt]=mm; cnt++; }
            }
        }
        opt_n[s]=cnt;
    }
    while(scanf("%d %d",&n,&m)==2){
        for(int i=0;i<m;i++){ if(scanf("%d",&subsets[i])!=1) return 1; }
        for(int i=0;i<n;i++){ if(scanf("%d",&avec[i])!=1) return 1; }
        npts=0;
        for(int i=0;i<m;i++) points_sub[npts++]=subsets[i];
        for(int i=0;i<n;i++) for(int t=0;t<avec[i];t++) points_sub[npts++]=1<<i;
        for(int i=0;i<n;i++){ line_npts[i]=0; deg_[i]=0; intersect_mask[i]=0; centres[i]=-1; line_mask[i]=0; }
        for(int i=0;i<m;i++) for(int j=0;j<n;j++) if((subsets[i]>>j)&1){
            deg_[j]++;
            for(int k2=0;k2<n;k2++) if(k2!=j && ((subsets[i]>>k2)&1)) intersect_mask[j]|=1<<k2;
        }
        for(int i=0;i<n;i++){
            for(int p=0;p<npts;p++) if((points_sub[p]>>i)&1) line_points[i][line_npts[i]++]=p;
            sizes[i]=line_npts[i];
        }
        for(int i=0;i<n;i++) order_[i]=i;
        for(int i=0;i<n;i++) for(int j=i+1;j<n;j++){ int a=order_[i],b=order_[j];
            if(deg_[b]>deg_[a] || (deg_[b]==deg_[a] && sizes[b]>sizes[a])){ order_[i]=b; order_[j]=a; } }
        for(int p=0;p<npts;p++) label_[p]=-1;
        used_mask=0; nodes=0;
        int sat=(n==0)?1:rec(0);
        if(sat){
            printf("SAT");
            for(int i=0;i<n;i++) printf(" %d",centres[i]);
            printf(" |");
            for(int p=0;p<npts;p++) printf(" %d",label_[p]);
            printf(" nodes %ld\n",nodes);
        } else printf("UNSAT nodes %ld\n",nodes);
        fflush(stdout);
    }
    return 0;
}
'''

def compile_solver(tmp):
    src = os.path.join(tmp, 'symsolve.c'); exe = os.path.join(tmp, 'symsolve')
    open(src, 'w').write(C_SOURCE)
    subprocess.run(['cc', '-O2', '-o', exe, src], check=True, capture_output=True)
    return exe

def solve_patterns(exe, patterns, n):
    def mask(s):
        m = 0
        for i in s: m |= 1 << i
        return m
    inp = []
    for c, a in patterns:
        inp.append(f"{n} {len(c)} " + " ".join(str(mask(s)) for s in c) + " " + " ".join(map(str, a)))
    r = subprocess.run([exe], input="\n".join(inp).encode(), capture_output=True, timeout=3600)
    check(r.returncode == 0, 'solver rc=0')
    out = r.stdout.decode().strip().splitlines() if r.stdout.strip() else []
    check(len(out) == len(patterns), 'solver output count')
    return out

def main():
    t0 = time.time()
    with tempfile.TemporaryDirectory() as tmp:
        exe = compile_solver(tmp)
        total_patterns = total_sat = total_explicit = 0
        for n in range(0, 7):
            if n == 0:
                print('n=0 patterns=1 symmetric=1 explicit=0'); total_patterns += 1; total_sat += 1; continue
            colls, iso, patterns = gen_patterns(n)
            out = solve_patterns(exe, patterns, n)
            sat = explicit = 0
            for (coll, a), line in zip(patterns, out):
                verify_pattern(coll, a)
                if line.startswith('SAT'):
                    sat += 1
                    left, right = line.split('|')
                    centres = [int(x) for x in left.split()[1:]]
                    labels = [int(x) for x in right.split()[:-2]]
                    verify_symmetric(coll, a, centres, labels)
                else:
                    explicit += 1
                    lines = build_lines(coll, a)
                    colour = dsatur_colour(lines, seed=zlib.crc32(repr((n, sorted(tuple(sorted(s)) for s in coll), a)).encode()))
                    check(colour is not None, f'explicit colouring n={n} {coll} {a}')
                    if colour is not None: verify_colouring(lines, colour)
            print(f'n={n} labelled_coll={len(colls)} iso_coll={len(iso)} patterns={len(patterns)} symmetric={sat} explicit={explicit}', flush=True)
            total_patterns += len(patterns); total_sat += sat; total_explicit += explicit
        print(f'TOTAL L<=6 patterns={total_patterns} symmetric={total_sat} explicit={total_explicit}')

        # Fano t=7: sin certificado simetrico, pero coloreable
        fano_triples = [(0,1,3),(1,2,4),(2,3,5),(3,4,6),(4,5,0),(5,6,1),(6,0,2)]
        coll = [frozenset(i for i, t in enumerate(fano_triples) if p in t) for p in range(7)]
        out = solve_patterns(exe, [(tuple(coll), (0,)*7)], 7)
        print('Fano t=7 symmetric:', out[0])
        check(out[0].startswith('UNSAT'), 'Fano no symmetric certificate')
        lines = build_lines(coll, (0,)*7)
        colour = dsatur_colour(lines, seed=7)
        check(colour is not None, 'Fano explicit colouring exists')
        if colour is not None: verify_colouring(lines, colour)
        print(f'Fano complete space lines={len(lines)} explicit colouring verified')

    # ---- contraejemplos a atajos de restriccion ----
    base_ca = [(0,1),(1,4),(2,1),(3,4),(4,1),(5,3),(6,1),(7,3),(8,1),(9,4),(10,1),(11,4),(12,1)]
    base = [(c, frozenset({(c-a) % 15, c, (c+a) % 15})) for c, a in base_ca]
    covered = {}
    for c, t in base:
        for p in itertools.combinations(sorted(t), 2):
            check(frozenset(p) not in covered, 'base13 pair-linear')
            covered[frozenset(p)] = c
    pack_lines = [t for c, t in base] + [frozenset({x, y}) for x, y in itertools.combinations(range(15), 2)
                                         if frozenset({x, y}) not in covered]
    pack_colour_sym = [c for c, t in base] + [(8*(x+y)) % 15 for x, y in itertools.combinations(range(15), 2)
                                              if frozenset({x, y}) not in covered]
    check(len(pack_lines) == 79, 'pack lines=79')
    verify_colouring(pack_lines, pack_colour_sym)
    line_colour = dict(zip(pack_lines, pack_colour_sym))
    # partir triple t=14 -> 13: abc no-AP, pares descubiertos, todo color bloqueado
    abc = (0, 2, 6)
    check(all(frozenset(p) not in covered for p in itertools.combinations(abc, 2)), 'abc pairs uncovered')
    check(not any((2*m) % 15 == (sum(abc)-m) % 15 for m in abc), 'abc non-AP')
    blocked = {col for l, col in line_colour.items() if (l & set(abc)) and not l <= set(abc)}
    check(blocked == set(range(15)), 'abc blocked all 15 colours')
    print('shortcut split t=14->13: abc=(0,2,6) blocked colours', sorted(blocked))
    # partir linea de 4: quad pares descubiertos, todo color bloqueado
    quad = (0, 2, 4, 12)
    check(all(frozenset(p) not in covered for p in itertools.combinations(quad, 2)), 'quad pairs uncovered')
    blockedq = {col for l, col in line_colour.items() if (l & set(quad)) and not l <= set(quad)}
    check(blockedq == set(range(15)), 'quad blocked all 15 colours')
    print('shortcut split 4-line: quad=(0,2,4,12) blocked colours', sorted(blockedq))
    # anadir triple t=12 -> 13: coloreo explicito del pack que no se restringe
    pack_colour_explicit = [13,6,7,1,3,14,12,10,9,13,4,11,7,0,12,2,5,7,10,8,1,4,6,5,4,3,11,12,9,14,1,4,2,13,10,12,8,11,3,9,9,13,5,8,2,14,11,11,6,7,9,8,0,14,7,0,2,1,14,6,13,10,8,5,0,5,3,5,12,4,0,1,6,2,14,11,10,3,12]
    verify_colouring(pack_lines, pack_colour_explicit)
    lc = dict(zip(pack_lines, pack_colour_explicit))
    abc2 = frozenset({0, 1, 14})
    check(abc2 in lc, 'abc2 is pack triple')
    avail = []
    for p in itertools.combinations(sorted(abc2), 2):
        pf = frozenset(p)
        forb = {col for l, col in lc.items() if l != abc2 and (l & pf)}
        avail.append(sorted(set(range(15)) - forb))
    check(avail == [[13], [13], [8, 13]], f'add-triple avail lists {avail}')
    print('shortcut add t=12->13: abc=(0,1,14) avail pair colours', avail, 'no SDR (first two both {13})')

    print(f'elapsed {time.time()-t0:.1f}s FAILS {len(FAILS)}')
    if FAILS:
        print('FAILURES:', FAILS[:20]); sys.exit(1)
    print('PASS L<=6 closed; Fano symmetric UNSAT + colourable; 3 shortcut counterexamples')

if __name__ == '__main__':
    main()
