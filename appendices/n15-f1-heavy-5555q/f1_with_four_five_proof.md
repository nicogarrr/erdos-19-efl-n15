# Un quinteto: cuatro filas de cinco y una quinta pesada

**Proposición.** En un espacio lineal de 15 puntos con un único quinteto `A` y demás líneas de tamaño a lo sumo cuatro, si las cinco filas tienen tamaños `(5,5,5,5,Q)` con `2≤Q≤5`, existe una coloración propia con 15 colores. Las líneas largas puras son arbitrarias.

Se usan el núcleo exterior y la selección de cinco colores exteriores libres por privada de las pruebas previas. Cuatro filas tienen cinco proyecciones disjuntas de tamaño al menos dos, por lo que ocupan todas las privadas y no tienen pares genuinos. Basta una variante que haga distintas las marcas dentro de cada fila, y que permita elegir un color seleccionado distinto por cada privada genuina de la quinta fila, evitando los colores de sus marcas. Se buscan esos colores por recorrido completo de sus opciones. Todas las incidencias de selección que no se usan se descartan. Cada alzada conserva el color de su proyección; no hay conflictos en privadas porque las selecciones son libres respecto de todas las líneas exteriores. En cada punto de la fila las alzadas son distintas entre sí y los pares genuinos tienen colores diferentes de los de sus alzadas y entre sí. Las alzadas de filas distintas no crean conflictos nuevos: cuando se cortan fuera de `A`, ya se cortaban sus proyecciones, y pertenecen a puntos distintos de `A`. El ancla recibe el color 15.

Para el par inicial de dos filas de cinco, se usan las mismas reducciones de simetría que en `f1_with_three_five_proof.md`. Entre los siguientes dos grupos completos (o tres si `Q=5`), se toma como tercero el representante mínimo entre sus órbitas bajo los estabilizadores explícitos del par. En esa imagen, ninguno de los siguientes grupos completos puede tener un índice menor; dentro de los restantes completos, se ordenan sus índices. Son filas intercambiables. Se conservan todas las posibilidades de la fila de tamaño `Q` si `Q<5`. Todos los grupos han de tener marcas disjuntas como conjuntos de líneas, aunque sus privadas pueden coincidir entre filas. El algoritmo comprueba por intersección de bitsets que existe una misma variante que distingue las cuatro filas completas y que pasa el test de matching para la quinta.

Se añaden 3.863 y 2.994 variantes verificadas de forma independiente. La búsqueda de estos testigos no se usa en el replay; el verificador comprueba completas las coloraciones y selecciones literales.

## Replay

Con `th2.txt` y simetrías de `f1_with_three_five_proof.md`:

```
python f1_verify_with_four_five_extra_v1.py < th2.txt > fh1.txt
python f1_verify_with_four_five_extra_v2.py < fh1.txt > fh2.txt
g++ -O3 -std=c++17 f1_with_four_five.cpp -o with-four-five
./with-four-five 2 < fh2.txt
./with-four-five 3 < fh2.txt
./with-four-five 4 < fh2.txt
./with-four-five 5 < fh2.txt
```

Se comprueban 4.919 núcleos con cero fallos para cada tamaño. Los pares cotados son los dos grupos iniciales con sus órbitas, no una cuenta de espacios no isomorfos. Se omiten los núcleos sin suficientes marcas elegibles.
