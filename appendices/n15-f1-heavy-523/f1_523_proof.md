# Un quinteto: tres pesadas (5,2,3) y hasta dos solitarias

**Proposición.** Un espacio lineal sobre 15 puntos con único quinteto `A`, otras líneas de tamaño a lo sumo cuatro y exactamente tres filas pesadas `(5,2,3)` tiene un coloreado propio de las líneas con 15 colores. Las dos filas restantes pueden tener cero o una alzada, y se permiten largas puras arbitrarias.

Se usa la representación exterior y el criterio de flujo de `f1_533_proof.md`. La fila de cinco no contiene pares genuinos. Las otras dos tienen a lo sumo seis y cuatro genuinos, respectivamente. Buscamos una misma variante que distinga los colores de alzada dentro de las tres filas y permita dos matchings de selecciones genuinas compatibles: sin colores de alzada de su propia fila y sin repetir una selección `(privada,color)` entre filas. Tras retirar esos matchings, es suficiente la cota uniforme `Σ_c min(2,d_c(T))≥2|T|+2` para todos los conjuntos `T` de tamaño al menos dos; se trata el tamaño uno por el grado residual mínimo de tres. Así, luego de reservar las capacidades de color para las solitarias, un flujo integral conserva dos selecciones por privada. Se completa la coloración mediante la columna ficticia y la factorización descrita en `f1_544_proof.md`. Las alzadas conservan sus colores proyectados y el quinteto recibe el color 15.

Para cada corte, el presupuesto de retiradas es `min(|T|,6)+min(|T|,4)` y no se pueden retirar más de dos incidencias por color. El auditor obtiene el umbral mínimo de borrados necesario para que el corte falle según la misma fórmula de pérdida de `f1_544_proof.md`; omite los cortes automáticos y vuelve a filtrar por el presupuesto concreto en los dos conjuntos genuinos. La criba usa resistencia de una fila a perder una opción por privada y asignación individual para la otra, cuando los cortes son automáticos. Se prueba la resistencia de las listas por empaquetamiento de soportes dentro de cada corte, tal como en `f1_533_proof.md`. La búsqueda exacta posterior no presupone resistencia: enumera los dos matchings e inspecciona los cortes restantes. Una violación durante una retirada parcial no puede desaparecer con más borrados. Se reutilizan las respuestas exactas únicamente para la misma variante y las mismas listas activas.

El grupo inicial de cinco se reduce por los automorfismos exteriores certificados. En su órbita, el programa guarda transportes `t_x` del representante al grupo `x`. Si un generador `g` envía `x` a `y`, `t_y^{-1} g t_x` estabiliza el grupo inicial; se conserva un subconjunto de estos estabilizadores y se comprueba explícitamente su acción sobre las líneas y el grupo inicial. Es suficiente cubrir un representante para el grupo de dos bajo tales estabilizadores. Se incluyen para ese representante todos los grupos finales de tres compatibles, sin ordenar tamaños distintos. Las marcas no se repiten y las privadas son disjuntas dentro de cada fila. El testigo se transporta por la simetría: no se presume que el banco de variantes sea invariante.

## Replay

Desde `bank-533.txt` de `f1_533_proof.md` y con automorfismos comprobados:

```
python3 f1_verify_523_extra_v1.py < bank-533.txt > bank-523-v1.txt
python3 f1_verify_523_extra_v2.py < bank-523-v1.txt > bank-523-v2.txt
g++ -O3 -Wall -Wextra -std=c++17 f1_523.cpp -o f1-523
./f1-523 2 125 0 f1_exterior_automorphisms.txt 3 < bank-523-v2.txt
./f1-523 2 330 125 f1_exterior_automorphisms.txt 3 < bank-523-v2.txt
./f1-523 2 655 330 f1_exterior_automorphisms.txt 3 < bank-523-v2.txt
./f1-523 2 1050 655 f1_exterior_automorphisms.txt 3 < bank-523-v2.txt
./f1-523 2 1900 1050 f1_exterior_automorphisms.txt 3 < bank-523-v2.txt
./f1-523 2 4919 1900 f1_exterior_automorphisms.txt 3 < bank-523-v2.txt
```

Si un tramo no cabe en el tiempo disponible, puede partirse más: los rangos son de base cero con extremo derecho excluido, y los contadores se suman. Se agregan 96 y 32 variantes verificadas. El último suplemento cambia solo el núcleo 1509; en el recibo se sustituyó el tramo que lo contiene por su replay con el banco final. No cambia el banco de ningún otro núcleo. Los seis tramos cubren 4.919 núcleos, 54.428 grupos iniciales de cinco y 28.389 representantes, con cero fallos. La etiqueta `PAIRS` cuenta esos grupos iniciales, no pares ni clases de isomorfismo.
