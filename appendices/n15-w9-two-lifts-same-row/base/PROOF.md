# W9: dos líneas levantadas en la misma fila

**Teorema.** Sea un espacio lineal de 15 puntos con un sexteto único A y todas las demás líneas de tamaño a lo sumo cuatro. Sea W el conjunto de nueve puntos fuera de A. Supongamos que exactamente dos líneas de tamaño al menos tres cortan a la vez A y W, y que ambas contienen el mismo punto a de A. Entonces el espacio admite un coloreo propio de líneas con 15 colores. No se restringen las líneas puras en W. La afirmación no incluye una tercera levantada, dos levantadas en anclas distintas, ni claves aritméticas que mezclen estos predicados.

## 1. Torso y fila distinguida

Proyecte a W las dos levantadas, de soportes R₁ y R₂, cada uno de tamaño dos o tres. Son disjuntos: un punto común conllevaría un par repetido con a. El torso en W, formado por dichas proyecciones y las líneas contenidas en W, es un espacio lineal. Sean t,q,p los números de ternas, cuádruplas y pares de torso, m=t+q+p, y U=3t+8q. Entonces p=36−3t−6q y m=36−2t−5q. En w escriba s(w)=8−d_torso(w)=Σ_{B∋w}(|B|−2), con Σ_W s=U. Denote X=R₁∪R₂ y Y=W∖X. Los únicos pares genuinos que salen de a hacia W tienen sus extremos exteriores en Y, con |Y|≤5.

Se precolorea el torso con los 15 colores, con colores distintos β₁,β₂ para las dos proyecciones, y se elige α distinto de ambos para A. Más abajo se fijan estas elecciones según el torso. Si el torso tiene una larga y |Y|=5, entonces algún punto de Y pertenece a una larga: de lo contrario todas las largas estarían en X, que aquí es la unión disjunta de dos pares proyectados. Una terna o cuádrupla en X contendría uno de esos pares, imposible. Si no hay largas, se escogerá α en una clase de torso que toque Y.

A continuación coloree los pares genuinos de la fila a con colores distintos, es decir, aplique Hall. En aw se prohíben los 8−s(w) colores de torso en w y los tres colores α,β₁,β₂, con lista de tamaño al menos 4+s(w). Si |Y|≤4, basta cuatro en todas las listas. Si |Y|=5 y el torso tiene una larga, el párrafo anterior da una lista de tamaño al menos cinco. Si |Y|=5 y no hay largas, α coincide con un color de torso en algún w de Y, lo que también da una lista de tamaño al menos cinco. En ambos casos cualquier subconjunto de hasta cuatro hojas ve al menos cuatro colores, y el conjunto de cinco al menos cinco. Las dos levantadas podrán recuperar a con β₁,β₂ sin conflicto en esa fila. Ninguna otra fila tiene levantadas.

## 2. Flujo exacto para las cinco filas vacías

Los cinco puntos restantes de A forman cinco filas idénticas de pares hacia W. Al salir de cada w están permitidos los colores no usados en el torso o en la fila a en w, y distintos de α. Escriba H(w)=1 si w∈X y 0 en otro caso, y ε(w)=1 si w ve α en el torso y 0 en otro caso. El tamaño de su lista es exactamente 5+s(w)+H(w)+ε(w), porque la fila a añadió un color precisamente en Y, y ese color es distinto de α y de todos los colores que veía w en el torso.

Conecte una fuente a cada w con capacidad cinco, cada w a sus colores permitidos con capacidad uno, y cada color distinto de α al sumidero con capacidad cinco. Para S⊆W, n=|S|, sea M_c(S) el número de puntos de S que ven el color c en el torso o en los pares pintados de la fila a; M⁰_c(S) cuenta sólo el torso. El criterio de corte para un flujo de valor 45 es exactamente

    Σ_{c≠α} min(5,n−M_c(S)) ≥ 5n.

