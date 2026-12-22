#!/usr/bin/env python3
"""Tests del verificador: casos positivos pequenos y negativos (debe rechazar)."""
import copy
import itertools
import math
import os
import tempfile

import checker

# Packing de ejemplo l=7 soporte 13 (primer representante generado, a mano
# verificado par-disjunto en el propio test).
EXAMPLE = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (0, 7, 8),
           (0, 9, 10), (0, 11, 12), (1, 3, 5)]


def write_reps(path, reps):
    with open(path, "w") as f:
        for idx, (triples, colors) in enumerate(reps):
            aut = checker.automorphism_size(triples)
            orbit = math.factorial(13) // aut
            covered = set()
            for t in triples:
                for a, b in itertools.combinations(sorted(t), 2):
                    covered.add((a, b))
            nlines = len(triples) + sum(
                1 for i in range(15) for j in range(i + 1, 15)
                if (i, j) not in covered)
            f.write(f"rep {idx} aut {aut} orbit {orbit} lines {nlines} nodes 0\n")
            for t in triples:
                f.write(f"T {t[0]} {t[1]} {t[2]}\n")
            f.write("colors " + " ".join(map(str, colors)) + "\n")


def greedy_colors(triples):
    covered = set()
    for t in triples:
        for a, b in itertools.combinations(sorted(t), 2):
            covered.add((a, b))
    lines = [tuple(t) for t in triples]
    for i in range(15):
        for j in range(i + 1, 15):
            if (i, j) not in covered:
                lines.append((i, j))
    colors = [-1] * len(lines)
    adj = [[m for m in range(len(lines))
            if m != k and set(lines[m]) & set(lines[k])]
           for k in range(len(lines))]
    def solve():
        best, best_mask = -1, 0
        for k in range(len(lines)):
            if colors[k] < 0:
                mask = 0
                for m in adj[k]:
                    if colors[m] >= 0:
                        mask |= 1 << colors[m]
                if best < 0 or bin(mask).count("1") > bin(best_mask).count("1"):
                    best, best_mask = k, mask
        if best < 0:
            return True
        for c in range(15):
            if not best_mask >> c & 1:
                colors[best] = c
                if solve():
                    return True
                colors[best] = -1
        return False
    assert solve(), "ejemplo sin coloreo"
    return colors


def expect_reject(reps, label):
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "reps_l7.txt")
        write_reps(path, reps)
        try:
            checker.check_file(path, 7)
        except AssertionError:
            print(f"rechaza OK: {label}")
            return
    raise SystemExit(f"FALLO: no rechazo {label}")


def main():
    # ejemplo valido: par-disjunto y soporte completo
    pairs = [p for t in EXAMPLE
             for p in itertools.combinations(sorted(t), 2)]
    assert len(pairs) == len(set(pairs)) == 21
    assert set().union(*[set(t) for t in EXAMPLE]) == set(range(13))
    colors = greedy_colors(EXAMPLE)
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "reps_l7.txt")
        write_reps(path, [(EXAMPLE, colors)])
        n, labeled = checker.check_file(path, 7)
        assert n == 1 and labeled > 0
    print("positivo OK: ejemplo l=7")

    # isomorfo permutando puntos: misma forma canonica
    perm = [12, 5, 3, 11, 0, 7, 1, 9, 2, 10, 4, 8, 6]
    iso = [tuple(sorted(perm[v] for v in t)) for t in EXAMPLE]
    assert checker.canonical(iso) == checker.canonical(EXAMPLE)
    print("positivo OK: canonica invariante por isomorfismo")

    # negativos
    bad_color = list(colors)
    bad_color[1] = bad_color[0]  # dos ternas que se cortan en 0
    expect_reject([(EXAMPLE, bad_color)], "color repetido en lineas secantes")

    dup = copy.deepcopy(EXAMPLE)
    dup[6] = (1, 3, 4)  # par (3,4) ya en la segunda terna
    expect_reject([(dup, greedy_colors(dup))], "par repetido")

    expect_reject([(EXAMPLE, colors), (iso, greedy_colors(iso))],
                  "representante isomorfo duplicado")

    sin_soporte = copy.deepcopy(EXAMPLE)
    sin_soporte[5] = (0, 11, 11 - 11 + 1)  # (0,11,1): par (0,1) repetido
    expect_reject([(sin_soporte, greedy_colors(sin_soporte))],
                  "soporte/par invalido")
    print("TODOS LOS TESTS OK")


if __name__ == "__main__":
    main()
