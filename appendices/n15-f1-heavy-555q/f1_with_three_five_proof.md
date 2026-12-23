# Un quinteto: tres filas de cinco y una cuarta pesada

**Proposición.** En un espacio lineal de 15 puntos con un único quinteto `A` y todas las demás líneas de tamaño a lo sumo cuatro, supón que exactamente cuatro filas son pesadas y tienen tamaños `(5,5,5,Q)` con `2≤Q≤5`. Entonces el espacio admite una coloración propia con 15 colores. Se permite una solitaria en la fila restante y las largas puras son arbitrarias.

Las tres filas de cinco cubren todas las privadas con sus proyecciones y no tienen pares genuinos. Para una variante del núcleo exterior, exige colores distintos dentro de cada fila pesada. Elige un matching de colores de selección para las privadas genuinas `U` de la cuarta fila, evitando todos los colores de sus alzadas; `|U|≤6`. Retira ese matching de `G` y llama `D` al remanente. Queda grado cuatro en `U`, cinco en las otras privadas, y a lo sumo cuatro en los colores.

Para conservar una arista por privada y evitar cualquier color `c` que se solicite para una solitaria basta que todo conjunto no vacío `T` de privadas tenga al menos `|T|+1` colores vecinos en `D`. Así, después de excluir `c`, Hall obtiene una arista por privada con colores distintos. Si no hay solitaria el mismo matching es suficiente. Se descartan las demás incidencias en las posiciones absorbidas. Había cinco seleccionadas por privada, y retiramos cuatro en total incluyendo la única posible incidencia genuina de la cuarta fila. Queda 1 factor para la fila de la solitaria (o vacía). Se descarta allí también el par ficticio debajo de la solitaria, si existe. Se reinstalan las marcas con su color proyectado y el ancla recibe el decimoquinto color.

Para `|T|≤3` hay al menos cuatro colores vecinos, pues cada privada tiene grado al menos cuatro. Si `T` contiene alguna privada fuera de `U`, hay al menos `4|T|+1` incidencias y cada color cubre como máximo cuatro, así que hay al menos `|T|+1` colores. Por tanto solo hay que examinar los subconjuntos `T⊆U` de tamaño 4, 5 o 6, comprobando su vecindario después de la retirada del matching real. Esto funciona simultáneamente para todas las posibles marcas solitarias sin enumerarlas. Ninguna condición del criterio depende de cuáles sean los colores de las filas completamente absorbidas, salvo su propia condición de distinción de colores dentro de cada fila.

## Auditoría de los grupos

El auditor enumera todo par inicial no ordenado de grupos de cinco que no repita marcas. Lo reduce por los automorfismos exteriores certificados. Luego considera todo tercer grupo de cinco disjunto como conjunto de marcas del par y todo grupo final de tamaño `Q` compatible. De nuevo es suficiente tratar representantes del tercer grupo bajo automorfismos que estabilizan el par inicial como conjunto. Se obtienen algunos estabilizadores explícitos durante la búsqueda de la órbita del par: si `t_x` y `t_y` transportan el representante a `x` y `y`, y un generador `g` envía `x` a `y`, entonces `t_y⁻¹ g t_x` fija el par representante. Se comprueba su acción sobre las líneas y sobre el par. No se necesita el grupo completo: cubrir todos los representantes de las permutaciones suministradas, o de cualquier subconjunto de estos estabilizadores derivados, basta. Para `Q=5`, los dos últimos grupos son intercambiables. Se elige el representante mínimo entre las órbitas de ambos grupos bajo los estabilizadores suministrados; en esa imagen el otro grupo no tiene índice menor, y el auditor solo descarta esos otros índices menores.

Cada variante marca qué grupos de cinco tienen colores distintos y cuáles grupos finales satisfacen el criterio de Hall. Para cada perfil legal exige que una misma variante pase las cuatro condiciones. No presupone que el banco sea cerrado bajo las permutaciones. La propiedad se transporta desde un testigo, no desde un índice del banco. Se añaden 6.426 y 5.863 variantes verificadas al banco anterior; su búsqueda no forma parte del replay.

## Replay

Con `tf3.txt` generado y verificado según `f1_with_two_five_proof.md`:

```
python f1_verify_with_three_five_extra_v1.py < tf3.txt > th1.txt
python f1_verify_with_three_five_extra_v2.py < th1.txt > th2.txt
g++ -O3 -std=c++17 f1_with_three_five.cpp -o with-three-five
./with-three-five 2 < th2.txt
./with-three-five 3 < th2.txt
./with-three-five 4 < th2.txt
./with-three-five 5 < th2.txt
```

Los cuatro replays pasan los 4.919 núcleos. Los contadores de pares y representantes corresponden solo a los dos grupos iniciales, cada uno con todos los terceros y cuartos legales según la reducción. Para `Q=5` se omiten los núcleos con menos de veinte proyecciones elegibles, lo que explica el número de pares iniciales ligeramente menor que para los otros tamaños. No es un recuento de espacios no isomorfos.
