# F2 secante, Q=5, z=1, T=0..2

Parte secante de tres perfiles v31. Exactamente dos quintetos de intersección x, cinco cuádruples, T ternas, y un punto y fuera de largas. La otra orientación ya figura en el paquete Q5 disjunto firmado. No extender a T>=3 con este ZIP.

Reducción: A,B tienen cuatro privadas cada uno, U cinco exteriores activos. Una cuádruple es ABUU, tres U soportados en A/B/x, o cuatro U puros. Se eligen sus proyecciones por las 120 permutaciones de U y se asignan privadas por primera aparición; se descartan únicamente colisiones de pares. Toda terna es un triple que sólo usa pares libres, excluido y. Se recogen todos los conjuntos de T ternas compatibles por pares, usando que cada no transversal gasta por lo menos un par U. Hay 31 proyecciones, 248 asignaciones de cuádruples, y 248/7.497/91.586 firmas con testigos para T=0/1/2. Ni la proyección ni el levantamiento quitan duplicados de estabilizadores posteriores.

El constructor ya auditado colorea las largas, la estrella y por Hall y los pares que quedan, eligiendo la menor lista. El verificador reconstruye el dominio con código separado, exige igualdad exacta de las firmas y valida los 105 pares y los colores de cada testigo. Replays con Python estándar, sin -O:

```
sha256sum -c SHA256SUMS
for t in 0 1 2; do python3 verify-q6-z1-neighbours.py 5 q5-t$t.gz $t; done
```
