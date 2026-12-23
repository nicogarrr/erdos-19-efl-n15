# Un quinteto: cuatro pesadas (5,5,2,2) y hasta una solitaria

**Proposición.** Un espacio lineal de 15 puntos con único quinteto `A`, todas las demás líneas de tamaño a lo sumo cuatro y exactamente cuatro filas pesadas `(5,5,2,2)`, con o sin una solitaria, admite 15 colores. No se restringen las largas puras.

Se usa el mismo criterio y el mismo auditor de `f1_5523_proof.md`. Las dos filas de cinco no tienen pares genuinos. Las otras dos tienen conjuntos genuinos `U,V` de tamaño a lo sumo seis cada uno. Las dos filas activas son intercambiables, de modo que se prueban sus grupos en orden, conservando todas las elecciones legales. Se exige que una misma variante distinga los colores de marcas en las cuatro filas y dé dos matchings genuinos compatibles, con Hall estricto en la selección residual para poder excluir el eventual color de solitaria. Se descartan las demás selecciones y los pares ficticios y se asigna el color 15 al quinteto.

En esta banda, el máximo número de retiradas de un corte de `t` privadas es `2 min(t,6)` antes de fijar grupos, y después de fijarlos es `|T∩U|+|T∩V|`. Así se omiten los cortes automáticos y luego se prueban los demás en las hojas de la búsqueda exacta; si un corte falla en una retirada parcial, no puede volverse a cumplir al retirar más incidencias. La criba de resistencia en las listas se aplica a las filas de genuinos de tamaño hasta seis, por el mismo empaquetamiento de soportes. La selección residual satisface Hall estricto para cualquier color de la solitaria, sin enumerar posibles solitarias.

## Replay

Con el banco `bank-5523.txt` de `f1_5523_proof.md` y las simetrías verificadas:

```
python3 f1_verify_5522_extra_v1.py < bank-5523.txt > bank-5522-v1.txt
python3 f1_verify_5522_extra_v2.py < bank-5522-v1.txt > bank-5522-v2.txt
g++ -O3 -Wall -Wextra -std=c++17 f1_5522.cpp -o f1-5522
./f1-5522 2 350 0 f1_exterior_automorphisms.txt 2 < bank-5522-v2.txt
./f1-5522 2 1400 350 f1_exterior_automorphisms.txt 2 < bank-5522-v2.txt
./f1-5522 2 4919 1400 f1_exterior_automorphisms.txt 2 < bank-5522-v2.txt
```

Se agregan 16 y 32 variantes comprobadas independientemente. Las 32 últimas afectan al único núcleo pendiente (676), dentro del tramo central, repetido con el banco final. Los otros tramos tienen exactamente el mismo banco que antes. En total: 4.919 núcleos, 961.314 pares iniciales, 86.559 representantes y cero fallos. Los pares son los grupos iniciales de cinco, no un recuento de espacios no isomorfos. Los rangos son de base cero con extremo derecho excluido.
