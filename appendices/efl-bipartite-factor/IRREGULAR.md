# Problema 19 de Erdős: factor bipartito de demandas irregulares

Se consideran exclusivamente ternas lineales como líneas largas y cualquier selección original de pares libres. No se afirma cierre de un orden completo. El objetivo es distinguir dos condiciones suficientes ya para ternas de grados variables, no proponer un contraejemplo a EFL.

## Criterio finito

Fija una coloración propia de las ternas con t<n colores reservados. Sea C(v) su conjunto de colores incidentes y d_v=|C(v)|. Completa todos los pares libres, entendidos como pares no incluidos en ternas, y define `k_v=max(0,t−2d_v)`. Por linealidad el grafo de pares completado tiene grado n−1−2d_v en v. Elige enteros h_v≥k_v, y un corte arbitrario de los puntos. Considera solo pares libres uv que crucen el corte con h_u,h_v positivos y

```
|[t] \ (C(u) ∪ C(v))| ≥ max(h_u,h_v).
```

Si esos pares admiten un factor con grado exacto h_v en cada vértice, el sistema completado tiene una coloración propia con n colores. Se comprueba por flujo: fuente→lado izquierdo con capacidad h_u, aristas autorizadas con capacidad 1, lado derecho→sumidero con capacidad h_v, y exigencia de saturar ambas sumas iguales. Los vértices de h=0 no entran en ninguna arista del factor: no se les pide lista ni reserva. La condición local aplica el teorema bipartito de Borodin, Kostochka y Woodall al factor, no el teorema global de Galvin. Cada punto recibe h_v≥k_v pares reservados; por tanto el grafo restante tiene grado máximo n−t−1 (o menor) y Vizing usa los n−t colores nuevos. Restringir recupera los pares originales. Elegir h en vez de k permite resolver paridades y balance con algo de sobrecobertura, siempre verificada en todas las listas afectadas. Esto es un criterio suficiente, no una promesa de factor o de coloración por listas fuera de sus hipótesis.

Al tomar h=k y ambos déficits positivos, si d_u≤d_v entonces max(k_u,k_v)=t−2d_u. Como la lista mide t−d_u−d_v+|C(u)∩C(v)|, la condición exacta del filtro es `|C(u)∩C(v)|≥|d_u−d_v|`. Si h_u=0 o h_v=0 no se toma la arista. Para h≥k se usa la prueba exacta por unión de paletas, no la desigualdad abreviada. Esta es la pérdida que no aparece en grados iguales: la lista de una arista entre grados distintos puede quedar corta para el extremo de mayor déficit.

## Dos instancias irregulares y una separación de criterios

Sobre los puntos 0..15 toma el STS(7) de 0..6 con ternas 012,034,056,135,146,236,245 (la notación de tres dígitos abarca solo esas etiquetas). Los puntos 7..15 forman una cuadrícula de 3×3 en orden por filas: sus tres filas y tres columnas son las otras seis ternas. La segunda instancia añade la terna {0,7,11}. Conserva la linealidad porque 7 y 11 pertenecen a filas y columnas distintas; el punto 0 no comparte antes ningún par con la cuadrícula. Ahora el núcleo de ternas es conectado. Los grados de la primera son 3 en siete puntos y 2 en nueve; en la segunda son 4 en 0, 3 en otros ocho puntos y 2 en siete.

Reserva siete colores 0..6. Asigna a las siete ternas de Fano, en orden, los colores 0..6; a las tres filas 0,1,2; a las tres columnas 3,4,5; y a la terna puente, cuando existe, el 6. Es una coloración propia: el puente no toca otra terna de color 6. En la primera instancia utiliza h=k, con corte U={0,1,7,8,9,10,11}; sus demandas suman 17 por lado. En la segunda usa h=k salvo en el punto 1 donde h_1=2, y U={0,2,3,4,8,9,10,12}; las demandas suman 15 por lado. El punto 0 de la segunda tiene h_0=0, y no aparece en el factor. El script contiene los dos certificados explícitos de cada arista y su color, verifica todos los propietarios de los pares y reconstruye también la última paleta por búsqueda exacta. La prueba del criterio no depende de esa búsqueda; la paleta residual está garantizada por Vizing.

