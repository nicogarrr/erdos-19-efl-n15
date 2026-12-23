# Un quinteto: dos filas dobles y hasta una fila solitaria

**Proposición.** Sea un espacio lineal de 15 puntos con un único quinteto `A` y demás líneas de tamaño a lo sumo cuatro. Si dos puntos de `A` están cada uno en exactamente dos largas aparte de `A`, y las demás filas están vacías o una sola de ellas tiene exactamente una larga, el espacio tiene una coloración propia con 15 colores. No hay restricciones sobre las largas disjuntas de `A`.

## Construcción

Se usa la representación y el catálogo de exteriores certificados en las pruebas anteriores: proyecta sobre `X=V\A`, conserva las proyecciones de rango al menos dos y marca las proyecciones de las largas que incidían con `A`. Cada fila doble tiene dos marcas disjuntas en `X`. Las cuatro marcas de las dos filas son distintas, pero se admiten intersecciones entre marcas de filas distintas. Una marca solitaria, cuando existe, es cualquier otra línea exterior elegible (rango 2 o 3).

El auditor reutiliza las 78.628 variantes comprobadas de los 4.919 núcleos. Una variante tiene una coloración de las líneas proyectadas con 14 colores y un grafo bipartito `G` de selecciones (columnas privadas `X` y colores libres), que tiene cinco aristas por privada y a lo sumo cuatro por color. Por König, sus aristas se pueden partir en cinco matchings que saturan `X`. El código prueba distintas factorizaciones, verificando directamente que cada una asigne una arista presente por columna y por factor, que no repita aristas y que cada factor use cada color a lo sumo una vez. El método determinista para probar factorizaciones no necesita ser exhaustivo: se comprueban exhaustivamente los grupos de alzadas, y basta encontrar una factorización testigo para cada caso.

Para un conjunto de marcas `M` de una fila, sea `U` el conjunto de privadas fuera de todas sus marcas. Un factor es admisible para esa fila si los colores proyectados de `M` son distintos entre sí y el factor no asigna ninguno de esos colores a ninguna privada de `U`. Para una fila vacía todo factor es admisible. Si se pueden asignar factores distintos a las filas con marcas, completa la asignación arbitrariamente a las filas vacías. En cada fila se mantiene el color proyectado de sus alzadas, y para cada privada de `U` se usa el color de su arista en el factor. Las incidencias del factor en privadas absorbidas se omiten. Como los factores son disjuntos y los colores seleccionados no aparecen en la coloración exterior en su privada, no hay conflictos al cruzar filas en una privada ni con líneas exteriores coloreadas. La condición de admisibilidad garantiza que tampoco los hay en un punto de `A`. El quinteto recibe un decimoquinto color reservado.

## Exhaustividad del replay

Para cada núcleo, el código enumera todos los grupos de dos marcas disjuntas y todos los pares no ordenados de tales grupos que no repiten marcas. No importa el orden de las filas, pues el quinteto es simétrico. Para cada par se comienza con la obligación de hallar un testigo para el caso sin solitaria y un testigo, posiblemente diferente, para cada marca solitaria que no sea una de las cuatro ya usadas. En cada factorización se comprueba cada elección de dos factores distintos admisibles para las filas dobles. Tal elección satisface el caso sin solitaria; también satisface, uno a uno, los casos de todas las marcas solitarias admisibles en al menos uno de los tres factores restantes. Un bit por obligación registra exactamente las que faltan. El replay final no tiene obligaciones pendientes.

Usa `f1_at_most_one_heavy.py` y los datos citados por ese auditor para preparar la entrada. En el mismo directorio:

```
python f1_at_most_one_heavy.py > certified.txt
g++ -O3 -Wall -Wextra -std=c++17 f1_two_by_two_one_single.cpp -o two-by-two
./two-by-two < certified.txt
```

Resultado: 4.919 núcleos, 64.639.649 pares no ordenados de grupos dobles, `BAD_CORES 0 LEFT 0`. No es un recuento de espacios no isomorfos de orden 15. Esta prueba no cubre más de una fila solitaria ni perfiles con otra fila multialzada.
