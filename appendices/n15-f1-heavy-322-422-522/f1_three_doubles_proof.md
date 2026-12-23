# Un quinteto: tres filas dobles, sin solitarias

**Proposición.** Todo espacio lineal de orden 15 con un único quinteto `A`, otras líneas de tamaño a lo sumo cuatro y perfil de alzadas `(2,2,2,0,0)` respecto de `A` se colorea propiamente con 15 colores. Las largas puras son arbitrarias. No cubre todavía `(2,2,2,1,0)` ni otros perfiles con tres o más filas pesadas.

Usamos exactamente la proyección, núcleos, automorfismos y variantes de `f1_two_by_two_three_singles_proof.md`. Enumera todos los pares de grupos dobles que no reutilizan marcas. Por cada representante bajo las permutaciones explícitas, se consideran todos los terceros grupos dobles con marcas distintas de las cuatro del par inicial. No hace falta deduplicar por permutación de las tres filas: cualquier trío legal se obtiene de un par inicial y un tercero. Verificar todos los terceros del representante verifica todos los terceros de sus imágenes, transportando la coloración por el automorfismo de privadas correspondiente.

**Filtro.** Cada factorización del grafo de selección `G` en cinco matchings deja, para cada grupo, su lista de factores admisibles. Como antes, exige colores distintos dentro del grupo y que su factor evite dichos colores en sus privadas genuinas. Para cada asignación de dos factores admisibles distintos al par inicial, quedan tres posibles factores para el tercer grupo. Se hace la unión de esas posibilidades sobre todas las asignaciones del par. Si algún factor de la unión es admisible para el tercer grupo, colorea por esa asignación y usa los dos factores restantes para las dos filas vacías. Se omiten los pares ficticios en las posiciones absorbidas.

**Alternativa.** Si ningún filtro cubre el perfil, se enumeran directamente los colores de los pares genuinos de las tres filas, evitando repeticiones dentro de la fila y aristas de selección repetidas en la misma privada. Sea `d_c` el grado de selección del color `c`. Se requiere retirar tres aristas por privada y al menos `max(0,d_c−2)` aristas de color `c`. Cada genuina elegida se retira y reduce en uno una cuota de su color si aún era positiva. Cumple las cuotas pendientes mediante el flujo integral de la prueba para dos filas pesadas, ahora con hasta tres posiciones absorbidas por privada. Completa los borrados hasta exactamente tres en cada privada. Como al inicio cada privada tenía cinco aristas, siempre hay aristas suficientes para completar esos borrados. No se exige que las retiradas en posiciones ficticias tengan colores diferentes dentro de una fila. El remanente bipartito tiene grado dos en cada privada y a lo sumo dos en cada color, y se descompone por König para las dos filas vacías. Los colores proyectados se conservan en las alzadas, y el quinteto tiene el color 15. Se recurre a esta alternativa exhaustiva sobre todas las variantes únicamente para los perfiles pendientes tras el filtro.

## Replay

Con las dependencias de `f1_at_most_one_heavy.py`, las dos de automorfismos y `f1_three_heavy_exact.inc`:

```
python f1_at_most_one_heavy.py > certified.txt
python f1_verify_automorphisms.py
g++ -O3 -std=c++17 f1_three_doubles.cpp -o three-doubles
./three-doubles 4919 0 2 < certified.txt
```

Resultado integral: 4.919 núcleos, 64.639.649 pares iniciales, 41.991.807 representantes de esos pares (cada uno con todos sus terceros legales), 44 llamadas exactas y cero fallos. No es un recuento de tríos no isomorfos ni de espacios de 15 puntos. No se necesitan las variantes suplementarias de la prueba `(3,2)`.
