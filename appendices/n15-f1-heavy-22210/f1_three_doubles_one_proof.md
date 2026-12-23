# Un quinteto: tres filas dobles y una solitaria

**Proposición.** Un espacio lineal de 15 puntos con un único quinteto `A`, otras líneas de tamaño a lo sumo cuatro y perfil de alzadas `(2,2,2,1,0)` se colorea propiamente con 15 colores. Se permiten largas puras arbitrarias. El perfil sin la solitaria ya está cubierto por `f1_three_doubles_proof.md`.

Se usa el núcleo exterior, selección de colores, factorizaciones y automorfismos de las pruebas anteriores. Se enumera cada par inicial no ordenado de grupos dobles sin repetición de marcas. Los automorfismos llevan todas las elecciones legales de tercer grupo y solitaria en un par inicial a las de su imagen. Basta comprobar cada representante para todos sus terceros grupos dobles y sus solitarias legales. Se excluyen las marcas que ya existen en alguna de las tres filas dobles. Los núcleos con menos de siete líneas elegibles no tienen un perfil de este tamaño.

**Comprobación por factores.** En una factorización de `G` en cinco matchings, cada grupo tiene una lista de factores admisibles: los colores de las marcas son distintos entre sí y no aparecen en los pares genuinos de ese factor. Dado el par inicial, considera todas las elecciones de un factor para cada grupo del par, distintos entre sí, y un tercer factor diferente admisible para la solitaria. La unión de las posibles posiciones sobrantes da todos los factores que se pueden asignar al tercer grupo doble en esa factorización. Si su lista intersecta esa unión, hay una asignación válida de factores a las cuatro filas marcadas. El factor restante es para la fila vacía. La comprobación se representa en bits, para cada par inicial y factorización, como intersección de fallos sobre las parejas de tercer grupo y solitaria.

**Alternativa de cuotas.** Basta probar los perfiles que no se resolvieron por ninguna de las factorizaciones. El include de tres filas pesadas enumera sus pares genuinos usando aristas seleccionadas distintas, con los colores de marcas excluidos de la fila y con colores distintos dentro de cada fila. Completan los borrados las posiciones absorbidas, asignadas mediante el flujo de cuotas. Se retiran tres aristas por privada, y para cada color `c` se retiran al menos `max(0,d_c + m_c − 2)`, donde `d_c` es su grado inicial y `m_c` es uno si la solitaria tiene color `c`, cero en otro caso. El grafo residual más la columna ficticia de la solitaria tiene grado máximo dos. König obtiene los dos factores restantes; se omiten las posiciones absorbidas y se mantienen los colores de las marcas. El quinteto recibe el color 15.

**Datos adicionales.** Únicamente quedaron perfiles sin testigo en los núcleos de índices 1878, 2565 y 3319, tres contextos en cada uno por reordenar las pesadas. Se añadieron seis variantes comprobadas a cada núcleo. El recibo incorpora el nuevo replay de esos tres núcleos, que acabaron sin fallos. El resto es idéntico con el banco final: no cambia su banco y la semilla de factorización se inicia por índice de núcleo. No se confía en el proceso que produjo los testigos adicionales.

## Replay

Con las dependencias de `f1_at_most_one_heavy.py`, simetrías y `f1_three_heavy_exact.inc`:

```
python f1_at_most_one_heavy.py > certified.txt
python f1_verify_automorphisms.py
python f1_verify_three_222_one_extra_v1.py < certified.txt > plus1-v1.txt
python f1_verify_three_222_one_extra_v2.py < plus1-v1.txt > plus1-final.txt
g++ -O3 -std=c++17 f1_three_doubles_one.cpp -o three-doubles-one
./three-doubles-one 4919 0 2 < plus1-final.txt
```

El tramo final se puede dividir usando las parejas `FIN INICIO` registradas en el CSV. Se comprueban 4.919 núcleos con cero fallos. Los pares y representantes contados son pares iniciales, no espacios no isomorfos; el contador de solicitudes es de elecciones examinadas de la solitaria para esos pares, con todos los terceros grupos válidos. No se cubre aquí el perfil `(2,2,2,1,1)`.