En efecto, fijados los vértices S en el lado de la fuente, la contribución mínima de un color al corte es el menor de su capacidad y el número de sus aristas desde S. Los arcos de fuente a W∖S contribuyen 5(9−n). Un flujo integral produce un grafo bipartito sobre exteriores y colores, de grado cinco en cada exterior y grado a lo sumo cinco en cada color. Por König sus aristas se pueden colorear con cinco índices. Asigne un índice a cada una de las filas vacías. En cada exterior aparecen todos los índices, y en cada índice un color no se repite. Se obtiene la coloración de los pares reales. Añada el punto a de nuevo a las levantadas de colores β₁,β₂ y dé α al sexteto.

Usaremos dos formas del mismo corte. Escriba H(S), s(S), ε(S) para las sumas en S. En la forma de pérdida, basta y es equivalente comprobar

    Σ_{c≠α} (n−5−M_c(S))₊ ≤ s(S)+H(S)+ε(S).                 (P)

Esto se obtiene restando de las listas la pérdida por truncar cada capacidad a cinco. En la forma dual, equivalente porque hay 14 colores distintos de α y min(5,n−M)=5−(M−(n−5))₊, es

    Σ_{c≠α} (M_c(S)−(n−5))₊ ≤ 5(14−n).                     (D)

Los tamaños n≤5 cumplen (P) sin pérdida. Para los demás, siempre H(S)≥n−5, pues |X|≥4 y W tiene nueve puntos.

## 3. Torso con m<15

Use colores individuales por línea de torso; elija α distinto de las marcas, ocupado o libre. No hay caso sin largas en m<15. La fila a añade como máximo cinco incidencias al conjunto de todas las clases. Para n=6, la suma de los excesos sobre el umbral uno antes de añadir esa fila está acotada por p+2t+3q=36−t−3q; con la fila es a lo sumo 40, pues t+q≥1. Para n=7, el exceso sobre dos antes de la fila es a lo sumo t+2q≤12, y al final a lo sumo 17. Para n=8 es a lo sumo q+5≤11, y para n=9 a lo sumo cinco. Estas cuatro cotas son respectivamente ≤40,35,30,25, como pide (D). Las cotas t+2q≤12 y q≤6 vienen de p≥0.

## 4. Torso con m≥15 y U≥14

Precoloree ambas proyecciones con colores diferentes. Es posible colorear el resto vorazmente, primero las largas y luego los pares: cada punto toca como máximo cuatro largas; una larga ve a lo sumo doce otras largas y además a lo sumo dos pares precoloreados. Un par ve en total como máximo catorce otras líneas, pues cada extremo está en a lo sumo ocho líneas de torso. Parta clases no unitarias hasta que aparezcan los quince colores, conservando la separación de las marcas. Elija cualquier α distinto de las dos marcas. Así cada clase de torso cubre al menos dos exteriores.

Si n=6, sólo se pierde por colores ausentes en S. Cada uno de ellos contiene alguna línea de torso íntegra en D=W∖S, de tamaño tres; hay como máximo tres líneas allí, por unicidad de pares. El excedente paga esta pérdida: H(S)≥1 y s(S)≥2. En efecto, si hay tres o más largas, a lo sumo una está íntegra en D; si hay exactamente dos, U≥14 exige dos cuádruplas y ambas tocan S; con menos de dos no se alcanza U≥14.

Para n=7, cada clase de torso cubre al menos dos puntos, de donde (2−M_c(S))₊≤M⁰_c(D). Sumando, la pérdida en (P) es ≤8|D|−s(D)=16−s(D); por otro lado s(S)+H(S)≥U−s(D)+2≥16−s(D).

Para n=8,9, se tiene

    Σ_{c≠α} (M_c(S)−2)₊ ≤ 44+n−U−H(S)−ε(S) ≤ 49−U ≤ 35.

