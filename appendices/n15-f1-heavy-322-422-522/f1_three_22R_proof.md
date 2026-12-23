# Un quinteto: dos filas dobles y una pesada de tres, cuatro o cinco, sin solitarias

**Proposición.** Sea un espacio lineal sobre 15 puntos con exactamente un quinteto `A`, todas las demás líneas de tamaño a lo sumo cuatro y perfil de alzadas `(R,2,2,0,0)` respecto de `A`, con `R∈{3,4,5}`. Entonces tiene una coloración propia con 15 colores. No se imponen restricciones a las largas puras.

La construcción de `f1_three_doubles_proof.md` no usa que el tercer grupo tenga dos marcas. Usa colores distintos dentro de cada grupo, y elige para sus pares genuinos aristas de selección sin repetir un color dentro de la fila, sin usar el color de una marca de esa fila y sin repetir arista en una misma privada. Se comprueba, por cada núcleo, todo par inicial de grupos dobles que no repita marcas; se puede reducir a los representantes bajo los automorfismos exteriores explícitos, pues cualquier coloración del representante con su tercer grupo se transporta a su imagen. Para cada representante se consideran todos los grupos de `R` marcas con proyecciones disjuntas entre sí y no repetidas con el par inicial. Los contadores de pares iniciales pueden excluir núcleos sin terceras marcas suficientes o sin ningún grupo válido de tamaño `R`; allí no hay perfil que comprobar.

El filtro por factorizaciones prueba todos los factores posibles para la tercera fila tras elegir dos factores admisibles distintos para el par inicial. Si queda una selección sin testigo, el flujo de retirada en posiciones absorbidas comprueba las cuotas tras enumerar los pares genuinos de las tres filas. Se retiran tres aristas de selección distintas por privada, la capacidad residual es dos, y las otras dos filas (vacías) se obtienen por König. El quinteto tiene el color 15. El include de las cuotas es exactamente el de tres filas dobles, con independencia del tamaño del tercer grupo.

El banco es el banco final validado de (3,4)/(4,4), con dos suplementos literales sucesivos, de 1.803 y 42 variantes. Antes de incorporar las variantes se comprueban todos sus colores, sus selecciones libres y su capacidad cuatro. No se confía en el modo en que se generaron. El último suplemento corrige siete contextos residuales que no tenían testigo en el primero.

## Replay

A partir de `last2.txt` de `f1_two_34_44_proof.md`:

```
python f1_verify_three_22R_extra_v1.py < last2.txt > extra1.txt
python f1_verify_three_22R_extra_v2.py < extra1.txt > extra2.txt
g++ -O3 -std=c++17 f1_three_22R.cpp -o three-22R
./three-22R 4919 0 2 f1_exterior_automorphisms.txt 3 < extra2.txt
./three-22R 4919 0 2 f1_exterior_automorphisms.txt 4 < extra2.txt
./three-22R 4919 0 2 f1_exterior_automorphisms.txt 5 < extra2.txt
```

En todos los tamaños deben pasar los 4.919 núcleos con cero fallos. El recibo recoge los pares de grupos iniciales y representantes; cada representante se verifica con todos sus terceros grupos legales. No es un recuento de geometrías no isomorfas y no incluye perfiles con solitarias.
