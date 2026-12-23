# Un quinteto: cuatro pesadas (5,5,Q,4), Q=2,3, y hasta una solitaria

**Proposición.** En un espacio lineal de 15 puntos con único quinteto `A`, demás líneas de tamaño a lo sumo cuatro, exactamente cuatro filas pesadas `(5,5,Q,4)` para `Q=2,3` y una quinta fila de tamaño 0 o 1, el conjunto de líneas se colorea propiamente con 15 colores. Se permiten largas puras arbitrarias.

Las dos filas de cinco carecen de pares genuinos. Fija una variante que distinga las marcas de cada fila y busca dos matchings genuinos compatibles para las filas de tamaños `Q` y `4`, evitando en cada una los colores de sus marcas y sin repetir selecciones `(privada, color)` entre filas. Sean `U,V` sus conjuntos de privadas genuinas, con tamaños a lo sumo `10−2Q` y 2. Tras retirar estos matchings, basta Hall estricto en el grafo residual `D`: `|N_D(T)|≥|T|+1` para todo `T` no vacío. Entonces, al excluir el color de la solitaria o cualquier color si no la hay, queda un matching para la última fila. Se descartan selecciones no usadas y el eventual par ficticio debajo de la solitaria, se colorean las marcas como las proyecciones y se asigna el color 15 al ancla.

Cada privada conserva al menos tres opciones, así que basta comprobar `t=|T|≥3`. En el grafo inicial `G` hay `5t` incidencias en `T`. Sea `M_T` la suma de las `t` mayores contribuciones de color en `T` antes de borrar, contando ceros si hace falta. Si un corte falla, sus incidencias restantes usan a lo sumo `t` colores y por tanto no pueden exceder `M_T`. Así, es necesario que `ρ(T)≥5t−M_T`, donde `ρ(T)=|T∩U|+|T∩V|` cuenta exactamente las retiradas. Este umbral es verificable antes de elegir los matchings. Solo se registran cortes cuyo umbral no excede `min(t,10−2Q)+min(t,2)`. Si no se registra ninguno, basta buscar dos matchings compatibles. Para acelerar esa búsqueda se combina la asignabilidad en la fila Q con la resistencia a perder una opción por privada en la fila de cuatro (criterio de `f1_5544_proof.md`). Si la criba no encuentra un testigo, se enumeran las selecciones genuinas de ambas filas; en las hojas se revisa el vecindario efectivo únicamente en los cortes registrados cuyo umbral no excede `ρ(T)`.

El par inicial no ordenado de las dos filas de cinco se reduce con los automorfismos exteriores certificados. En cada representante se prueban todos los dos grupos restantes compatibles: no se repiten marcas y las privadas son disjuntas dentro de cada fila. Los tamaños Q y 4 no son intercambiables y se preservan en la enumeración. Se exige la misma variante para todo el perfil. La solitaria no se enumera porque Hall estricto cubre cualquier color que pueda solicitar.

## Replay

Con `bank-5544.txt` del apéndice autocontenido de 5544 (SHA-256 `3bcd9e1ddcfef5cb82b21d15caf422a9e0de41de2d127291b80dbc7365e135c6`) y las simetrías del mismo apéndice:

```
python3 f1_verify_55Q4_extra_v1.py < bank-5544.txt > bank-55Q4-v1.txt
python3 f1_verify_55Q4_extra_v2.py < bank-55Q4-v1.txt > bank-55Q4-v2.txt
g++ -O3 -Wall -Wextra -std=c++17 f1_55Q4.cpp -o f1-55Q4
./f1-55Q4 2 < bank-55Q4-v2.txt
./f1-55Q4 3 < bank-55Q4-v2.txt
```

Se verifican 4.071 y 1.320 nuevas variantes, sin depender de cómo se encontraron. Ambos replays terminan con 4.919 núcleos, 961.314 pares iniciales, 86.559 representantes y cero fallos. Los pares no son un censo de espacios no isomorfos.
