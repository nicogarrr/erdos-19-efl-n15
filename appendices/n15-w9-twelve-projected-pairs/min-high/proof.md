# W9 P=12 y mínimo s≥3: cierre analítico

Nota privada para auditoría. Sea W el conjunto de nueve exteriores del sexteto único A, en un espacio lineal de quince puntos sin otras líneas de tamaño mayor que cuatro. El torso es la proyección a W de todas las líneas que tienen al menos dos exteriores; cubre cada par de W exactamente una vez. Denote por P,t,q sus números de pares, ternas y cuádruplas, por b(w) las levantadas por w y por s(w)=t_w+2q_w el excedente, donde t_w,q_w son las incidencias en w. Un bloque puro no se levanta a A.

**Proposición.** Si P=12 y s(w)≥3 para todo w, hay un coloreo propio de las líneas con quince colores, sin restricción sobre las pesadas. El argumento es analítico. No cierra P=12 con mínimo s=1 o 2.

## 1. Geometría del leave y del remate

En el grafo F de los pares proyectados, d_F(w)=8−2t_w−3q_w=8−2s(w)+q_w. Como q_w≤⌊s(w)/2⌋, si s(w)≥3 entonces d_F(w)≤3. Si q=0 todos los grados son pares y por tanto ≤2, incompatible con la suma de grados 24. Si q=1 hay exactamente cuatro vértices impares, los de la cuádrupla única; los otros cinco grados son pares. La suma sería ≤4·3+5·2=22, también imposible. Luego q≥2. Como t+2q=8, hay a lo sumo cuatro cuádruplas y m=20−q bloques totales en el torso.

En un ancla a, p(a) cuenta sus levantadas y Q(a) suma sus tamaños proyectados menos uno por levantada. Cada ancla con p=4 que tenga un par genuino tiene sus cuatro levantadas proyectadas a pares disjuntos: si una fuera terna los soportes cubrirían los nueve exteriores. Esa fila tiene exactamente un genuino. Como hay doce pares proyectados, hay a lo sumo tres filas de ese tipo.

Reserve α para A. En un precoloreado propio del torso que respete también las anclas de las levantadas y que use α sólo en bloques puros, la lista del genuino aw tiene tamaño al menos 6+s(w)−p(a)+ε(w), donde ε indica α en el torso por w. Los grados de a y w en el grafo de genuinos son 9−p(a)−Q(a) y 6−b(w). La lista domina ambos si

s(w)+Q(a)+ε(w)≥3 y s(w)+b(w)+ε(w)≥p(a).

La primera es automática; la segunda sólo puede pedir α en un exterior w con s(w)=3,b(w)=0 al que apunte un genuino de una fila p=4. Hay a lo sumo tres puntos que proteger. Todo bloque por uno de esos puntos es puro. Si hay uno, tome un bloque por él; si hay dos, el bloque que contiene su par; si hay tres, tome B por dos de ellos y, si B no cubre al tercero, añada un bloque puro por el tercero disjunto de B. Existe porque el tercero tiene exactamente cinco bloques incidentes (grado de torso 8−s=5) y a lo sumo |B|≤4 de ellos cortan B. Si no hay nada que proteger, use una cuádrupla pura como clase de α. Por tanto quedan prescritos uno o dos bloques puros disjuntos para α.

## 2. Precoloreado por fusiones compatibles

Sobre las doce aristas de F construya un grafo de compatibilidad: dos aristas son adyacentes si no se cortan en W y no son ambas levantadas de una misma ancla. Cada arista de F corta a lo sumo cuatro de las otras once, por subcubicidad de F. De las al menos siete disjuntas, como máximo tres están levantadas en su misma ancla, porque p≤4. El grafo de compatibilidad tiene grado mínimo al menos cuatro.

Si la clase α consta de un bloque, quite de este grafo ese bloque si es un par. Queda grado mínimo ≥3 en al menos once vértices, así que hay matching de tamaño tres. Si α consta de dos bloques, quite los pares correspondientes: queda grado mínimo ≥2 en al menos diez, así que hay matching de tamaño dos. La cota elemental usada es que δ(G)≥k y |V(G)|≥2k implican un matching de tamaño k. Si el mejor matching tuviera r<k, habría dos vértices no casados x,y, todos sus vecinos estarían casados, y en cada arista del matching la suma de las adyacencias desde x e y sería a lo sumo dos, pues tres o más darían un camino aumentante de longitud tres. Resultaría d(x)+d(y)≤2r<2k, contradicción.

Si α tiene un bloque, faltan m−15=5−q≤3 fusiones. Si tiene dos, su identificación ya ahorra un color y faltan m−16=4−q≤2. En cada caso tome las fusiones necesarias de su matching: cada pareja de bloques recibe un color propio, y todo bloque restante, salvo la clase α prescrita, recibe otro color individual. La compatibilidad asegura un precoloreado propio tanto en W como en las levantadas de cada ancla. Ya se justificaron ambas cotas de listas, así que el teorema de Borodin, Kostochka y Woodall colorea el grafo de pares genuinos directamente. No se precolorea ningún genuino antes de BKW ni se descuentan pérdidas de columna.

Referencia: O. V. Borodin, A. V. Kostochka y D. R. Woodall, *List edge and list total colourings of multigraphs*, teorema 3, https://doi.org/10.1006/jctb.1997.1780. El replay adjunto sólo repite controles aritméticos y del lema elemental de matching. Ningún paso de la prueba depende del replay.
