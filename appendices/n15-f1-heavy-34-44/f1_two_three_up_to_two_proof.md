# Un quinteto: dos filas triples y hasta dos solitarias

**Proposición.** Un espacio lineal sobre 15 puntos con un único quinteto `A`, otras líneas de tamaño a lo sumo cuatro y perfil `(3,3,1,1,0)` respecto de `A` (o el que resulta de suprimir una o ambas solitarias) admite una coloración propia con 15 colores. No hay restricciones sobre largas puras. Esta nota no afirma `(3,3,1,1,1)`.

Usamos la proyección exterior, catálogo, variantes, simetrías y criterios de extensión de `f1_two_by_two_three_singles_proof.md`. Cada grupo pesado consta de tres marcas distintas con proyecciones disjuntas en la decena exterior. Se eligen los pares no ordenados de grupos sin reutilizar marcas, y se reduce por las 3.466 permutaciones exteriores verificadas. Para cada representante se consideran todas las posibles marcas solitarias, sin reutilizar las seis del par pesado. Basta comprobar cada conjunto de máximo tamaño hasta dos porque suprimir solitarias relaja las condiciones que usa el coloreado testigo.

El argumento de extensión no necesita que las pesadas tengan dos marcas. Se requieren colores distintos dentro de cada pesada, se evitan en sus pares genuinos y se usan aristas diferentes en una privada con dos pares genuinos. Los cinco factores iniciales dan posibles asignaciones para las dos filas pesadas y permiten comprobar Hall en las otras tres. Alternativamente cualquiera de esas asignaciones se extiende tras refactorizar el remanente con una columna ficticia si cada color tiene capacidad para su multiplicidad de solitarias. Si falta testigo, se buscan las asignaciones de los pares genuinos y el flujo sobre posiciones absorbidas que garantiza las cuotas. Se mantiene el color de las proyecciones en las alzadas y se asigna el color 15 al quinteto.

Se parte del banco extendido y verificado de las pruebas (4,2)/(5,2), y se le añaden 504 variantes cap-4 literales. El verificador de esas variantes revisa el coloreado de todas las líneas y las selecciones libres con capacidad cuatro. No se supone que ningún factor, simetría o variante esté listado exhaustivamente; sí se examina cada perfil de cada representante bajo las simetrías suministradas.

## Replay

```
python f1_at_most_one_heavy.py > certified.txt
python f1_verify_automorphisms.py
python f1_verify_two_by_four_five_extra.py < certified.txt > extended.txt
python f1_verify_two_large_extra_v1.py < extended.txt > extended-large.txt
g++ -O3 -std=c++17 f1_two_large.cpp -o two-large
./two-large 1500 0 2 2 f1_exterior_automorphisms.txt 3 3 < extended-large.txt
./two-large 4919 1500 2 2 f1_exterior_automorphisms.txt 3 3 < extended-large.txt
```

Los parámetros de dimensiones son `R Q` con `3≤Q≤R≤5` (en esta prueba, `3 3`); el cuarto entero es el máximo de solitarias. Total: 4.919 núcleos, 278.109.747 pares de grupos, 144.468.137 representantes, 289.743 llamadas exactas y cero fallos. Son recuentos de perfiles marcados, no de espacios no isomorfos.
