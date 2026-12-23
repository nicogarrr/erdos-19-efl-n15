# Un quinteto: dos filas de cinco y una tercera pesada

**Proposición.** Sea un espacio lineal sobre 15 puntos con un único quinteto `A` y todas las demás líneas de tamaño a lo sumo cuatro. Supón que tiene exactamente tres filas pesadas de tamaños `(5,5,Q)` con `Q∈{2,3,4,5}`. Las otras dos filas pueden tener cero o una alzada cada una. Entonces tiene una coloración propia con 15 colores, sin restricción sobre las largas puras.

Se usa la representación exterior y los bancos comprobados de las pruebas F1 previas. Las dos filas de cinco ocupan todas las privadas (cinco proyecciones disjuntas, cada una al menos una pareja), así que ninguna tiene pares genuinos. El conjunto `U` de privadas genuinas en la tercera fila tiene tamaño a lo sumo `10−2Q≤6`. En una variante, se exige que las marcas tengan colores distintos dentro de cada fila pesada. Selecciona un matching para los pares genuinos de `U`, evitando los colores de marca de la tercera fila, y retira esas aristas de `G`. Sea `D` el grafo que queda. Cada privada tiene grado cuatro o cinco; cada color, grado a lo sumo cuatro.

## Criterio uniforme para las dos solitarias

Para multiplicidades `m_c≥0` con `Σm_c≤2`, queremos conservar dos incidencias de `D` en cada privada, con grado de color a lo sumo `2−m_c`. Por la red de flujo con arcos de selección de capacidad uno, esto es posible si y sólo si para todo conjunto de privadas `T` se cumple

`Σ_c min(2−m_c, d_c(T)) ≥ 2|T|`,

donde `d_c(T)` es el número de incidencias de `D` en `T` de ese color. Si se cumple, conserva las incidencias del flujo y retira las otras en las posiciones absorbidas, pues la única fila con positivas ya eligió sus pares genuinos. Había cinco incidencias por privada y quedarán dos. La columna ficticia con las solicitudes y el teorema de König obtienen las dos filas residuales. Se omiten posiciones falsas, se mantienen los colores proyectados de las alzadas, y el quinteto recibe el color 15.

Cada unidad de `m_c` reduce a lo sumo en uno la contribución de su color. Para `t=|T|=1`, la pérdida es a lo sumo uno (cada contribución original es a lo sumo uno y solo cae si `m_c=2`). Como `D` tiene al menos cuatro incidencias por privada, el margen alcanza. Para `t=2` o `3`, `d_c(T)≤t`, de modo que `min(2,d_c(T))≥(2/t)d_c(T)` y, sumando, el lado izquierdo antes de multiplicidades es al menos ocho. Puede perder dos y queda a lo sumo una demanda de seis. Para `t≥10`, escribe `s=|T∩U|≤6`; `Σ_c d_c(T)=5t−s`, y `min(2,d)≥d/2` para `0≤d≤4`. La suma inicial es al menos `(5t−s)/2≥2t+2`. Solo se comprueban directamente cortes de tamaños 4–9.

Antes de retirar el matching genuino se calcula `Σ_c min(2,d^G_c(T))−2t−2`, el margen del corte. Al retirar el matching cambia a lo sumo una incidencia por color. Solo se pierde una contribución cuando una selección retirada dentro de `T` pertenecía a un color con `d^G_c(T)≤2`. El auditor exige que esa pérdida total no exceda el margen. Se omite un corte si el margen ya alcanza para el número máximo de retiradas, o para las retiradas en `U∩T`. Este criterio es suficiente para toda distribución de solitarias, incluso las que no corresponden a líneas elegibles. No hay bucle sobre las solitarias.

## Auditoría

Se enumera todo par no ordenado de grupos de cinco que no repita marcas. Se reduce por los automorfismos exteriores explícitos. Para cada representante se prueba todo tercer grupo de `Q` proyecciones disjuntas, sin repetir marcas de las otras dos filas. Cada variante genera dos pruebas independientes: distingue todas las marcas dentro de las filas de cinco, y es utilizable para la tercera si distingue sus marcas y algún matching genuino satisface los cortes. Se exige una misma variante para las tres filas, no basta con tres variantes separadas. Transportar el testigo por la permutación exterior del representante cubre todo el resto de su órbita.

Se añaden 6.858, 6.848 y 454 variantes literales sucesivas al banco final de `f1_three_22R_proof.md`. Sus verificadores comprueban el coloreado propio de todas las líneas del núcleo, las cinco selecciones libres distintas por privada y capacidad cuatro por color. No hace falta reproducir la búsqueda que encontró estas variantes; se agotan los perfiles de los representantes en el replay.

## Replay

A partir de `extra2.txt` de `f1_three_22R_proof.md`, con las simetrías comprobadas:

```
python f1_verify_with_two_five_extra_v1.py < extra2.txt > tf1.txt
python f1_verify_with_two_five_extra_v2_4.py < tf1.txt > tf2.txt
python f1_verify_with_two_five_extra_v3.py < tf2.txt > tf3.txt
g++ -O3 -std=c++17 f1_with_two_five.cpp -o with-two-five
./with-two-five 2 < tf3.txt
./with-two-five 3 < tf3.txt
./with-two-five 4 < tf3.txt
./with-two-five 5 < tf3.txt
```

Cada tamaño comprueba 4.919 núcleos y termina sin fallos. Los 961.314 pares iniciales y 86.559 representantes son para el par de filas de cinco; cada uno se comprueba con todos sus terceros grupos legales. Esto no es un recuento de espacios no isomorfos.
