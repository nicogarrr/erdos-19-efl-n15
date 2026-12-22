#!/usr/bin/env python3
"""Verificador independiente (Python) de reps_l<L>.txt producidos por audit_l7.cpp.

Comprueba, sin reutilizar codigo del productor:
- cada representante: L ternas par-disjuntas sobre 0..12, soporte completo 13;
- representantes dos a dos no isomorfos: forma canonica propia (multiconjunto
  de patrones de punto minimizado sobre permutaciones de ternas que preservan
  el tipo de terna, ternas ordenadas por tipo) distinta para cada uno;
- |Aut| recalculado (permutaciones de ternas del mismo tipo que preservan el
  conteo de patrones, por factoriales de clases de patron) y
  orbit * |Aut| == 13!;
- testigo de coloreo: lineas = ternas + pares no cubiertos sobre 15 puntos
  (13 del nucleo + 2 exteriores), 15 colores, y en cada punto las lineas que
  pasan por el tienen colores distintos.
Imprime conteos y la suma etiquetada S13. Sale !=0 ante cualquier fallo.
"""
import itertools
import math
import sys
from collections import Counter


def patterns(triples):
    pat = [0] * 13
    for i, t in enumerate(triples):
        for v in t:
            pat[v] |= 1 << i
    return pat


def line_types(triples):
    deg = [0] * 13
    for t in triples:
        for v in t:
            deg[v] += 1
    types = []
    for i, t in enumerate(triples):
        priv = sum(1 for v in t if deg[v] == 1)
        s = sum(deg[v] for v in t)
        inter = sum(1 for k, u in enumerate(triples)
                    if k != i and set(t) & set(u))
        types.append((priv, s, inter))
    return types


def type_groups(triples):
    """Grupos de indices de terna con igual tipo, en orden de tipo."""
    types = line_types(triples)
    order = sorted(range(len(triples)), key=lambda i: types[i])
    groups = []
    for i in order:
        if groups and types[groups[-1][0]] == types[i]:
            groups[-1].append(i)
        else:
            groups.append([i])
    return order, groups


def canonical(triples):
    pat = patterns(triples)
    order, groups = type_groups(triples)
    rank = {old: r for r, old in enumerate(order)}
    # patrones reetiquetados por rango de tipo
    pat2 = []
    for p in pat:
        q = 0
        for i in range(len(triples)):
            if p >> i & 1:
                q |= 1 << rank[i]
        pat2.append(q)
    # grupos en terminos de rangos
    rgroups = [sorted(rank[i] for i in g) for g in groups]
    best = None
    for combo in itertools.product(
            *[itertools.permutations(g) for g in rgroups]):
        perm = [0] * len(triples)
        for g, pos in zip(rgroups, combo):
            for old, new in zip(g, pos):
                perm[old] = new
        table = [0] * (1 << len(triples))
        for m in range(1 << len(triples)):
            nm = 0
            for i in range(len(triples)):
                if m >> i & 1:
                    nm |= 1 << perm[i]
            table[m] = nm
        key = tuple(sorted(table[p] for p in pat2))
        if best is None or key < best:
            best = key
    return best


def automorphism_size(triples):
    pat = patterns(triples)
    cnt = Counter(pat)
    _, groups = type_groups(triples)
    line_perms = 0
    for combo in itertools.product(
            *[itertools.permutations(g) for g in groups]):
        perm = [0] * len(triples)
        for g, pos in zip(groups, combo):
            for old, new in zip(g, pos):
                perm[old] = new
        ok = True
        for m, c in cnt.items():
            nm = 0
            for i in range(len(triples)):
                if m >> i & 1:
                    nm |= 1 << perm[i]
            if cnt.get(nm, 0) != c:
                ok = False
                break
        line_perms += ok
    aut = line_perms
    for c in cnt.values():
        aut *= math.factorial(c)
    return aut


def check_file(path, L):
    reps = []
    cur = None
    with open(path) as f:
        for line in f:
            parts = line.split()
            if not parts:
                continue
            if parts[0] == "rep":
                cur = {"aut": int(parts[3]), "orbit": int(parts[5]),
                       "lines": int(parts[7]), "triples": [], "colors": None}
                reps.append(cur)
            elif parts[0] == "T":
                cur["triples"].append(tuple(int(x) for x in parts[1:4]))
            elif parts[0] == "colors":
                cur["colors"] = [int(x) for x in parts[1:]]
    seen = set()
    labeled = 0
    for idx, r in enumerate(reps):
        tr = r["triples"]
        assert len(tr) == L, (idx, "numero de ternas")
        pairs = set()
        support = set()
        for t in tr:
            assert len(set(t)) == 3 and all(0 <= v < 13 for v in t), (idx, t)
            support.update(t)
            for a, b in itertools.combinations(sorted(t), 2):
                assert (a, b) not in pairs, (idx, "par repetido", a, b)
                pairs.add((a, b))
        assert support == set(range(13)), (idx, "soporte")
        key = canonical(tr)
        assert key not in seen, (idx, "representante isomorfo a otro")
        seen.add(key)
        aut = automorphism_size(tr)
        assert aut == r["aut"], (idx, "aut", aut, r["aut"])
        assert r["orbit"] * aut == math.factorial(13), (idx, "orbita")
        labeled += r["orbit"]
        # espacio completo 15 puntos
        covered = set(pairs)
        lines = [tuple(t) for t in tr]
        for i in range(15):
            for j in range(i + 1, 15):
                if (i, j) not in covered:
                    lines.append((i, j))
        assert len(lines) == r["lines"], (idx, "lineas")
        assert r["colors"] is not None and len(r["colors"]) == len(lines)
        assert all(0 <= c < 15 for c in r["colors"]), (idx, "rango color")
        for p in range(15):
            cols = [r["colors"][k] for k, ln in enumerate(lines) if p in ln]
            assert len(cols) == len(set(cols)), (idx, "conflicto en punto", p)
    print(f"{path}: {len(reps)} representantes OK, "
          f"suma etiquetada S13 = {labeled}")
    return len(reps), labeled


if __name__ == "__main__":
    total = 0
    for arg in sys.argv[1:]:
        L = int(arg.rsplit("_l", 1)[1].split(".")[0])
        n, _ = check_file(arg, L)
        total += n
    print(f"TOTAL OK: {total} representantes verificados")
