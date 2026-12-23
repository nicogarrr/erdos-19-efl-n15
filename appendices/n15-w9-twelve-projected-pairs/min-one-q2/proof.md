# W9 P=12, mínimo s=1, dos cuádruplas proyectadas

Nota privada para auditoría. Sea W el conjunto de nueve exteriores del único sexteto A en un espacio lineal de quince puntos sin otras líneas de tamaño mayor que cuatro. El torso es la proyección a W de todas las líneas con al menos dos exteriores. Cuenta P pares, t ternas y q cuádruplas. Sea s(w)=t_w+2q_w y b(w) el número de levantadas por w. Una línea de torso es pura si no tiene ancla original.

**Proposición.** Si P=12, q=2 y min_W s=1, las líneas se pueden colorear con quince colores, sin restricción en las pesadas. No se afirman los casos P=12/min s=1 con q=0 o 1, ni min s=2. El censo se limita al torso; no se censan levantamientos ni coloraciones.

## 1. Lema certificado del leave

Fije x con s(x)=1. Su terna única se fija como 078, x=0, y sus seis pares proyectados con 1,…,6. Llame estrella a esos seis pares, y F a los seis pares adicionales. Como P=12, t+2q=8 y t=4. El replay verifica:

- Hay dos formas de F: un C₆ sobre los seis vecinos de x, o un P₆+K₂ sobre los ocho exteriores distintos de x.
- En cualquiera de los dos casos, s(w)≥3 para todo w≠x. Los puntos con s(w)=3 fuera de x están entre 1,…,6. Cualesquiera dos de esos puntos son incidentes, entre ambos, a por lo menos tres pares de F.

La certificación recorre los C(27,6)=296.010 leaves etiquetados en 485 órbitas del estabilizador de la estrella y de 078 (permutaciones independientes de 1,…,6 y 7,8). Verifica que las órbitas son disjuntas y cubren el dominio. Para cada representante borra los pares fijados, fuerza dos cuádruplas disjuntas por pares y busca todas las descomposiciones en ternas de los pares restantes mediante cobertura exacta. Sólo las dos formas se realizan: C₆, 60 leaves y 120 descomposiciones; P₆+K₂, 360 leaves y 720 descomposiciones. El replay verifica literalmente las coberturas y las propiedades de s y de los pares incidentes. Se ejecutan controles con ambos leaves positivos, un leave extra K₄ ausente y mutaciones de cobertura.

## 2. A lo sumo dos exteriores que proteger, además de x

Sea p(a) el número de levantadas de una ancla a y Q(a) la suma de los tamaños proyectados menos uno por levantada. Sus soportes son disjuntos. Con p=4, si existe algún genuino en la fila, las cuatro levantadas son binarias y sólo queda un genuino. Sea δ(a)=1 si ax es genuino y 0 si no; se coloreará toda la columna de x primero, de modo que tras ello la lista de un genuino aw con w≠x pierde a lo sumo δ(a) y el grado de la fila baja en la misma cantidad.

Para α, el color del sexteto, pida cubrir x y los exteriores w≠x con s(w)=3,b(w)=0 que sean genuinos de una fila p(a)+δ(a)≥4. Los w de este segundo tipo se llaman críticos. Una fila p=4 que tenga genuino fuera de x tiene δ=0, y levanta al menos tres pares de F (a lo sumo uno de sus pares levantados está en la estrella). Una fila p=3 con δ=1 y algún genuino adicional levanta al menos dos pares de F: con menos, tres soportes disjuntos cubrirían al menos ocho puntos y ax sería su único genuino. Tal fila tiene a lo sumo dos genuinos adicionales, pues sus tres soportes ya cubren al menos seis puntos. Todas las filas que originan puntos críticos levantan, así, al menos dos pares de F. Filas distintas no comparten pares proyectados.

Si hay dos puntos críticos distintos, por el lema al menos tres pares de F tocan uno de ellos; ninguno de esos pares está levantado porque ambos puntos tienen b=0. Quedan a lo sumo tres pares de F levantados, por lo que no pueden existir dos filas que originen puntos críticos. Esa única fila tiene a lo sumo dos genuinos adicionales si es p=3, y sólo uno si es p=4. Así hay a lo sumo dos críticos, en todos los casos.

