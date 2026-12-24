# Problema 19 de Erdős: terminación por un factor bipartito

24 de diciembre de 2026.

Resultado parcial para órdenes pares bajo las hipótesis enunciadas. No reclama prioridad ni resuelve el problema 19 completo. Se usa una construcción distinta del flujo sobre peticiones; no se afirma que separe los dos criterios.

## 1. Enunciado

Sean n par y d≥3. En un espacio lineal de n puntos, supóngase que todas las líneas largas (de tamaño al menos 3) son triples y que cada punto está en exactamente d triples. Cada par de puntos está en a lo sumo un triple. Escribimos

```text
 t = 3d−2,      k = t−2d = d−2,
 M = floor(d+1/2+sqrt(d ln(2n))).
```

Si **n≥4M+2(d−2)**, las líneas, incluyendo los pares, admiten una coloración propia con n colores. Los pares pueden omitirse: se prueban primero todos los pares no contenidos en triples y luego se restringe la coloración. Las líneas singleton, si se admiten y la familia es simple, pueden añadirse al final con algún color libre en su punto, porque allí concurren a lo sumo n−1 líneas de tamaño al menos 2. Para d=0 basta Vizing, y para d=1,2 la misma separación de paletas funciona sin factor: una coloración de las largas con t=3d−2 colores deja el grafo de pares de grado n−1−2d≤n−t−1. El rango de comparación de este escrito sólo considera d≥3 y n par.

## 2. Dos piezas

**Corte equilibrado.** En el grafo simple de los pares contenidos en triples, el grado es exactamente 2d: las d ternas de un punto aportan dos vecinos distintos cada una, sin repeticiones. Empareja arbitrariamente los n puntos y, de forma independiente en cada pareja, sortea cuál va a cada lado. Ambos lados tienen m=n/2 puntos. Fijado v y condicionado el lado de v, el número Y_v de vecinos prohibidos que caen en el lado opuesto es una suma de constantes y como máximo 2d Bernoulli independientes. Una pareja ajena que contiene dos vecinos prohibidos aporta exactamente 1; si contiene uno, su contribución esperada es 1/2. La pareja de v puede aportar hasta 1, dando esperanza total ≤d+1/2. Con h=sqrt(d ln(2n)), la desigualdad de Hoeffding da

```text
 Pr[Y_v > d+1/2+h] ≤ exp(−h²/d)=1/(2n).
```

Si no hay sumandos aleatorios, el suceso es imposible. La cota vale sin condicionar también, y por unión hay algún corte para el que todos los Y_v≤floor(d+1/2+h)=M. Aquí la igualdad del redondeo se usa sobre un Y_v entero; no se resta una unidad de M tras aplicar la desigualdad. En dicho corte, el grafo bipartito de pares no pertenecientes a triples tiene grado mínimo ≥m−M.

**Factor.** Si un grafo bipartito con m vértices por lado tiene grado mínimo ≥(m+k)/2 y 0≤k≤m, existe un subgrafo generador k-regular. El criterio de corte del flujo con capacidades k desde la fuente y hacia el sumidero, y capacidad 1 en las aristas, exige, para X e Y en partes opuestas,

```text
 e(X,Y) ≥ k(|X|+|Y|−m).
```

Es inmediato si |X|+|Y|≤m. Por simetría toma x=|X|≤y=|Y| y pon z=m−y. Entonces 0≤z<m/2 y x>z. Tenemos e(X,Y)≥x((m+k)/2−z). La diferencia con k(x−z) es lineal en k. En k=0 es x(m/2−z)≥0; en k=m es z(m−x)≥0. Así se cumplen todos los cortes, y el flujo integral da el k-factor. No se requiere que todo el grafo bipartito sea regular. Este lema elemental también queda comprendido en el resultado de Csaba sobre factores regulares en grafos bipartitos equilibrados (Teorema 1); aquí se incluye una prueba directa del caso usado.

## 3. Coloreado

Reserva exactamente t=3d−2 plazas de color para los triples. El grafo de intersección de los triples tiene grado máximo ≤3(d−1), pues cada uno de los tres puntos pertenece a otras d−1 ternas. Se colorea por voraz con t colores. Los triples incidentes en un punto usan d colores distintos. Para cada par sobrante uv, su lista de colores reservados que no chocan con ningún triple por u ni v excluye a lo sumo 2d colores; tiene por tanto longitud ≥t−2d=k. No hace falta que las clases de los triples sean equitativas.

La desigualdad del enunciado equivale a m≥2M+k, de donde m−M≥(m+k)/2 y existe el factor bipartito de la sección 2. Por el teorema de Galvin, ese factor se colorea por listas con los colores reservados, ya que su grado máximo es k y cada lista tiene al menos k colores. Todos los pares del factor se retiran del residuo de pares. Cada punto recibió exactamente k pares. El grado residual es exactamente n−1−2d−k=n−t−1 en el completado. Vizing permite colorear el residuo con los n−t colores no reservados. No se cuenta ninguna plaza dos veces y la hipótesis implica t<n. La paridad de n se usó en el corte de dos partes iguales y en el factor generador; no se extrapola esta prueba a n impar.

## 4. Rango exacto de comparación con n≥9d−3

La comparación es entre dos condiciones suficientes, no entre conjuntos de instancias ya conocidos por todos los métodos. Para d≥3, n par y 3|(nd) (condición necesaria para nd/3 triples), el criterio nuevo certifica más allá de aquel umbral exactamente cuando

