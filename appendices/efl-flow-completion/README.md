# Problema 19 de Erdős: un criterio de coloración por flujo y emparejamientos

Nicolás Iglesias García, 24 de diciembre de 2026.

Resultado parcial, válido para órdenes arbitrarios bajo las hipótesis enunciadas. No reclama prioridad, no cierra el caso general de n=15 ni resuelve el problema 19 completo.

## 1. Enunciado y reducción a pares completos

Una familia lineal de líneas sobre n puntos es una familia de subconjuntos en la que cada par de puntos pertenece a lo sumo a una línea. Una coloración propia da colores distintos a las líneas que se cortan. El objetivo de EFL es una coloración con a lo sumo n colores.

Llamamos largas a las líneas de tamaño al menos 3. Fijadas las largas, basta tratar el espacio completado: se añade una 2-línea por cada par de puntos no contenido en una larga y que aún no es una 2-línea. La linealidad se conserva. Una coloración del completado se restringe a cualquier elección de los pares originales, y el completado mismo es una de esas elecciones. Por tanto, para una familia fija de largas, colorear el completado equivale a poder colorear todas las elecciones de pares. No implica que una elección de pares parcial que sí se colorea extienda su coloración al completado. En el sentido usual de hipergrafo simple, las líneas singleton pueden quitarse y devolverse al final: en cada punto hay a lo sumo n−1 líneas de tamaño al menos dos, por lo que al menos un color queda libre allí. Una línea vacía, si se admite, no causa conflictos; n≥1.

## 2. Criterio de flujo

Supónganse 0≤t<n y una coloración propia de todas las largas con una paleta reservada de t colores, posiblemente con colores vacíos. Para cada color i, sea A_i el conjunto de puntos cubiertos por sus largas y W_i su complemento. Para cada punto v, sea a_v el número de largas que lo contienen y sea B_v la suma de |L|−1 sobre esas largas. Por linealidad, B_v es exactamente el número de vecinos que v pierde en el grafo P de pares del espacio completado. Así, d_P(v)=n−1−B_v. Si usamos p_v pares incidentes en v para completar los colores reservados, queda grado n−1−B_v−p_v. Para terminar el grafo residual por Vizing con la paleta separada de n−t colores basta que p_v≥k_v, donde k_v=max(0,t−B_v).

Construir el flujo bipartito siguiente:

- Cada punto v demanda k_v unidades.
- El arco v→i tiene capacidad 1 y existe si v∈W_i.
- Cada color i tiene capacidad total max(0,|W_i|−t).

Si el flujo satura todas las demandas, el espacio completado admite n colores. Es una condición suficiente, no necesaria. Para t=0 el flujo no tiene demandas y basta Vizing. Si las largas ya son todas las líneas y se conocen n colores, no se necesita reservar una paleta residual en absoluto.

### Lema de matching parcial

En un grafo simple, si cada vértice de X tiene grado al menos |X| (en todo el grafo disponible, no necesariamente en X), existe un matching que satura X. En caso contrario, toma un matching que cubra el máximo de X y un x∈X descubierto. Todo vecino de x tiene pareja, o se podría añadir una arista. La pareja debe pertenecer a X, o se podría intercambiar la arista de esa pareja por una arista desde x, aumentando el número de puntos de X cubiertos. Distintos vecinos tienen parejas distintas, todas en X\{x}, así que d(x)≤|X|−1, contradicción. Para X vacío se toma el matching vacío.

### Prueba del criterio

Usa un flujo integral (todas las capacidades son enteras). Procesa los colores i en cualquier orden. Sea X_i el conjunto de puntos asignados a i que antes de este paso aún no recibieron k_v pares. En el grafo de pares libres sobre W_i, todo v∈X_i ha perdido a lo sumo B_v pares por las largas y a lo sumo k_v−1 pares por los colores anteriores. Dado que k_v>0, B_v+k_v=t. Por tanto

```text
 d(v) ≥ |W_i|−1−B_v−(k_v−1) = |W_i|−t ≥ |X_i|   si X_i no es vacío.
```

