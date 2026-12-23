# Un quinteto: tres pesadas (5,4,4) y hasta dos solitarias

**Proposición.** Sea un espacio lineal de 15 puntos con único quinteto `A` y otras líneas de tamaño a lo sumo cuatro. Si tiene exactamente tres filas pesadas `(5,4,4)`, y cada una de las otras dos filas tiene cero o una alzada, existe un coloreado propio de las líneas con 15 colores. Las largas puras son arbitrarias.

La fila de cinco absorbe todas sus privadas. Las dos filas de cuatro tienen hasta dos privadas genuinas cada una. Una variante debe distinguir los colores interiores de las marcas y permitir elegir dos matchings genuinos compatibles para estas filas, evitando en cada una los colores de sus marcas y sin repetir una selección `(privada,color)` entre filas. Retiramos las aristas de ambos matchings del grafo de selecciones `G`; queda `D`. Hay a lo sumo cuatro retiradas en total y a lo sumo dos por color, ya que cada matching usa cada color a lo sumo una vez. Cada privada mantiene grado de 3 a 5 y cada color grado a lo sumo 4.

## Criterio de flujo uniforme para dos solitarias

Para cada color `c`, sea `m_c` cuántas de las dos filas no pesadas solicitan ese color para una solitaria. Son multiplicidades con `Σ m_c≤2`. Se necesita preservar dos selecciones por privada con grado de color a lo sumo `2−m_c`. Por flujo integral con capacidad uno por selección, basta que para todo subconjunto `T` de privadas se cumpla

`Σ_c min(2−m_c, d_c(T)) ≥ 2|T|`,

siendo `d_c(T)` el número de incidencias de `D` de color `c` dentro de `T`. Cada unidad de multiplicidad reduce a lo sumo una unidad de la suma con capacidades dos. Así basta `Σ_c min(2,d_c(T))≥2|T|+2` para `|T|≥2`. Para `|T|=1`, basta el grado mínimo tres: ninguna petición unitaria reduce la contribución de un color presente una sola vez, y una petición doble puede quitar a lo sumo una opción.

Para `t=2` las contribuciones no se recortan y quedan al menos `10−4=6` incidencias. Para `t=3`, la suma truncada es al menos `(2/3)(15−4)`, por lo que es al menos 8 al ser entera. Para `t≥8`, es al menos `(5t−4)/2≥2t+2` puesto que `min(2,d)≥d/2` para `d≤4`. Solo se examinan cortes de tamaños 4 a 7.

Para cada uno, sean `n_i` los números de colores con exactamente `i` incidencias originales en `T`. Si se pueden borrar hasta `r≤4` incidencias y a lo sumo dos de cada color, la pérdida máxima de la suma truncada está acotada por

`u + min(n_3, floor((r−u)/2))`, con `u=min(r,n_1+2n_2)`.

En efecto, cada borrado de un color de grado uno o dos pierde una unidad, un color de grado tres exige dos borrados para perder una, y un color de grado cuatro no pierde contribución con a lo sumo dos borrados. Usar primero las pérdidas de costo uno no disminuye la cota. Se registra el primer número `r` que podría dejar insuficiente la suma. Si no hay cortes registrados, basta encontrar ambos matchings compatibles, para lo que se usa la criba de resistencia de `f1_5533_proof.md`. Si la criba no da un testigo, se enumeran exactamente ambos matchings y se recalcula la suma truncada de cada corte registrado en el que el número de posibles retiradas dentro de `T` alcanza su umbral. Un déficit en una selección parcial no puede desaparecer al seguir quitando incidencias. Se pueden memorizar resultados porque el grafo residual depende solo de la variante y de las listas de las dos filas genuinas, no de qué marcas tiene la fila completamente absorbida.

Una vez preservadas las dos selecciones por privada, se descartan las otras incidencias en las posiciones ya absorbidas por las tres filas pesadas. Se agrega una privada ficticia con una arista por petición y del color pedido. El multigrafo bipartito de selecciones tiene grado máximo dos, por lo que se descompone en dos matchings. Se asigna a cada solitaria el matching que usa su arista ficticia y se descartan esas aristas ficticias. Una columna genuina conserva ambas incidencias en matchings distintos. Las alzadas mantienen sus colores proyectados, se eliminan los pares ficticios debajo de ellas y el ancla recibe el color 15. Las peticiones no necesitan ser enumeradas porque el criterio de flujo vale para toda distribución con a lo sumo dos.

## Enumeración y replay

El grupo inicial de cinco se reduce por los automorfismos exteriores explícitos. Los dos grupos de cuatro se ordenan por intercambio de sus filas y no pueden repetir ninguna marca previa. Se exige una misma variante para las tres filas. La etiqueta histórica `PAIRS` del ejecutable cuenta en este caso **grupos iniciales de cinco**, no pares de grupos ni espacios no isomorfos.

Con el banco `bank-5522-v2.txt` de `f1_5522_proof.md` y los automorfismos verificados:

```
python3 f1_verify_544_extra_v1.py < bank-5522-v2.txt > bank-544-v1.txt
python3 f1_verify_544_extra_v2.py < bank-544-v1.txt > bank-544-v2.txt
g++ -O3 -std=c++17 -Wall -Wextra f1_544.cpp -o f1-544
./f1-544 < bank-544-v2.txt
```

Se comprobaron 9.065 variantes literales y otras 32 para el único hueco restante. El replay final comprueba 4.919 núcleos, 54.428 grupos iniciales de cinco y 28.389 representantes, con cero fallos.