```text
 n ≤ 9d−4,
 H = floor((n−6d+4)/4) ≥ 0,
 ln(2n) < (H+1/2)^2/d.
```

En efecto, n≥4M+2(d−2) equivale a floor(1/2+sqrt(d ln(2n)))≤H. La desigualdad logarítmica es estricta. Para un d fijo esto permite enumerar exactamente los n admisibles en la franja; no hace falta aproximar un logaritmo de máquina cerca de un punto de corte. Algunas salidas: d=10, sólo n=84; d=12, n=100,102,104; d=18, pares de 144 a 158; d=30, pares de 232 a 266. No hay ningún n admisible en esta franja para 3≤d≤9, ni para d=11. El script reproduce la comparación con cotas racionales de la serie de exp. Estas condiciones aritméticas no afirman por sí solas la existencia de un packing para cada (n,d) posible.

En particular, n=8d satisface la condición nueva para todo d≥18 y no satisface n≥9d−3. Para d=18 se evalúa H=10 y basta ln(288)<(10.5)^2/18. Si d≥19, el lado derecho de la prueba logarítmica es al menos (d/2+1)^2/d=d/4+1+1/d. En d=19 ya es mayor que ln(304); la diferencia con ln(16d) crece, porque su derivada es 1/4−1/d²−1/d>0 para d≥19. En la escala de d y n comparables, la condición pasa de 9d−3 a aproximadamente 6d+O(sqrt(d ln n)), con la restricción de paridad indicada.

## 5. Familia conectada y reproducción

Para cada s≥6, n=24s y d=3s. En Z/nZ toma todas las traslaciones de

```text
 {0, 2i−1, 6s+4i},     1≤i≤s.
```

Las diferencias positivas 2i−1, 6s+4i y 6s+2i+1 están en tres conjuntos disjuntos y sin repetición: el primero es de impares pequeños, el segundo de pares y el tercero de impares grandes. Todas son menores que n/2. En consecuencia las diferencias dirigidas de las ternas base son únicas entre todas las ternas base; ningún par de puntos puede repetirse en las traslaciones. Cada punto está en tres traslaciones por terna base, de modo que d=3s. Todo par consecutivo está en alguna traslación de la primera terna, luego el núcleo es conectado. Nótese n=8d: el criterio bipartito cubre esta familia y queda por debajo de la cota numérica suficiente n≥9d−3 del trabajo anterior. Esto no separa los dos criterios. De hecho, el criterio por flujo anterior también certifica esta familia si se reserva una paleta de 7s colores para los triples. Se compara únicamente la cota numérica n≥9d−3, no lo que puede lograr el flujo con otra coloración de los triples.

En esta familia puede verse el factor sin azar: entre los pares e impares, hay exactamente 4s vecinos prohibidos en el lado opuesto por punto. Cada desplazamiento impar permitido da un matching perfecto de pares a impares, y desplazamientos distintos dan aristas distintas. Elige k desplazamientos. El script construye y valida una coloración de los triples por voraz y una coloración por listas del factor usando el argumento de núcleo estable de Galvin. Comprueba directamente que no hay choques y que el residuo tiene el grado esperado. No ejecuta Vizing para el último grafo, que queda cubierto por el teorema. Con Python 3 y sin dependencias externas:

```sh
python3 check_bipartite_factor.py
```

Los casos reproducidos son (n,d,t,k)=(144,18,52,16), 864 triples, 1.152 pares reservados, grado residual 91; y (240,30,88,28), 2.400 triples, 3.360 pares reservados, grado residual 151.

El control separado usa NetworkX 3.4.2 y comprueba los cortes de 245 grafos de hasta cuatro vértices por lado que satisfacen la hipótesis con k>0. Para los casos cíclicos obtiene factores con flujo push–relabel y comprueba coloraciones por listas distintas de las del script principal. El caso de s=1 sólo comprueba la construcción, no la mejora de umbral. En un entorno de Python 3.11 o superior:

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install networkx==3.4.2
python3 check_independent.py
```

## Fuentes y alcance

- Hoeffding, *Probability Inequalities for Sums of Bounded Random Variables*: https://www.tandfonline.com/doi/abs/10.1080/01621459.1963.10500830
- Csaba, *Regular spanning subgraphs of bipartite graphs of high minimum degree*, Teorema 1: https://arxiv.org/html/0708.0202v2
- Galvin, *The List Chromatic Index of a Bipartite Multigraph*, igualdad entre grado máximo e índice cromático por listas en grafos bipartitos: https://kostochk.web.illinois.edu/math581/galvin.pdf
- KKKMO, *A proof of the Erdős–Faber–Lovász conjecture*, §2 y Teor. 4.5 (Vizing y método asintótico): https://arxiv.org/html/2101.04698v3
- Jackson, Sethuraman y Whitehead, *A Note on the Erdős–Faber–Lovász Conjecture*, antecedente de reservar colores para largas y completar el grafo residual: https://webspace.maths.qmul.ac.uk/b.jackson/hypSUBMITTED.pdf
- Criterio anterior (comparación n≥9d−3): https://github.com/nicogarrr/erdos-19-efl-n15/blob/547a802dbb5364e80df82bb239e31d8818e1467a/appendices/efl-flow-completion/README.md

No se ha hecho un cotejo exhaustivo de prioridad. No se afirma que estén cubiertos los grados cercanos a (n−1)/2 ni la brecha asintótica general.
