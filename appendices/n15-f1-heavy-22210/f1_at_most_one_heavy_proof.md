# Un quinteto, como máximo una fila con dos o más alzadas

**Proposición.** En un espacio lineal sobre 15 puntos con un único quinteto `A` y todas las demás líneas de tamaño a lo sumo cuatro, supón que a lo sumo un punto de `A` pertenece a dos o más largas aparte de `A`. Entonces hay una coloración propia con 15 colores. Las largas puras son arbitrarias. El alcance incluye una fila con hasta cinco alzadas y hasta cuatro filas con una sola alzada cada una. No afirma nada sobre dos filas con al menos dos alzadas cada una.

Usamos la proyección sobre las diez privadas `X` de `f1_separate_rows_proof.md`. Cada núcleo exterior `H` está en una de las 4.919 clases certificadas, y para él se dispone de 15–30 variantes. Una variante da un coloreado de `H` con 14 no-anclas y un grafo bipartito de selecciones `G` sobre `X` y colores disponibles, con grado exactamente cinco en cada privada y a lo sumo cuatro en cada color. La prueba de filas distintas ya cubre cero multialzadas y certifica la propiedad de separar todo conjunto de hasta cinco líneas elegibles (proyecciones de rango 2/3). Ahora consideremos la fila con al menos dos alzadas. Sus marcas `M` son disjuntas en `X`. Sea `B` el conjunto de privadas cubiertas por `M` y `U=X\B`. Las marcas de las filas restantes constituyen otro conjunto `S`, de tamaño a lo sumo cuatro, de líneas elegibles distintas y fuera de `M`. Las líneas de `S` no tienen por qué ser disjuntas en `X` porque están en filas distintas. Escribimos `d_c` para el grado del color `c` en `G` y `m_c` para su multiplicidad entre los colores de `S` en la variante considerada.

## Extensión desde una variante

Se comprueba primero que las marcas de `M` usan colores distintos. Para cada `x∈U`, elige en `G` su arista del par genuino de la fila pesada. Estos colores deben ser distintos y evitar todos los de `M`. Para `x∈B` no hay par genuino en la fila pesada y se puede retirar cualquiera de las cinco aristas de selección, sin imponer que los colores retirados sean distintos. Retiramos exactamente una arista por privada, incluyendo las seleccionadas para los pares genuinos. Si para cada `c` se retiraron al menos `max(0,d_c+m_c−4)` incidencias, el grafo restante admite una columna ficticia con `m_c` aristas a cada color `c`. Las aristas paralelas de la columna ficticia representan marcas solitarias diferentes del mismo color. El grado máximo del multigrafo bipartito así obtenido es cuatro; por König tiene cuatro matchings. Las aristas ficticias salen en filas distintas. Se asignan estas filas a los lugares de `S`, y sus colores están ausentes de los pares genuinos de su fila. Los pares ficticios bajo dichas alzadas se omiten. Los colores de `H` se mantienen al reincorporar las alzadas; el quinteto recibe el ancla.

Si `B=X`, no hay pares genuinos de la fila pesada. Selecciona una variante que distinga `M` (hay una porque `|M|≤5`). Para cada color se requieren `r_c=max(0,d_c+m_c−4)` retiradas. Para cualquier conjunto no vacío `D` de colores con demanda positiva,

`Σ_{c∈D} r_c = Σ_{c∈D} d_c + Σ_{c∈D} m_c − 4|D| ≤ max_{c∈D} d_c`,

porque `Σ m_c≤4` y los otros `|D|−1` grados son a lo sumo cuatro. La unión de vecindarios de `D` tiene al menos ese máximo. Hall, duplicando cada color `r_c` veces, elige retiradas en columnas distintas; en el resto se retira una arista arbitraria. Esto cubre `B=X` de modo uniforme.

## Verificación de todas las filas no completas

Enumera todos los conjuntos de marcas disjuntas `M` de tamaño 2 a 5. Para comprobar todas las `S` basta su tamaño máximo `min(4, número de elegibles fuera de M)`, pues una extensión construida tras retirar aristas para unas multiplicidades también funciona con multiplicidades menores: se añade una columna ficticia con menos aristas y se vuelve a descomponer. No se requiere monotonía de una coloración completa después de deshacer una alzada.

