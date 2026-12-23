# Fuentes Lean: r=2, h=1, k=0

Proyecto autónomo con el cierre de importaciones de `EFLF3.WeakCut.H1GapFinal`: 467 módulos Lean, datos de los bancos A y W y del cruce, manifiesto, toolchain, receta y verificador. No incluye binarios `.olean`.

Cubre las celdas 4 a 6 de `R2Gap.all` en numeración humana (índices 3, 4 y 5 en Lean): A común, W común y disjunta. Las tres corresponden a un corte dado. No afirma que exista tal corte ni cierra las demás celdas de r=2 o el problema #19.

- [ZIP de fuentes exactas](h1-k0-lean-kernel-sources.zip), SHA-256: `47bbda12c59452f2001cb792ad642253d34ed230305cffdda3f0d26f0d951133`.
- [Recibo de axiomas](h1-k0-final-axioms.txt), SHA-256: `fb28723019012c726b8f7a5f8f144b3cf88d44797baa27aeb1f3feb15449c653`.
- Pin del árbol de índices: [`4d2f98b1518f2c7aabf0a23d74fa5793b7fcb388`](https://github.com/nicogarrr/erdos-19-efl-n15/commit/4d2f98b1518f2c7aabf0a23d74fa5793b7fcb388). Las fuentes transitivas necesarias están en el ZIP.

Compilación independiente PASS en un segundo entorno el 23-dic-2026, con Lean 4.37.1. El recibo final contiene solo `propext`, `Classical.choice` y `Quot.sound`. Para reproducir, extrae el ZIP, ejecuta `sha256sum -c SHA256SUMS` y sigue la receta del README interno.
