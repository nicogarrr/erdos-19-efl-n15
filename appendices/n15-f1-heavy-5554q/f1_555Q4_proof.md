# Un quinteto: perfiles (5,5,5,4,Q), Q=2,3

**Proposición.** Un espacio lineal sobre 15 puntos con único quinteto `A`, demás líneas de tamaño a lo sumo cuatro y perfil de alzadas `(5,5,5,4,Q)` para `Q=2,3` tiene una coloración propia con 15 colores. No se restringen las largas puras.

Se usan la misma representación, el mismo algoritmo y los mismos automorfismos de `f1_55544_proof.md`. Las tres filas de cinco no tienen pares genuinos. La fila de cuatro tiene a lo sumo dos; la de Q tiene a lo sumo `10−2Q`. Para cada variante, se exige la distinción de los colores de las alzadas dentro de cada fila. Es suficiente encontrar en cada fila activa un matching de las selecciones libres, evitando sus colores de alzada, y que esos dos matchings no repitan una selección en una misma privada. Se descartan todas las demás selecciones y se colorea el ancla con el decimoquinto color.

La criba primero prueba el matching individual en la fila Q y la resistencia de la fila de cuatro a la retirada de a lo sumo una selección por privada. Si pasa, se elige para la fila Q y luego para la fila de cuatro. El criterio para la resistencia es el de `f1_55544_proof.md`. Si no pasa en ningún testigo, se intenta la comprobación exacta con cada variante individualmente asignable. Se prueban todas las selecciones legales, usando cada vez la posición genuina aún libre con menos opciones. Se eliminan de sus opciones las selecciones no libres, los colores de alzada de la fila, los colores ya usados en esa fila y los colores ya seleccionados para esa privada por la otra fila. Una hoja exitosa satisface las condiciones de la construcción. Esta rama no presupone resistencia para la fila Q. Se usan los mismos representantes del par inicial y del tercer grupo. No se ordenan las dos filas restantes entre sí, ya que son de distinto tamaño.

Se añaden 3.729 variantes verificadas y luego 32 variantes verificadas para la única instancia residual (núcleo 212). El replay no depende del modo en que se eligieron estas variantes.

## Replay

Con el banco `h44-v2.txt` de `f1_55544_proof.md`:

```
python f1_verify_555Q4_extra_v1.py < h44-v2.txt > hQ4-v1.txt
python f1_verify_555Q4_extra_v2.py < hQ4-v1.txt > hQ4-v2.txt
g++ -O3 -std=c++17 f1_555Q4.cpp -o f1_555Q4
./f1_555Q4 2 < hQ4-v2.txt
./f1_555Q4 3 < hQ4-v2.txt
```

Pasan los 4.919 núcleos por tamaño con cero fallos. Los contadores se refieren al par inicial; no son un recuento de espacios no isomorfos.
