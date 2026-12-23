# W9 P=12, min s=2, tres cuádruplas del torso

Nota privada para auditoría. Sea W el conjunto de nueve exteriores del sexteto único A de un espacio lineal de quince puntos sin otras líneas mayores que cuatro. El torso es la proyección de las líneas con al menos dos exteriores; cada par se cubre exactamente una vez. Denote P,t,q sus cantidades de pares, ternas y cuádruplas, s(w)=t_w+2q_w y b(w) las levantadas por w. Un bloque puro no se levanta. Una cuádrupla de torso siempre es pura.

**Proposición.** Si P=12, q=3 y min s=2, existe un coloreo propio con quince colores, para cualquier número de anclas pesadas. Es analítica. No se afirman aquí las franjas q=0,1,2 con min s=2. El replay es únicamente un control independiente de la geometría y de las cotas locales.

## 1. Geometría

La unión de tres cuádruplas en un torso de nueve puntos tiene al menos 12−3=9 puntos. Para alcanzar nueve, cada pareja de cuádruplas se corta en un punto, los tres cortes son distintos por inclusión-exclusión y se cubre W. Cada cuádrupla comprende dos puntos privados y dos puntos de intersección. Una terna no puede contener un punto de intersección de dos cuádruplas: sus otros dos puntos tendrían que estar ambos entre los dos privados de la tercera y su par ya está cubierto. Así cada terna elige un privado de cada cuádrupla. Por P=12,q=3 se tiene t=2. Si las dos ternas fueran disjuntas, todos los privados estarían cubiertos, dando s≥3. Por linealidad en esta banda se cortan en un privado y entonces dejan sin cubrir a exactamente su compañero privado x en esa cuádrupla. Es el único bajo s=2. Los cuatro privados de las otras dos cuádruplas tienen s=3 y q_w=1. Todos los demás exteriores tienen s≥4.

El grafo F de pares proyectados tiene doce aristas. En x su grado es cinco; fuera de x tiene grado a lo sumo tres. Cada exterior s=3 tiene grado tres, de donde al menos dos de sus aristas de F están fuera de la estrella de x.

## 2. Fusiones compatibles para cualquier representante pura de α

El torso tiene m=17 bloques, así que se necesitan dos fusiones al reservar un bloque puro para α. Dos pares se pueden fusionar cuando son disjuntos en W y no son levantadas de la misma ancla. Excluya el bloque reservado de α si es un par. Para cualquier par no incidente a x, los grados de sus extremos son ≤3, por lo que como máximo cuatro de los otros once pares lo tocan. Al menos siete son disjuntos y, de ellos, como máximo tres comparten su ancla original. Después de la exclusión del par α, cada par no incidente a x restante tiene, pues, al menos tres compañeros compatibles. De los siete pares no incidentes a x quedan por lo menos seis. El grafo de compatibilidades tiene al menos seis vértices de grado ≥3, y por tanto tiene un matching de dos aristas: si no, sus aristas se cortarían dos a dos y formarían una estrella o un triángulo, lo que permite a lo sumo un vértice de grado ≥3.

Haga las dos fusiones del matching y dé colores individuales a las restantes clases. Se obtiene un precoloreado de quince colores que es propio en W y respeta las anclas de las levantadas, con α reservado para A y un bloque puro prescrito.

## 3. Remate de listas

En cada ancla a, p(a) cuenta sus levantadas y Q(a) suma sus tamaños proyectados menos uno por levantada. El grafo bipartito de pares genuinos tiene grados 9−p(a)−Q(a) y 6−b(w) en la fila a y columna w, respectivamente. Tras el torso, la lista por genuino aw tiene tamaño al menos 6+s(w)−p(a)+ε(w), con ε indicador de α en w. Si se pintó la columna x completa, las demás listas pierden a lo sumo δ(a) colores, donde δ(a)=1 si hubo genuino en esa fila por x; el grado de la fila baja en exactamente δ(a). Así el criterio BKW basta si las desigualdades

s(w)+Q(a)+ε(w)≥3 y s(w)+b(w)+ε(w)≥p(a)+δ(a)

valen en todos los genuinos restantes. Sin columna precoloreada, δ=0.

Una fila que tenga p=4 y genuino levanta cuatro pares de F disjuntos y tiene un único genuino. Si no existe tal fila omitiendo x, se aplica BKW sin precolorear genuinos. α debe cubrir x, y quizá algún alto crítico w con s(w)=3,b(w)=0 hacia el que existe un genuino de una fila p=4. Hay como máximo un alto así: si dos fueran críticos, al menos cinco pares de F tocarían a esos dos puntos de grado tres, todos sin levantar. Quedarían a lo sumo siete pares levantados, insuficientes para dos filas p=4 con genuino. Se necesita una sola línea pura para α: la cuádrupla por x si no hay alto crítico, o el bloque que contiene el par xw si lo hay (puro, porque b(w)=0). Ahora el umbral de fila vale incluso si hay vacías por x, y el umbral de columna vale por la protección de x y del único posible alto crítico. BKW termina.

Si existe una fila p=4 omitiendo x, sus cuatro pares levantados son cuatro de los siete no incidentes a x. Es la única tal fila omitiendo x. Use α en la cuádrupla pura por x y pinte la columna x completa por Hall: todas las listas tienen al menos cinco opciones, y si hay seis genuinos hay además alguna lista de seis o más (toda fila genuina distinta de la omisora tiene p≤3). En el resto, s≥3. Un alto w con s=3,b=0 no puede recibir un genuino de otra fila p=4: ésta tendría que levantar al menos tres pares fuera de x (como máximo uno toca x), con lo cual las dos filas consumen todos los siete pares fuera de x, pero al menos dos de éstos tocan w y no pueden levantarse. Tampoco puede recibir tal genuino de una fila p=3 con δ=1: ésta, para tener genuino tanto hacia x como hacia otro w, levanta al menos dos pares fuera de x. Con los cuatro de la fila p=4, quedarían a lo sumo uno sin levantar fuera de x, insuficiente para los al menos dos por w. El resto de las aristas satisface p+δ≤3 o ya tiene s+b≥4. Las dos desigualdades se cumplen sin descontar ninguna pérdida de otra columna, y concluye BKW.

Además, q≥4 es imposible en cualquier torso W9: cuatro cuádruplas con intersecciones por parejas a lo sumo uno tendrían unión de tamaño al menos 16−6=10. Como esto es una desigualdad de inclusión-exclusión truncada, vale también si hay intersecciones triples.

Referencia: O. V. Borodin, A. V. Kostochka y D. R. Woodall, *List edge and list total colourings of multigraphs*, teorema 3, https://doi.org/10.1006/jctb.1997.1780. El script `replay.py` verifica el torso fijo, la aritmética de Hall y controles de exclusión; no se necesita para ninguna inferencia de la prueba.
