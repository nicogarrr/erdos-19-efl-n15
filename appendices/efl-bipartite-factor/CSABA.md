# Problema 19 de Erdős: cota de Csaba para el factor bipartito

Complemento a la [nota del factor bipartito](https://github.com/nicogarrr/erdos-19-efl-n15/blob/c8aa8706ce94a6495e362a5c52b9ed7050ad5466/appendices/efl-bipartite-factor/README.md). Se sustituye sólo el lema que asegura el grado del factor; se conservan el corte equilibrado, el coloreado por listas de Galvin y el remate de Vizing. Csaba es el antecedente directo. No se reclama prioridad ni el cierre general del problema 19.

## Cota suficiente

En un espacio lineal de orden par n, si todas las líneas de tamaño al menos 3 son triples y cada punto está en exactamente d≥3 triples, sean

```
m = n/2, t = 3d−2, k = d−2,
M = floor(d+1/2+sqrt(d ln(2n))).
```

Basta para una coloración EFL que

```
m ≥ 2M  y  2k ≤ m−M+sqrt(m(m−2M)).
```

Equivalentemente: si m≥2M, pon q=2k−m+M; entonces basta que q≤0 o que `4km ≥ (M+2k)^2`. Esta última desigualdad por sí sola junto con m≥2M da una versión más simple pero no equivalente en general. El criterio previo, m≥2M+k, implica el nuevo: M≥d>k y por tanto q≤k−M<0. Esto compara los umbrales suficientes como funciones de (n,d). No implica que haya instancias fuera de alcance del flujo por peticiones o que no puedan obtenerse factores mediante cortes más precisos.

## Justificación

El corte equilibrado de la nota auditada deja un grafo simple bipartito de los pares no usados por triples, con m puntos por lado y grado mínimo al menos m−M. En el Teorema 1(I) de Csaba, la función `(δ+sqrt(2δ−1))/2` crece para δ≥1/2. Como m≥2M, usar δ≥1−M/m da un factor generador de grado al menos `floor((m−M+sqrt(m(m−2M)))/2)`. Si la cota es ≥k, se extrae un k-factor: cada bipartito regular de grado positivo tiene un matching perfecto por Hall (cuéntense aristas desde un subconjunto a sus vecinos), y se quitan sucesivamente matchings hasta dejar grado k. El piso no cambia la comparación con k entero. Si q≤0, el requisito de raíz es automático; si q>0, al elevar al cuadrado la diferencia es `m(m−2M)−q^2 = 4km−(M+2k)^2`.

La hipótesis implica n≥4M≥4d>t. Los triples tienen una coloración voraz con t colores porque cada triple toca a lo sumo 3(d−1) triples distintos. Para cada par del factor se excluyen como máximo 2d colores reservados, así las listas tienen tamaño al menos k. Galvin colorea el factor y el grafo restante tiene grado n−1−2d−k=n−t−1. Vizing usa hasta n−t colores, todos fuera de la paleta reservada. Añadir pares ausentes y restringir al final no cambia el argumento; rige también la salvedad de singletons de la nota pública. No se afirma nada para orden impar, núcleos de grado irregular ni rangos de tamaños mezclados.

## Testigos de mejora de la cota numérica bipartita

Toma n=18s y traslada, en Z/n, las ternas `{0, 2i−1, 4s+4i}` para i=1,...,s. Sus tres diferencias positivas `2i−1`, `4s+4i`, `4s+2i+1` son menores que n/2 y forman tres listas sin repeticiones ni cruces (impares bajos, pares, impares altos). Por tanto las diferencias dirigidas son todas distintas y cada par aparece a lo sumo en un triple. Cada vértice está en 3s triples distintos; la diferencia 1 conecta todo el núcleo.

- s=9: `(n,d,M,k)=(162,27,39,25)`. El factor garantizado tiene grado ≥28; la cota publicada pediría n≥206 y la de flujo regular n≥240.
- s=20: `(n,d,M,k)=(360,60,80,58)`. El factor garantizado tiene grado ≥80; la cota publicada pediría n≥436 y la de flujo regular n≥537.

De hecho, toda la familia con s≥20 cumple la cota de Csaba. Con d≥60 y m=3d, `ln(12d)/d` decrece y `1+1/(2d)+sqrt(ln(12d)/d) ≤ 1+1/120+sqrt(7/60) < 7/5`, pues ln(720)<7. Entonces M≤7d/5, m−M≥8d/5, y la raíz es al menos `sqrt(3/5)d > 2d/5`. Resulta un factor de grado ≥d, suficiente para k=d−2. La cota elemental no se cumple para n=6d porque M≥d+2, i.e. `4M+2(d−2)>6d`.

## Reproducción

Copia [`check_csaba_threshold.py`](check_csaba_threshold.py) en un directorio de trabajo y descarga en el mismo directorio el ayudante de la nota anterior al commit fijado. Con Python 3, `curl` y `sha256sum`:

```sh
curl -fsSL https://raw.githubusercontent.com/nicogarrr/erdos-19-efl-n15/c8aa8706ce94a6495e362a5c52b9ed7050ad5466/appendices/efl-bipartite-factor/check_bipartite_factor.py -o check_bipartite_factor.py
printf '%s  %s\n' '3f65294c863d30ba0d468f22c18e1e904ce7c9c8faee5af5cfe3d8efede02779' check_bipartite_factor.py | sha256sum -c -
python3 check_csaba_threshold.py
```

El replay usa acotaciones racionales de la exponencial para M y raíz cuadrada entera para el factor garantizado. En ambos ejemplos construye el factor de forma directa mediante traslaciones impares no prohibidas (100 desplazamientos impares válidos en s=20) y comprueba la coloración por listas y los grados residuales. Los 2.025 y 10.440 pares reservados dejan grados 82 y 181. La construcción concreta no necesita invocar el algoritmo de Csaba; el teorema basta para todos los grafos en el rango. No se ejecuta Vizing, ni se afirma separación entre métodos. En el régimen n/d→c constante, d→∞, el umbral suficiente simple satisface `(M+2k)^2/(4k)=(9/4+o(1))d`; por tanto cualquier c>9/2 pasa al crecer d, frente a c>6 para la cota elemental. Esto no es una cota asintótica general para EFL.

- Béla Csaba, Teorema 1: https://arxiv.org/html/0708.0202v2
- Nota auditada con corte, Galvin y Vizing: https://github.com/nicogarrr/erdos-19-efl-n15/blob/c8aa8706ce94a6495e362a5c52b9ed7050ad5466/appendices/efl-bipartite-factor/README.md
- Galvin: https://kostochk.web.illinois.edu/math581/galvin.pdf
