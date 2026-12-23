# Un quinteto: una fila doble y una de cuatro o cinco alzadas

**Proposición.** Sea un espacio lineal sobre 15 puntos con exactamente un quinteto `A` y las demás líneas de tamaño a lo sumo cuatro. Si tiene exactamente dos filas de más de una alzada, de tamaños 2 y `r` con `r∈{4,5}`, y a lo sumo dos de las otras tres filas tienen una alzada, el espacio admite una coloración propia con 15 colores. Las largas puras son arbitrarias.

La demostración de `f1_two_by_two_three_singles_proof.md` continúa siendo válida: distingue colores dentro de cada fila pesada, asigna los pares genuinos evitando esos colores y prueba que sean distintos por fila y por privada. Tras retirar dos incidencias por privada, el bipartito restante se factoriza en tres filas, añadiendo la columna ficticia de las solitarias cuando conviene. Las retiradas en posiciones absorbidas se hacen por el mismo flujo de cuotas. Los automorfismos exteriores explícitos permiten comprobar sólo un representante por órbita de pares pesados, y se prueban todas las solitarias legales máximas de cada representante. Únicamente cambia la generación de grupos: en la segunda fila se eligen exactamente `r` líneas elegibles exteriormente disjuntas en lugar de dos o tres. Los conjuntos de marcas de ambas filas no deben repetir ninguna línea. Se excluyen del catálogo solitario esas `2+r` líneas. Suprimir solitarias relaja bien Hall, bien las cuotas, como en las pruebas anteriores.

El banco original dejó 127 contextos de par pesado para `r=4` y 511 para `r=5`, cada uno con al menos una selección sin testigo. Para reforzarlo se añadieron 3.828 variantes literales a partir de esos contextos. El verificador Python comprueba todas las líneas de cada variante, cinco colores libres distintos por privada y capacidad cuatro, antes de incorporarla. No hay que confiar en la búsqueda original de testigos ni en el recuento de los fallos preliminares.

## Replay

Con los datos originales, los archivos de simetrías y el include de la prueba de dos pesadas.

```
python f1_at_most_one_heavy.py > certified.txt
python f1_verify_automorphisms.py
python f1_verify_two_by_four_five_extra.py < certified.txt > extended.txt
g++ -O3 -std=c++17 f1_two_by_four_five.cpp -o two-by-four-five
./two-by-four-five 4919 0 2 2 f1_exterior_automorphisms.txt 4 < extended.txt
./two-by-four-five 4919 0 2 2 f1_exterior_automorphisms.txt 5 < extended.txt
```

Ambos replays terminan con cero fallos. Para `r=4`: 145.600.217 pares de grupos, 73.342.772 representantes, 214.148 llamadas exactas. Para `r=5`: 10.056.682 pares de grupos, 3.836.950 representantes, 74.793 llamadas exactas. Los recuentos no son espacios no isomorfos. La prueba no cubre tres solitarias ni otras combinaciones de filas pesadas.
