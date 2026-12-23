# Un quinteto: una fila de cinco y otra de tres, cuatro o cinco alzadas

**Proposición.** Un espacio lineal de orden 15 con un único quinteto `A` y demás líneas de tamaño a lo sumo cuatro se colorea propiamente con 15 colores si tiene exactamente dos filas pesadas, de tamaños `5` y `Q∈{3,4,5}`. Las otras tres filas pueden tener cualquier número de alzadas entre cero y una. Las largas puras son arbitrarias.

Se usa la representación exterior de todas las pruebas F1 anteriores. Cinco marcas disjuntas ocupan toda la decena exterior (cada marca tiene al menos dos privadas). La fila de cinco, por tanto, no tiene pares genuinos. La otra fila pesada tiene a lo sumo cuatro privadas genuinas, en un conjunto `U`.

## Criterio uniforme para las tres solitarias

En una variante se exigen colores distintos dentro de cada grupo pesado. Para la fila con `U` se elige en `G` un matching de los pares genuinos, evitando los colores de sus marcas. Se borran sus aristas de `G`, que tenía grado cinco por privada y a lo sumo cuatro por color. Sea `D` el grafo obtenido. Nuestro objetivo es conservar tres aristas seleccionadas en cada privada, con grado de color a lo sumo `3−m_c`. Aquí `m_c` es la multiplicidad de ese color en las solitarias: `m_c≥0` y `Σm_c≤3`. Cualquier borrado adicional solo se aplica a posiciones absorbidas, pues cada privada de `U` ya tuvo la única retirada genuina y no hay pares genuinos en la fila de cinco. Al tener inicialmente cinco aristas por privada, conservar tres retira exactamente dos en total por privada.

Una red bipartita con demanda tres por privada, arcos de selección de capacidad uno y cupo `3−m_c` por color admite este flujo si, para cada conjunto `T` de privadas,

`Σ_c min(3−m_c, d_c(T)) ≥ 3|T|`,

donde `d_c(T)` es el número de aristas de `D` entre `T` y `c`. Es la condición de todos los cortes, minimizando sobre qué colores quedan del lado de la fuente. El flujo integral conserva las incidencias requeridas. La columna ficticia con `m_c` aristas al color `c` y König terminan las tres filas restantes. Se omiten los pares ficticios en posiciones absorbidas, se prolongan las alzadas con su color proyectado, y el quinteto recibe el color 15.

Es suficiente imponer la desigualdad para **todas** las distribuciones de hasta tres solicitudes por color, aunque algunas ni siquiera procedan de marcas del núcleo. Escribamos `t=|T|`, `s=|T∩U|`. La suma antes de imponer multiplicidades es

`Σ_c min(3,d_c(T)) = 5t−s−n_4(T)`,

donde `n_4(T)` es el número de colores de grado cuatro en `D` cuyas cuatro incidencias están en `T`. Bajar los cupos por las multiplicidades pierde a lo sumo tres en la suma. Si `t=1`, se pierde a lo sumo uno: solo importa un color con `m_c=3`. Si `t=2`, se pierde a lo sumo dos: una solicitud de multiplicidad uno no importa; una de multiplicidad dos pierde a lo sumo uno, una de multiplicidad tres a lo sumo dos. Para `t≤3`, `n_4(T)=0` y `5t−s≥4t`, que cubre los `3t` requeridos más la pérdida. Para `t≥7`, `s≤4` y `n_4(T)≤floor((5t−s)/4)`. Así la suma inicial es al menos `ceil(3(5t−4)/4)≥3t+3`, que también cubre la pérdida. Solo quedan `t=4,5,6`, que se comprueban directamente usando `5t−s−n_4(T)≥3t+3`.

## Auditoría

Para cada núcleo y variante, el auditor marca un grupo como utilizable si sus colores son distintos y alguna elección del matching genuino satisface los cortes anteriores. Para computar `n_4(T)` se parte de los colores de grado cuatro en `G` completamente soportados en `T`, y se descuentan aquellos usados en el matching genuino (cada uno pierde una arista). Los grupos de cinco son utilizables con solo distinguir sus colores. Por tanto basta intersectar los bits de variantes utilizables para los dos grupos. Se examinan todos los pares de grupos disjuntos como conjuntos de marcas, reducidos por los automorfismos exteriores certificados. Para `Q=5` el par es no ordenado. El criterio cubre simultáneamente todas las solitarias y no construye un catálogo de selecciones solitarias.

Se añaden 5.017 variantes literales a los bancos ya validados de (4,2)/(5,2) y (3,3). Su verificador comprueba colores en todas las líneas, cinco selecciones distintas libres por privada y capacidad cuatro. No se confía en la generación de esos registros, ni se necesita confiar en que sean exhaustivos: todos los representantes encuentran un testigo.

## Replay

```
python f1_at_most_one_heavy.py > certified.txt
python f1_verify_automorphisms.py
python f1_verify_two_by_four_five_extra.py < certified.txt > ext1.txt
python f1_verify_two_large_extra_v1.py < ext1.txt > ext2.txt
python f1_verify_two_large_extra_v2.py < ext2.txt > ext3.txt
python f1_verify_with_five_extra.py < ext3.txt > ext5.txt
g++ -O3 -std=c++17 f1_with_five.cpp -o with-five
./with-five 3 < ext5.txt
./with-five 4 < ext5.txt
./with-five 5 < ext5.txt
```

Los tres replays comprueban 4.919 núcleos y dan cero fallos. En orden `Q=3,4,5`: 24.672.416 / 18.255.653 / 961.314 pares de grupos y 7.030.858 / 3.263.905 / 86.559 representantes, respectivamente. No son recuentos de espacios de orden 15 no isomorfos.