## Por qué no pasa el flujo publicado, para ninguna paleta de reserva

Las ternas del STS(7) se intersecan dos a dos, de modo que en una coloración propia hay exactamente siete colores con una terna de Fano y los otros t−7 sin ninguna. Basta examinar 7≤t≤15, porque el criterio publicado exige t<n. Sea a_i el número de ternas ajenas al STS(7) en el color i. Estas son disjuntas por color. Se tiene 0≤a_i≤3 y su suma es 6 o 7, según falte o exista el puente. El máximo de tres es claro en la cuadrícula de nueve puntos; con el puente, cualquier selección de tres ternas disjuntas de la cuadrícula ya cubre los nueve y no puede recibir el puente disjunto como cuarta terna. Por tanto, para cada color la capacidad publicada es

```
max(0,16−t−3(I_i+a_i)),   I_i=1 en siete colores y 0 en los demás.
```

Para acotar la suma sobre toda coloración, se permite cualquier vector real en [0,3]^t con suma 6 o 7, relajando la realización por ternas. La función suma es convexa, y su máximo se alcanza en un vértice de este politopo: desde dos coordenadas estrictamente interiores se puede ajustar una en cada dirección hasta una frontera sin disminuir el máximo de los dos extremos. Así el vector extremo tiene dos 3 y ningún resto para suma 6, o dos 3 y un 1 para suma 7, además de ceros. Maximizar sobre sus posiciones da la tabla siguiente. En la primera instancia la cota es alcanzable, usando los dos colores elegidos para la clase de filas y la clase de columnas; para la segunda solo se necesita la cota superior. El script verifica la tabla por una enumeración de todos los vectores enteros, distinta del argumento convexo.

| t | Capacidad máxima, sin puente | Demanda, sin puente | Cota de capacidad, con puente | Demanda, con puente |
|--:|--:|--:|--:|--:|
|7|30|34|27|29|
|8|33|50|30|44|
|9|34|66|31|60|
|10|33|82|30|76|
|11|30|98|28|92|
|12|25|114|24|108|
|13|18|130|18|124|
|14|14|146|14|140|
|15|8|162|8|156|

Demandas: sin puente, `16t−78`; con puente, `16t−84` para t≥8, y 29 para t=7 por el déficit cero del punto de grado cuatro. En las dos instancias, incluso la suma de capacidades queda estrictamente por debajo de la demanda, de modo que el flujo anterior nunca satura. Esto prueba una separación frente al criterio con capacidades `max(0,|W_i|−t)` del apéndice citado, en las dos geometrías. No es una afirmación respecto de variantes no publicadas, otros criterios ni EFL. El script prueba constructivamente EFL en estos dos ejemplos, no enumera todos los sistemas de orden 16.

Reproducción: descarga [check_irregular_factor.py](check_irregular_factor.py) y ejecuta `python3 check_irregular_factor.py`, sin dependencias externas. Debe dar 17/15 pares de factor y 64/63 pares coloreados al final, con grado residual máximo 8. Su última fase es búsqueda exacta, no Vizing.

- BKW, cota local de listas para multigrafos bipartitos: https://doi.org/10.1006/jctb.1997.1780 ; enunciado en https://experts.illinois.edu/en/publications/list-edge-and-list-total-colourings-of-multigraphs/ .
- Factor con prescripción de grados por cortes, Gale–Ryser, citado en la Proposición 2 de Csaba https://arxiv.org/html/0708.0202v2 .
- Criterio de flujo que se compara: https://github.com/nicogarrr/erdos-19-efl-n15/blob/547a802dbb5364e80df82bb239e31d8818e1467a/appendices/efl-flow-completion/README.md .
