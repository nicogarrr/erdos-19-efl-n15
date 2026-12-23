# Un quinteto: una fila doble, una triple, hasta dos solitarias

**Proposición.** Un espacio lineal de 15 puntos con un único quinteto `A`, todas las demás líneas de tamaño a lo sumo cuatro, y perfil de alzadas `(3,2,1,1,0)` o el que resulta de suprimir una o ambas alzadas solitarias, tiene una coloración propia con 15 colores. Se permiten largas puras arbitrarias. No se afirma todavía el perfil `(3,2,1,1,1)`.

Se aplica la misma demostración de extensión de `f1_two_by_two_three_singles_proof.md`. Nada de esa prueba requiere que las dos filas pesadas tengan exactamente dos marcas: requiere (i) colores distintos dentro de cada una de las dos filas, (ii) que su factor o sus pares genuinos seleccionados eviten esos colores, (iii) que dos pares genuinos en una privada usen aristas seleccionadas distintas. Quedan tres filas para las marcas solitarias. El filtro por Hall y el filtro por refactorización con la columna ficticia, la retirada exacta de hasta dos aristas por privada mediante flujo de cuotas y el reúso de capacidad residual se aplican sin cambios.

Lo que varía es la enumeración. Recorrer las líneas elegibles en orden y elegir dos o tres por grupo, siempre disjuntas en `X`. Probar cada pareja con un grupo de tres y otro de dos, salvo si repite una marca. Las permutaciones explícitas del núcleo preservan tanto los tamaños de los grupos como qué perfiles son legales. Para cada representante se prueban todas las elecciones máximas de hasta dos solitarias que no reutilicen las cinco marcas de su par pesado. No se supone que la lista de simetrías suministradas o el banco de variantes sean exhaustivos. Un testigo para una selección de tamaño máximo sirve también para suprimir solitarias, porque tal supresión relaja Hall o reduce las cuotas, según qué testigo se utilizara.

## Replay

Con las dependencias de `f1_at_most_one_heavy.py`, y `f1_verify_automorphisms.py`, `f1_exterior_automorphisms.txt` y `f1_two_heavy_adaptive.inc` en el mismo directorio:

```
python f1_at_most_one_heavy.py > certified.txt
python f1_verify_automorphisms.py
g++ -O3 -std=c++17 f1_two_by_three.cpp -o two-by-three
./two-by-three 4919 0 2 2 < certified.txt
```

Resultado integral: 4.919 núcleos, 264.218.201 pares de grupos de tamaños 2 y 3, 156.080.303 representantes bajo las permutaciones suministradas, 106.807 búsquedas exactas de retirada y `FAILURES 0`. Los recuentos son de datos marcados y llamadas, no de espacios no isomorfos de orden 15. El argumento del final verifica solo hasta dos solitarias con este resultado (último parámetro igual a 2).
