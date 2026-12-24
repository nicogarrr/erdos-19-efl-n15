# Problema 19 de Erdős: factor con demandas no uniformes para órdenes impares

Complemento a la [nota del factor bipartito para órdenes pares](https://github.com/nicogarrr/erdos-19-efl-n15/blob/c8aa8706ce94a6495e362a5c52b9ed7050ad5466/appendices/efl-bipartite-factor/README.md). Este resultado parcial cubre algunos órdenes impares con triples regulares. No elimina la paridad para un conjunto de hipótesis común ni para una paleta t dada: construye una paleta t par, por lo que el déficit k es par, y exige desigualdades adicionales.

## Enunciado suficiente

Sea un sistema lineal de orden impar n cuyas líneas largas son triples y en el que cada punto toca exactamente d≥3 triples. Completa el grafo de pares si faltan pares y restringe al final. Para

```
m = (n−1)/2,    t = 3d−(d mod 2),     k = t−2d,
ℓ = menor entero positivo impar con 3ℓ ≥ k−1,
M = 1+floor(d+k/2+1/2+sqrt(d ln(2n))),
```

basta que

```
nd > 3(3d−2)(ℓ−1),
n−3ℓ ≥ max(k,4d+2),
m−M ≥ k,
4(k−1)m ≥ (M+2k−1)^2.
```

Entonces existe una coloración propia con n colores. En particular k≥2 y es par. Las mismas condiciones dejan t<n. Se pueden añadir singletons simples al restringir, como en la nota par.

## Clase impar, matching y asignación de déficit

Hay nd/3 triples; la selección voraz de un triple disjunto elimina a lo sumo 3d−2 de los disponibles, incluido él mismo. La primera desigualdad permite ℓ selecciones. Llámese A a su unión y W al complemento. Los ℓ triples reciben el color f y ningún otro triple lo recibe. Los otros triples se colorean vorazmente con t−1≥3d−2 colores, ya que un triple toca a lo sumo 3(d−1) otros. Así A tiene 3ℓ puntos, impar, y W es par.

El grafo de pares libres en W tiene grado mínimo ≥|W|−1−2d≥|W|/2. Tiene un matching perfecto: si uno máximo dejase u y v fuera, no habría vecinos sin emparejar; por cada arista emparejada, u y v suman a lo sumo dos incidencias a sus extremos o se podría aumentar el matching. La suma de sus grados sería ≤|W|−2, una contradicción. Se colorea ese matching con f, lo cual no choca con los triples de color f en A. Se quitan esas aristas de los pares disponibles. Ahora a un punto de A hay que darle k pares nuevos y a uno de W, k−1; así cada punto termina con k pares coloreados además de sus d triples.

## Corte de tamaños m y m+1

Se fuerzan k puntos de W al lado grande y k−1 puntos de A al pequeño. Hay suficientes por las hipótesis. Los restantes de A se agrupan en parejas dentro de A, y los restantes de W dentro de W: en A restamos un impar de un impar y en W un par de un par. Cada pareja se reparte por una moneda independiente. El lado grande tiene un punto más y k más puntos de W. La suma de las demandas coincide porque es k por punto menos un descuento de uno por cada punto en W; la diferencia es k−k=0.

Cada punto tiene 2d vecinos prohibidos por triples. Una vez fijado su lado, los puntos forzados del lado contrario son a lo sumo k y pueden elevar en k/2 la esperanza respecto de d; su propia pareja, si no era forzado, puede elevarla en 1/2. Las demás parejas aportan determinísticamente 0 o 1 si contienen 0 o 2 vecinos, y una Bernoulli independiente si contienen uno. Hay a lo sumo 2d sumandos aleatorios. Por Hoeffding, la probabilidad de rebasar d+k/2+1/2+sqrt(d ln(2n)) para ese punto es ≤1/(2n), también cuando no hay monedas efectivas. La unión es ≤1/2, así que existe un corte donde nadie rebasa el piso entero de esa cota. Retirar el matching previamente coloreado puede quitar a lo sumo un vecino más por punto; M incluye exactamente ese margen. En el bipartito de pares libres que cruza el corte, cada punto pierde a lo sumo M vecinos de la parte contraria.

## Factor con demandas k y k−1

En un bipartito de lados m,m+1 con a lo sumo M vecinos ausentes hacia el lado contrario por punto, sean las demandas D_v∈{k−1,k} con sumas iguales en los lados. Para todo X,Y de partes opuestas el corte de flujo pide e(X,Y)≥D(X)+D(Y)−S, donde S es cada suma total. El corte es simétrico. Intercambia las partes si hace falta para que x=|X|≤y=|Y|; sea r el tamaño del lado de Y y z=r−y. La demanda del corte es ≤kx−(k−1)z y e(X,Y)≥x(r−M−z). Basta ver que

```
x(r−M−k) + (k−1−x)z ≥ 0.
```

Si x≤k−1, los dos sumandos son no negativos por r−M≥m−M≥k. Si x≥k, al sustituir z≤r−x se obtiene la cota inferior `x²−(M+2k−1)x+(k−1)r`, no negativa por `4(k−1)r≥4(k−1)m≥(M+2k−1)^2`. La integridad del flujo da un subgrafo con demanda exacta. Usar aquí el tamaño real r evita perder un punto por cada lado. La condición preliminar `4(k−1)(m+1)≥(M+2k)^2` también bastaba, pero es más restrictiva: el nuevo margen es 2M+3 mayor.

## Listas y última paleta

Cada lista del factor pierde como máximo 2d colores por los triples. Las aristas con algún extremo en A no pierden ninguna plaza adicional por f, ya presente allí; sus listas tienen tamaño ≥k. Las aristas W–W pierden a lo sumo una plaza adicional compartida, así sus listas tienen tamaño ≥k−1. Las listas satisfacen `|L(uv)|≥max(D_u,D_v)`. El teorema de Borodin, Kostochka y Woodall las colorea con esa cota local. Galvin por sí solo no basta aquí: el factor puede tener grado máximo k mientras las listas W–W pueden tener tamaño k−1. Junto al matching de W se consumen k pares en cada punto, todos dentro de los t colores reservados. Queda el grafo de pares de grado n−t−1; Vizing lo colorea con los n−t colores no reservados.

## Tres casos conectados y reproducción

Los ejemplos vienen de las traslaciones de `{0, 2i−1, 4s+4i}`, i=1,...,s, en Z/n con n impar y n>16s. Las diferencias positivas están en tres listas disjuntas sin repeticiones (impares bajos, pares, impares altos) y son menores que n/2. Las diferencias dirigidas tampoco se repiten. Así los triples son lineales, d=3s y el núcleo es conectado por la diferencia 1. Casos (n,d)=(179,21),(203,24),(1029,147). Cada ejemplo está por debajo de la cota numérica suficiente 9d−3. Los tres también pasan el [criterio de flujo por peticiones](https://github.com/nicogarrr/erdos-19-efl-n15/blob/547a802dbb5364e80df82bb239e31d8818e1467a/appendices/efl-flow-completion/README.md): cada órbita de triples tiene grado de incidencia 3 y su grafo de conflictos tiene grado máximo a lo sumo 6. Una partición equitativa en siete colores por órbita, con paletas disjuntas, reserva t=7s y deja al menos n−3 ceil(n/7) puntos libres por color. En los tres casos se verifica `(3/4)(n−3 ceil(n/7))≥7s`, que es la condición suficiente del flujo con esa paleta. Son ejemplos de extensión del método de factor al orden impar, no de separación entre métodos, ni cierran ningún orden completo. La condición de cuadrado tiene holgura 40,76 y 1095 respectivamente. En el régimen n/d→c>49/8 con d→∞, la condición de cuadrado y las otras tres se cumplen eventualmente; esto describe el alcance de las desigualdades, no un nuevo resultado asintótico de existencia. Pippenger y Spencer ya dan índice cromático `(1+o(1))d` para triples lineales d-regulares cuando d crece (rango fijo, grado uniforme y codegree a lo sumo 1). Para d suficientemente grande esto permite usar t≤2d y terminar directamente con Vizing en cualquiera de las dos paridades. La aportación aquí es una condición explícita con recibos finitos.

Copia [`check_odd_factor.py`](check_odd_factor.py) a un directorio de trabajo. Con Python 3.11 o posterior, `curl` y `sha256sum`:

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install networkx==3.4.2
curl -fsSL https://raw.githubusercontent.com/nicogarrr/erdos-19-efl-n15/c8aa8706ce94a6495e362a5c52b9ed7050ad5466/appendices/efl-bipartite-factor/check_bipartite_factor.py -o check_bipartite_factor.py
printf '%s  %s\n' '3f65294c863d30ba0d468f22c18e1e904ce7c9c8faee5af5cfe3d8efede02779' check_bipartite_factor.py | sha256sum -c -
python3 check_odd_factor.py
```

El script reconstruye triples, matching, corte, factor integral, umbrales de lista y grados residuales. Incluye aritmética racional para el redondeo y obtiene coloraciones de listas explícitas y verificadas en los tres casos. En la prueba general las garantiza BKW. No ejecuta Vizing.

- Borodin, Kostochka y Woodall, *List Edge and List Total Colourings of Multigraphs*: https://doi.org/10.1006/jctb.1997.1780 . Resumen que explicita la cota local bipartita: https://experts.illinois.edu/en/publications/list-edge-and-list-total-colourings-of-multigraphs/ .
- Hoeffding: https://www.tandfonline.com/doi/abs/10.1080/01621459.1963.10500830 .
- Nota par con antecedente JSW y remate Vizing: https://github.com/nicogarrr/erdos-19-efl-n15/blob/c8aa8706ce94a6495e362a5c52b9ed7050ad5466/appendices/efl-bipartite-factor/README.md .

- Pippenger y Spencer, *Asymptotic behavior of the chromatic index for hypergraphs*, Teorema 1.1: https://doi.org/10.1016/0097-3165(89)90074-5 .
