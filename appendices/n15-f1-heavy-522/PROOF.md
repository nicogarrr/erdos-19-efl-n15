# Erdős #19: un quinteto, tres filas pesadas (5,2,2), hasta dos solitarias

**Proposición.** Sea un espacio lineal de 15 puntos con un único quinteto A y todas las demás líneas de tamaño a lo sumo cuatro. Si los números de líneas de tamaño al menos tres distintas de A por sus cinco puntos son una permutación de (5,2,2,0,0), (5,2,2,1,0) o (5,2,2,1,1), existe una coloración propia de las líneas con 15 colores. Las líneas totalmente exteriores a A son arbitrarias.

## Reducción y testigos

Sea X el complemento de A. La restricción del espacio a X, conservando las intersecciones de tamaño al menos dos, es un espacio lineal de diez puntos de rango a lo sumo cuatro. Una línea no ancla contiene a lo sumo un punto de A. Si además contiene al menos dos puntos exteriores, su proyección Q a X es una línea de tamaño dos o tres; la llamamos marca. Las proyecciones dentro de una fila son disjuntas, y ninguna marca puede repetirse en dos filas. Los pares genuinos de una fila son los pares entre su punto de A y los puntos de X que no cubren sus marcas. En la fila de cinco, todas las marcas tienen tamaño dos, cubren X y no hay pares genuinos. Cada fila doble tiene a lo sumo seis genuinos. Cada una de las dos filas restantes tiene cero o una marca (solitaria).

El apéndice autocontenido 5544 verifica por aumentos la cobertura de los 4.919 núcleos usados y sus automorfismos explícitos. Cada variante es una coloración propia del espacio exterior en colores 0 a 13 y cinco colores exteriores libres distintos seleccionados por cada punto de X, con a lo sumo cuatro incidencias de selección por color. Llamamos G al grafo bipartito simple de estas selecciones (X frente a los 14 colores). Todas las marcas usan el color de su proyección. La coloración exterior del testigo se restringe a las líneas puras, por lo que, en cada punto exterior, sus colores y los de sus marcas activas no se repiten. Cualquier arista en G da un color que no choca con estos colores.

## Criterio uniforme para las dos filas restantes

Una sola variante debe distinguir los colores dentro de cada uno de los tres grupos pesados. Buscamos dos matchings genuinos, uno por fila doble, que saturan exactamente sus genuinos, evitan los colores de sus dos marcas y no comparten ninguna arista (x,c). Los dos matchings pueden usar un mismo color en puntos distintos. Los retiramos de G para obtener D. Queda grado al menos tres por punto exterior. Cada solitaria real solicita en el color de su marca una capacidad adicional; escribimos m_c para la multiplicidad de solicitudes de c (suma a lo sumo dos). Basta poder seleccionar en D exactamente dos aristas por punto exterior con a lo sumo 2−m_c por color. El flujo de fuente a X (capacidad dos), aristas de D (capacidad uno) y colores al sumidero (capacidad 2−m_c) existe si y solo si, para cada T subconjunto de X,

    suma_c min(2−m_c, d_D(c,T)) >= 2|T|.

En efecto, para un conjunto fijo T de puntos del lado fuente, la elección de cada vértice color en el corte contribuye el mínimo entre su capacidad al sumidero y sus aristas desde T; el resto de X aporta 2(10−|T|). Si |T|>=2 es suficiente exigir suma_c min(2,d_D(c,T)) >= 2|T|+2, pues las solicitudes bajan la suma a lo sumo dos. Para |T|=2, la suma inicial no se trunca (las aristas son simples) y vale al menos seis. Para |T|=1, las tres o más alternativas distintas pierden a lo sumo una alternativa con dos solicitudes: solo desaparece un color si recibió ambas. El corte vacío es trivial.

Añadimos a la selección de grado dos un vértice ficticio de solicitudes con una arista por solitaria a su color, permitiendo aristas paralelas si coincide el color. El multigrafo bipartito resultante tiene grado máximo dos, y por el teorema de König sus aristas se separan en dos matchings. Se intercambian si hace falta para que cada solicitud esté en su fila; las dos solicitudes, si existen, necesariamente están en distintos matchings. Se eliminan las aristas ficticias y los colores debajo de las marcas de esas filas, y se conservan los de los pares genuinos. El quinteto A recibe el color 14. Esto da los 15 colores en todo el espacio.

