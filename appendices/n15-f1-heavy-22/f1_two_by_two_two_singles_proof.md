# Dos filas dobles y hasta dos filas solitarias

La proposición del archivo `f1_two_by_two_one_single_proof.md` sigue siendo cierta si se permite hasta **dos** filas solitarias (hasta seis alzadas en total), sin restricción sobre las largas puras. Esta ampliación usa los mismos núcleos y variantes. Por monotonía basta comprobar todas las parejas de solitarias distintas fuera de las cuatro marcas pesadas, o todos los casos de tamaño máximo disponible si hay menos de dos. En efecto, con una misma variante y las mismas asignaciones pesadas, eliminar una solicitud solitaria solo relaja la condición de asignación de factores o disminuye la cuota descrita abajo. Permutar las filas con solitarias o sin ellas no cambia la prueba.

## Filtro por factorización

Para cada par de grupos pesados, prueba todas las formas de asignar dos factores distintos válidos a esas filas. En las tres filas restantes, las solitarias deben tener un matching con los factores admisibles, lo que se comprueba por Hall. Se pueden añadir hasta tres solicitudes vacías con todos los factores admisibles para llegar a tres; no introducen ninguna restricción. Los tres símbolos vacíos en el auditor son indistinguibles para la prueba, pero se guardan como índices diferentes. Los mapas de bits representan todas las elecciones de solitarias del tamaño máximo (y los rellenos vacíos), y se intersectan los fallos de todas las opciones de factorización y asignación pesada. También se eliminan las elecciones que reutilizan una marca pesada. Solo se usa el método exacto en las elecciones que sobrevivieron a todas esas cribas.

## Alternativa exacta para un perfil no cubierto por el filtro

En una variante en que las marcas tengan colores distintos dentro de cada fila pesada, elige para cada fila y cada privada genuina en ella un color seleccionado, evitando sus colores de alzada. Se requieren colores distintos dentro de la fila y aristas de selección distintas cuando ambas filas tienen un par genuino en la misma privada. El auditor enumera estas asignaciones con retroceso. Sea `d_c` el grado de selección del color `c` y `m_c` su multiplicidad en las solitarias. Se exige retirar exactamente dos aristas de cada privada y, en total para cada color, al menos `max(0,d_c+m_c−3)` aristas. Las aristas genuinas pesadas ya elegidas se retiran primero. Las posiciones pesadas que están absorbidas por sus marcas siguen sin par y pueden retirar aristas cualesquiera. Su único papel es cumplir las cuotas pendientes.

Para determinar si las cuotas pendientes pueden respetarse, usa el flujo bipartito integral: una fuente envía la cuota pendiente de cada color; hay un arco de capacidad uno por cada arista de selección aún no retirada desde ese color a una privada con posiciones absorbidas; de cada privada al destino hay capacidad igual a su número de posiciones absorbidas (0, 1 o 2). El aumentador del archivo incluido recorre precisamente los arcos disponibles hacia privadas y los inversos de asignaciones previas hacia colores. Se aceptan únicamente los flujos que alcanzan la suma de las cuotas. Si sobran posiciones absorbidas, se retiran allí otras aristas arbitrarias sin repetición. Como siempre había cinco seleccionadas por privada y solo se retiran dos, se pueden completar esos descartes. No hace falta asignar colores distintos a las posiciones absorbidas de una misma fila porque allí no existen pares genuinos.

El grafo restante tiene grado exactamente tres en cada privada y grado a lo sumo `3−m_c` en cada color. Se añade una columna ficticia con `m_c` aristas (pueden ser paralelas) para cada color `c`. Por König se factoriza en tres matchings. Las aristas ficticias se asignan a las filas solitarias según la marca a que correspondan, de modo que su color no aparece en ningún par de su fila. Se borran los pares ficticios en las privadas absorbidas de cada solitaria y se reincorporan todas las alzadas con su color proyectado. El ancla recibe el decimoquinto color. Esto demuestra que cualquier perfil aceptado por el método exacto tiene la coloración buscada.

## Replay integral

Junto con `f1_two_by_two_two_singles.cpp` y `f1_two_heavy_exact.inc`, conserva los archivos necesarios para ejecutar `f1_at_most_one_heavy.py`. Primero genera la entrada auditada, después ejecuta los tres tramos con los mismos argumentos del replay. Los dos últimos argumentos indican las rondas iniciales de factorización y el máximo de solitarias.

```
python f1_at_most_one_heavy.py > certified.txt
g++ -O3 -std=c++17 f1_two_by_two_two_singles.cpp -o two-singles
./two-singles 1800 0 2 2 < certified.txt
./two-singles 3300 1800 2 2 < certified.txt
./two-singles 4919 3300 2 2 < certified.txt
```

Los tramos comprobaron respectivamente 36.679.271, 16.680.728 y 11.279.650 pares de grupos pesados (total 64.639.649), con 119.778, 38.382 y 18.615 llamadas exactas (total 176.775). En todos: `BAD_CORES 0 LEFT 0`. Los contadores son grupos combinatorios y llamadas, no espacios no isomorfos. No se afirma el caso de tres filas solitarias ni el de grupos pesados de otros tamaños.