El programa tiene una fase rápida y una comprobación exacta de los perfiles aún no cubiertos. Ambas comprueban condiciones **suficientes** para la extensión anterior; no se usa ningún supuesto de que una variante arbitraria deba extender.

### Fase rápida (matching completo de la fila pesada)

En `G_0`, elimina los colores de `M` solamente junto a las privadas de `U`. Si no hay matching que sature `X` en `G_0`, no se usa esa variante en la fase rápida. Si lo hay, querríamos que ese matching cubriera también todos los colores `c` con `d_c+m_c=5` (los colores obligados) y que ninguno tuviera `d_c+m_c>5`. Es suficiente que haya, por separado, un matching que cubra esos colores obligados: se empieza con éste y se aumenta hasta un matching máximo sin perder vértices ya saturados, de modo que al final también se cubre `X`. Al retirar ese matching, se garantizan todas las cuotas.

Para una variante con matching completo, un conjunto solitario `S` falla esta condición si y sólo si contiene alguno de estos patrones:

- Para algún `c`, `6−d_c` marcas solitarias de color `c`, causando exceso de cuota.
- Para algún conjunto `D` de colores de `M` cuyo vecindario en `G_0` tiene menos de `|D|` columnas, el conjunto contiene `5−d_c` marcas solitarias de cada color `c∈D`. En ausencia de un exceso de cuota, eso hace obligados a todos los colores de `D`, impidiendo Hall.

En el segundo punto basta comprobar colores de `M`. Si un conjunto de obligados `D` contiene un color `c` que no está en `M`, su vecindario de tamaño `d_c` no se reduce en `G_0`. Ese color es obligado a través de `m_c=5−d_c` marcas; cada color obligado restante necesita al menos una marca, y `|S|≤4`. Luego `|D|≤1+4−(5−d_c)=d_c`, con lo que no hay defecto de Hall. En el código el vecindario de un color de `M` en `G_0` es el de `G` restringido a `B`.

Cada patrón puede leerse como un conjunto de marcas cuya presencia impide usar una variante. Para buscar un conjunto `S` que falle en todas las variantes, parte del conjunto vacío y toma cualquier variante aún no bloqueada por un patrón contenido. Ramifica añadiendo cualquiera de sus patrones; se poda si ya hay demasiadas marcas. Si `S` falla, contiene una de las extensiones examinadas en cada paso. Al alcanzar un conjunto que contiene patrones de todas las variantes, se verifican todos sus superconjuntos del tamaño máximo con el método exacto descrito a continuación.

### Fase exacta de las cuotas

Para cada variante que distingue `M`, enumera todos los matchings de aristas genuinas de `U` válidos para la fila pesada. Después de esos descartes, la demanda residual de cada color debe asignarse a columnas distintas de `B`, con aristas según la selección dada. Es el mismo matching integral por copias de demanda que en el caso `B=X`. Si es posible, se retira arbitrariamente una arista en las columnas todavía sin retirada. Si una variante funciona, el perfil queda certificado. La fase obtiene éxito en cada perfil que quedó sin cubrir por la fase rápida.

## Replay

Además de los cinco archivos de `f1_separate_rows_proof.md`, conserva `f1_at_most_one_heavy.py` y `f1_at_most_one_heavy.cpp` en el mismo directorio. Ejecuta:

```
python f1_at_most_one_heavy.py > one-heavy-input.txt
g++ -O3 -std=c++17 f1_at_most_one_heavy.cpp -o one-heavy
./one-heavy < one-heavy-input.txt
```

El primer comando comprueba exhaustividad, color y capacidad de las variantes, y separación de las marcas, antes de emitir el formato simple del segundo. La salida final debe mostrar `810092, 1635454, 864275, 54428` respectivamente para tamaños 2, 3, 4, 5 y `FAILURES 0`. La segunda fase admite tramos deterministas, por ejemplo `./one-heavy 500 250 < one-heavy-input.txt` para los índices 250 a 499. Sin argumentos se comprueba asimismo el número total esperado de grupos pesados. Se prueban variantes de los 4.919 núcleos exteriores, no se pretende un recuento de espacios completos de 15 puntos.