## Cómo se certifica el criterio

Para un corte T de tamaño al menos tres, sea a_i el número de colores con d_G(c,T)=i. La suma truncada inicial es a_1+2(a_2+a_3+a_4). Con r retiradas dentro de T, y a lo sumo dos en cualquier color (una de cada matching), la pérdida es a lo sumo

    s + min(a_3, floor((r−s)/2)), donde s=min(r,a_1+2a_2).

Las a_1+2a_2 unidades tienen coste uno cada una, las a_3 unidades adicionales cuestan dos cada una, y no es posible bajar la contribución de un color con grado cuatro. Se toma el primer r que podría violar la cota. El presupuesto de cada corte no supera 2 min(|T|,6), y, conocidos los dos conjuntos de genuinos U,V, no supera |T∩U|+|T∩V|. Solo se necesitan los cortes capaces de fallar con ese presupuesto.

La criba busca para una de las filas dobles un matching resistente a perder a lo sumo una opción por privada y para la otra un matching ordinario. Para verificar esa resistencia con Hall, fijamos un subconjunto de privadas T de la fila y su vecindario C después de prohibir las marcas de esa fila. Se pueden eliminar k colores de C con un borrado por privada si y solo si k de sus soportes en T son disjuntos dos a dos. Para violar Hall se necesitarían al menos |C|−|T|+1 colores eliminados. El programa resuelve esa búsqueda de conjuntos disjuntos directamente. Cuando ningún corte global puede fallar y ambas filas tienen esta combinación, los matchings compatibles existen: se elige primero el ordinario, y sus retiradas dejan un matching para la fila resistente.

Para todo perfil no cubierto por la criba, una búsqueda exacta prueba ambos matchings con la variante fijada. Se elige un genuino pendiente con menos opciones, sin repetir color en una fila ni selección en un punto exterior. La suma truncada de un corte no aumenta bajo retiradas, de modo que un corte ya insuficiente permite podar. En una hoja se comprueban todos los cortes capaces de fallar. Solo se comparte una respuesta entre solicitudes con la misma variante, colores prohibidos y conjuntos genuinos, o entre usos de los mismos dos grupos dobles cuando solo cambia el grupo de cinco y este es admisible en la variante.

## Cobertura

Los grupos de cinco tienen proyecciones disjuntas y se reducen módulo el subgrupo generado por los automorfismos exteriores verificados: se marca por búsqueda todo el grupo alcanzable desde el representante. No es necesario conocer el grupo completo. Cada extensor del representante se transporta por el automorfismo a la geometría equivalente; no se supone que el banco esté cerrado bajo automorfismos. Para cada representante se recorren los dos grupos dobles de marcas, sin marcas repetidas ni entre sí ni con el grupo de cinco. Solo se descarta la orientación redundante entre los dos grupos dobles, que son intercambiables. Las solitarias no necesitan enumeración porque el criterio de flujo cubre cualquier solicitud admisible.

Los contadores `PAIRS` y `ORBITS` cuentan grupos iniciales de cinco y sus representantes, respectivamente, no pares, perfiles completos, ni clases no marcadas de espacios. Cuando un núcleo tiene menos de nueve marcas elegibles o carece de alguno de los tamaños de grupo necesarios, no hay perfil en ese núcleo, pero el núcleo sí cuenta en `CORES`.

## Reproducción y control negativo

El apéndice adjunto conserva el ZIP original y su manifiesto. `replay.sh` comprueba sus bytes, reconstruye el banco raíz, valida las 27 variantes de este suplemento y reconstruye el banco final. `replay.sh positive` verifica todos los núcleos desde el banco final; `replay.sh negative` verifica los mismos índices desde la raíz, sin suplemento. Los recibos y las solicitudes negativas usan máscaras en el orden de marcas del propio banco, y no son contraejemplos a la proposición: son huecos del criterio con las variantes de la raíz. El generador auxiliar de variantes no es un argumento de validez: el verificador examina de forma independiente las coloraciones enteras, los cinco colores disponibles por privada y la cota cuatro.