El lema satura X_i con un matching. Da a esas aristas el color i. No cortan las largas del color i porque ambos extremos están en W_i, y el matching evita choques entre pares del mismo color. Los pares ya usados se retiran. Un par puede satisfacer por adelantado la demanda de su otro extremo. Un punto v termina con al menos k_v pares: si no hubiera alcanzado su cuota al final, habría recibido un par en cada uno de los k_v colores distintos asignados, contradicción. El grafo restante tiene grado máximo ≤n−t−1; por Vizing usa a lo sumo n−t colores de una paleta disjunta. Los t colores siguen reservados aunque alguno no se llegue a usar. No contamos dos veces ninguno de ellos.

### Chequeo fraccional suficiente

Sea δ_v=B_v−a_v (no negativo). Para v fuera de A_i se tiene t−a_v>0. Reparte k_v uniformemente entre sus t−a_v colores disponibles. Ningún arco supera 1 porque B_v≥a_v. La capacidad de color se cumple si, para todo i que se quiera chequear por esta cota,

```text
 Σ_{v∈W_i} min(1,δ_v/(t−a_v)) ≥ t.
```

En efecto, cada sumando es 1 menos la carga fraccional en ese arco. La desigualdad implica |W_i|≥t y deja la carga ≤|W_i|−t. Si un color tiene carga cero, no necesita pasar esta cota, aun si |W_i|<t. La integralidad convierte cualquier flujo fraccional factible en uno integral con el mismo valor.

## 3. Corolario: largas todas triples y d-regulares

**Enunciado.** Si el conjunto de largas consta de triples lineales y cada punto del espacio pertenece a exactamente d triples, entonces n≥9d−3 basta para colorear con n colores, con cualquier elección de pares sobrantes. Para d=0 se entiende n≥1. No se exige regularidad al grafo de pares después de omitir algunos; sólo a los triples de la instancia.

Para d=0, Vizing. Para d≥1, el grafo de intersección de los triples tiene grado máximo ≤3(d−1). Hajnal–Szemerédi da una coloración equitativa de los nd/3 triples con t=3d−2 colores. Así cada clase cubre a lo sumo 3 ceil(nd/(3t)) ≤ nd/t+3 puntos, porque los triples de una clase son disjuntos. En los casos d=1 (t=1, B_v=2) y d=2 (t=4, B_v=4), no hay peticiones y se aplica directamente el criterio: n≥3 si d=1 y n≥5 si d=2, por linealidad. En particular, el corolario vale bajo la hipótesis pedida en ambos casos. Para d≥3, t<n bajo n≥9d−3 y δ_v=d, a_v=d. Basta (n−|A_i|)d≥t(t−d). De la cota de |A_i| se obtiene

```text
 (n−|A_i|)d ≥ n d (t−d)/t − 3d.
```

Como 3d/(t−d)≤3 y n≥9d−3≥t(t+3)/d, se tiene n d/t ≥ t+3d/(t−d), que da la desigualdad exigida. Nótese que t(t+3)/d=9d−3−2/d.

## 4. Ejemplo conectado con 43 puntos

En Z/43Z toma L_x={x,x+1,x+3} para cada x. Las seis diferencias dirigidas entre los elementos de {0,1,3} son ±1, ±2, ±3 y son distintas: cada par de puntos aparece en a lo sumo un triple. Todos los puntos tienen d=3 y el núcleo es conectado porque todo par consecutivo está en un triple. Colorea los triples con comienzos 0≤x≤41 por x mod 7 y da a L_42 un octavo color. Dos triples que se cortan tienen comienzos que difieren en ±1, ±2 o ±3 módulo 43. Dentro de 0..41 ninguna diferencia entera permitida (-41..41) es múltiplo no nulo de 7; los valores ±42 no entran en ese rango. Luego la coloración es propia.

