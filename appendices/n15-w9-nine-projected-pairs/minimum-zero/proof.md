# W9: con nueve pares proyectados no hay un exterior de excedente cero

Nota privada para auditoría. Sea W el conjunto de nueve exteriores de un espacio lineal de quince puntos con un único sexteto A, sin otra línea de tamaño mayor que cuatro. El torso en W se obtiene proyectando todas las líneas que tienen al menos dos puntos de W; cada par de W queda cubierto una sola vez. Escriba P,t,q para los números de pares, ternas y cuádruplas proyectados, y s(w)=t_w+2q_w, donde los subíndices cuentan incidencias en w.

**Proposición.** Si P=9, entonces s(w)≥1 para todo w. Se excluye sólo la subbanda P=9 con s mínimo cero (sin restricción en el número de anclas pesadas); no se cierra P=9 con s mínimo uno o mayor, ni el residual 2+ pesadas.

## Prueba

Si s(x)=0, x no toca ninguna terna ni cuádrupla. Sus ocho pares son bloques del torso, y el noveno par es una arista yz entre otros dos exteriores. Por tanto, los seis puntos de W fuera de {x,y,z} tienen grado de pares uno. Cada uno tiene (t_w,q_w)=(2,1), la única solución no negativa de 2t_w+3q_w=7. En y,z el grado de pares es dos, así que sus tipos son (3,0) o (0,2), las dos soluciones de 2t_w+3q_w=6.

Si k de y,z son de tipo (0,2), contar incidencias en las cuádruplas da 4q=6+2k. Para k∈{0,1,2}, sólo k=1 hace la suma múltiplo de cuatro; así q=2 y, por t+2q=9, t=5. Esto fuerza también m=P+t+q=16. Intercambie los nombres de y,z si hace falta: z está en las dos cuádruplas y y en ninguna. Las dos cuádruplas se cortan sólo en z y sus otros vértices forman dos tripletas disjuntas que particionan W fuera de {x,y,z}. Toda terna evita x y z, y puede tomar a lo sumo un punto de cada tripleta porque cada par interno ya pertenece a su cuádrupla. Toda terna debería, pues, contener y. Esto es imposible: hay cinco ternas, pero t_y=3.

La exclusión antecede al problema de colores: no se requiere ejecutar la fusión de la arista extra, el paso de Hall ni BKW que se habían contemplado para la subbanda.

## Replay independiente y controles

Ejecute `python3 replay.py` con Python 3 (sin librerías de terceros); compare con `replay-receipt.txt`. La reducción por simetría fija x=0 y yz={1,2}. Sobre los 27 pares que no son bloques-pares, el script toma, para q=0,1,2,3,4, todas las familias de q cuádruplas con pares disjuntos y después busca una cobertura exacta por ternas. Cada paso de la búsqueda de ternas fija un par todavía descubierto y prueba todas sus ternas admisibles. Las cinco cuentas terminaron con cero soluciones. La prueba de arriba no depende de la búsqueda.

Los controles positivos construyen las doce ternas afines en F₃² y retiran tres o cuatro ternas que pasan por (0,0), respectivamente. El primero tiene P=9 y mínimo s=1; el segundo tiene P=12 y mínimo s=0. Ambos son detectados como realizables y confirman que la exclusión requiere las dos propiedades a la vez. El verificador rechaza omitir o duplicar una terna en cada testigo.