Para la primera desigualdad, la suma de los M_c(S) es 9n−s(S)−H(S)−ε(S): cada punto ve sus colores de torso, más uno nuevo en Y, menos α si lo ve. Reste 28 y añada la suma de (2−M_c(S))₊, que por la misma cota de cobertura anterior no excede 8|D|−s(D). Para la segunda desigualdad use H(S)≥n−5. Para todo 0≤M≤n, la cuerda entre 2 y n da (M−(n−5))₊≤[5/(n−2)](M−2)₊, una desigualdad inmediata por tramos. Por tanto el lado izquierdo de (D) es a lo sumo 35·5/6≤30 si n=8 y 35·5/7=25 si n=9.

## 5. Torso disperso, U≤13

Las posibilidades son q=0,t≤4 o q=1,t≤1. Use colores distintos para las t+q largas y la paleta disjunta de k=15−t−q≥11 colores para los pares de torso. Se tiene p−2k=6−t−4q≥1. Coloree inicialmente los pares por suma módulo nueve en un etiquetado de W. Si ambas marcas son pares, dé a sus cuatro puntos etiquetas 0,1 y 2,3 respectivamente para que los dos colores sean distintos. Cuando alguna marca es una larga, la separación ya está garantizada por las dos paletas y por los colores individuales de las largas.

Equilibre las clases de pares sólo hasta que todas tengan tamaño al menos dos, manteniendo separadas las dos marcas que puedan ser pares. Si una clase receptora tiene r≤1 aristas, hay donante de tamaño d≥3 porque p>2k. La unión de ambas clases, que son emparejamientos, se descompone en caminos y ciclos alternantes. Hay al menos d−r caminos con una arista extra del donante. Intercambiar los colores a lo largo de cualquiera de esos caminos transfiere una arista neta al receptor. Si a lo sumo una de las dos clases contiene una marca, como máximo un camino contiene una marca; al haber al menos dos, elija uno que no la toque. Si ambas clases contienen marca, entonces r=1. Puede elegir un donante sin marca si existe. En caso contrario el donante con la otra marca es el único de tamaño≥3, de modo que p≤d+1+2(k−2) exige d≥4 (en realidad ≥4 basta). Hay al menos tres caminos con exceso donante y como máximo dos contienen marcas. El intercambio que no toca marcas disminuye en uno la suma de déficits bajo dos; no crea uno en el donante. Se llega al coloreo pedido.

Elija α en una clase de pares distinta de las dos marcas. Dicha clase cubre al menos cuatro exteriores y consta de pares no levantados. Si no hay largas, se puede exigir que la clase toque Y: entonces |X|=4 y seis pares sobre X dejan como máximo tres clases de al menos dos pares enteramente en X; hay al menos k−2≥9 clases de pares sin marca. Esta es la elección exigida por Hall en la primera fila.

Compruebe (P) usando sólo cobertura de torso para acotar pérdidas; la fila a únicamente puede reducirlas. Para n=6, cada clase de pares cubre al menos cuatro puntos y lo mismo una cuádrupla; sólo una terna entera en D puede producir pérdida, a lo sumo uno, pagado por H(S)≥1. Para n=7, clases de pares y cuádrupla cubren al menos dos puntos de S; una terna puede perder a lo sumo uno, sólo si contiene el par de D, y hay a lo sumo una. H(S)≥2. Para n=8, las clases de pares y cuádrupla cubren al menos tres puntos de S; las pérdidas son a lo sumo cuatro, una por terna que contiene el único punto de D (a lo sumo cuatro ternas por punto). H(S)≥3 y ε(S)≥3 porque α está en al menos cuatro puntos. Para n=9, sólo las ternas dan pérdidas, como máximo t≤4, y H(S)≥4. Esto termina todos los cortes y la demostración.

Sólo se usan Hall, König, integridad de flujo, unicidad de pares, coloreo voraz y caminos alternantes. No se usa censo, EFL para órdenes menores ni la nota de levantadas en filas distintas. La comprobación adjunta verifica únicamente las cotas numéricas empleadas en el texto.