Aquí t=8, B_v=6 para todo v y k_v=2 para todo v: no hay ningún punto sin peticiones. Cada color cubre como máximo 18 puntos. Así (43−|A_i|)·3≥75>40=8(8−3), por lo que el criterio se cumple. El script construye el flujo y las aristas y comprueba el residuo directamente. Usa Vizing como último paso teórico; no calcula esa última coloración de pares.

## 5. Límite comprobable: Fano más siete puntos

Toma las siete rectas del plano de Fano en siete puntos y añade siete puntos sin largas, completando los pares. Las siete rectas son dos a dos secantes, así que una coloración larga obliga t≥7, con una recta por cada color ocupado. En los siete puntos del núcleo B_v=6; fuera de él B_v=0. La demanda total es 14t−42. Para 7≤t≤11, la capacidad total es t(14−t)−21, inferior a la demanda porque t²>21. Para t=12 o 13, la capacidad de cada color ocupado es cero y los t−7 colores vacíos aportan en total (t−7)(14−t), inferior a la demanda. t=14 queda fuera del supuesto t<n, y su red de todos modos tiene capacidad cero. Por tanto, el criterio no puede probar este caso con ninguna paleta larga. El espacio sí es 14-coloreable, por ejemplo por el transporte de núcleo de 7 puntos de Hindman (coloración partida; Varadarajan §8.1). También se puede partir en los dos bloques de siete: los siete colores de Fano se reservan para los dos bloques, se colorea el K_7 exterior con ellos y el K_{7,7} entre bloques con siete colores nuevos mediante suma módulo 7. El fallo es del criterio, no de EFL.

## 6. Reproducción y fuentes

Guardar `check_flow_completion.py` junto a esta nota. Con Python 3, sin dependencias externas ni datos privados:

```sh
python3 check_flow_completion.py
```

La salida comprueba el ejemplo conectado; prueba 240 instancias sintéticas generadas con semilla fija (207 con flujo y residuo comprobado, 33 sin flujo), y rechaza la geometría Fano + siete exteriores con t=7..14. Estos ensayos no sustituyen la demostración ni una auditoría independiente. Los casos sin flujo no son contraejemplos. El criterio no llega por sí solo a la brecha entre los órdenes pequeños y KKKMO. La literatura y la prioridad del criterio no se han revisado exhaustivamente.

El control separado usa NetworkX 3.4.2, un flujo por simplex de redes y un matching ponderado de Edmonds, sin reutilizar las rutinas del script principal. En un entorno de Python 3.11 o superior:

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install networkx==3.4.2
python3 check_independent.py
```

Este control reproduce el ejemplo de 43 puntos con 12 asignaciones y órdenes, rechaza Fano + siete exteriores para t=7..14, y comprueba el residuo en 69 flujos factibles de 320 instancias sintéticas nuevas. También comprueba el redondeo en 7.992 pares (n,d). Como el script principal, no implementa la última coloración de Vizing.

La estrategia de colorear las líneas largas, extender clases por emparejamientos y terminar el grafo de pares con Vizing o Fournier ya aparece en Jackson, Sethuraman y Whitehead. Su Teorema 3.1 tiene hipótesis distintas sobre el grado del hipergrafo de líneas largas y su coloración. Esta nota presenta una condición suficiente por flujo y su corolario regular sin atribuirse la estrategia anterior.

- Jackson, Sethuraman y Whitehead, *A Note on the Erdős–Faber–Lovász Conjecture*, Teor. 3.1: https://webspace.maths.qmul.ac.uk/b.jackson/hypSUBMITTED.pdf
- KKKMO, Annals (EFL para n suficientemente grande): https://annals.math.princeton.edu/2023/198-2/p02
- KKKMO, texto completo, §2 y Teor. 4.5 para la arquitectura de cobertura con matchings y el paso residual: https://arxiv.org/html/2101.04698v3
- Kierstead y Kostochka, prueba de Hajnal–Szemerédi: https://kostochk.web.illinois.edu/docs/2008/cpc08k.pdf
- Varadarajan, preprint, §8.1 para la extensión de Hindman: https://zenodo.org/records/24848505/files/EFL_n13_n14_SIDMA.pdf