Todos los bloques por un crítico son puros, y cada crítico es vecino de x en el grafo de pares del torso. Si hay un crítico r, use α en el par puro xr. Si hay dos, use el par puro xr y un bloque puro por el otro crítico disjunto de ese par: ese otro tiene cinco líneas de torso, de las que como máximo dos cortan xr. Si no hay críticos, escoja cualquier bloque puro por x; existe porque en x hay siete bloques de torso y sólo seis anclas. La clase α así elegida usa uno o dos bloques puros disjuntos y cubre x y todos los críticos.

## 3. Precoloreado del torso por fusiones

Hay 18 bloques en el torso (doce pares, cuatro ternas y dos cuádruplas). Funda un par de F con un par estrella si los dos son disjuntos en W y no son dos levantadas de una misma ancla. Las fusiones deben usar pares distintos, y no se puede fusionar ningún bloque prescrito para α. Cada fusión da a la pareja un color, con los demás bloques individuales salvo la clase α. Si α tiene un solo bloque, se requieren tres fusiones. Si tiene dos, se requieren dos fusiones.

Cada par de F que no esté prescrito para α tiene al menos dos compañeros estrella: de seis se descartan hasta dos por exterior común, hasta uno por ancla común (todos los pares estrella se cortan en x) y hasta uno reservado para α (dos pares estrella no podrían estar en su misma clase disjunta). Si α tiene dos bloques, queda a lo sumo un par de F reservado y se eligen dos de los otros, con compañeros distintos por Hall. Si α tiene un bloque, ese bloque contiene x, así que ninguna de las seis aristas de F está reservada. Cada par estrella libre es compatible con al menos una arista de F: su extremo exterior toca a lo sumo dos aristas de F en ambas formas, y sólo tres aristas de F como máximo pueden compartir su ancla. La unión de las seis listas de compañeros incluye, por tanto, todos los al menos cinco pares estrella libres. Se pueden escoger tres pares de F cuyas listas, cada una de tamaño al menos dos, tengan unión de tamaño al menos tres: elija dos cualesquiera y, si su unión sólo tiene tamaño dos, añada una tercera que alcance algún otro compañero. Hall realiza esas tres fusiones. El precoloreado usa quince colores, y es propio en el torso y entre levantadas de una misma ancla.

## 4. Hall en x y BKW después

Con el torso precoloreado, la lista para un genuino aw tiene tamaño al menos 6+s(w)−p(a)+ε(w), donde ε indica α en w. En x esto es 8−p(a). Como máximo una fila genuina en x tiene p=4, pues en tal caso sus cuatro levantadas binarias tendrían que estar en los seis pares de F. Hay a lo sumo seis genuinos por x. Si hay hasta cuatro, las listas de tamaño al menos cuatro bastan; cualesquiera cinco contienen una lista de al menos cinco. Si hay seis, alguna lista tiene tamaño al menos seis: en todas las filas genuinas por x, las levantadas no tocan x y su número total es a lo sumo nueve (seis pares de F más las tres ternas que evitan x), así que alguna de las seis filas genuinas tiene p≤2. Hall pinta la columna x completa.

Para w≠x, los grados genuinos inicialmente son 9−p(a)−Q(a) en la fila y 6−b(w) en la columna. Tras resolver x, a la lista se le resta como máximo δ(a). La cota de fila se mantiene porque el grado de fila también baja exactamente δ(a) y s(w)≥3. La de columna vale por s(w)+b(w)+ε(w)≥p(a)+δ(a): s≥3, p+δ≤4 en cualquier arista restante (una fila p=4 con δ=1 no tiene otra genuina), y los únicos altos críticos que necesitaban ε=1 fueron cubiertos por α. BKW acaba.

Referencia: O. V. Borodin, A. V. Kostochka y D. R. Woodall, *List edge and list total colourings of multigraphs*, teorema 3, https://doi.org/10.1006/jctb.1997.1780. También se usa Hall. Replay: `python3 replay.py` sin dependencias externas.
