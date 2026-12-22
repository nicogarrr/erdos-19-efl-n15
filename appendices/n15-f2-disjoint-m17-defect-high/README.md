# Erdős #19: 17 transversales y algún privado de defecto 4 o 5

## Veredicto editorial

**Aceptado para el predicado exacto:** espacio lineal de 15 puntos, tamaño máximo de línea 5, exactamente dos quintetos disjuntos A y B y, fuera de ellos y del torso W, exactamente 17 triples A–B–W como únicas líneas de tamaño al menos 3. El torso W es arbitrario, se permiten centros repetidos y algún privado de A∪B tiene defecto 4 o 5. La prueba da una coloración con 15 colores, sin completabilidad a un cuadrado latino ni EFL menor.

El corte aceptado por separado para privados de defecto máximo 3 y este corte son complementarios. Juntos cubren m=17 sin restricción de defecto privado bajo el resto de ese predicado (mismas anclas disjuntas, torso y exclusión de otras largas exteriores). No cierran F2, no cubren anclas secantes ni dan crédito a triángulo o V6. El manuscrito original de esta banda se conserva intacto.

### Pasos analíticos comprobados

- **Torso y γ.** El defecto de cada extremo marcado paga su prohibición. Las largas se pintan con colores distintos libres, y los umbrales para K5, estrella, K2,2 y prisma no cambian. Para reservar γ, se puede comenzar en el único W de defecto cero, si toca la larga de γ: hasta seis vecinos precoloreados y cuatro del mismo W, como máximo. En los otros vértices afectados el grado de conflicto es a lo sumo once y bastan los doce colores que evitan γ. La excepción 4×4 pinta dos parejas de matchings con dos paletas de cuatro y usa un noveno color para la transversal excepcional.
- **Privado de defecto 5.** Si las tres AB fuera de su estrella forman triángulo de centro opuesto en `r`, la segunda reserva debe recaer en `b0≠r`. Si ningún singleton distinto sirve, se usa un hub con al menos dos hojas B. La lista de `ab0` se refuerza por el doble solape; tras fijar `ar` fuera de una posible terna común, la lista de `ab0` conserva cuatro colores y permite completar la estrella.
- **Privado de defecto 4 y último hub.** Una lista de `a` de tamaño tres es suficiente. Hall lo cierra por ganancia de ancla o mediante un testigo distinto de los privados reservados que retiene un color ausente en las listas del otro lado.
- **Final AB de cuatro índices.** Se separa un matching suplementario M cuyos pares tienen exactamente un extremo reservado. Los índices ordinarios 1–3 aportan a lo sumo dos arcos salientes; el índice 4 añade como máximo uno y sólo en un extremo reservado. Las aristas de índice 4 tienen hasta tres arcos salientes por su extremo no reservado. Cada lista es mayor que su grado saliente y el matching estable de cada inducido es un núcleo. El original busca coloraciones de AB; el comprobador independiente ejecuta los índices, las preferencias locales y los pasos de núcleo.

## Reproducción local

Verificado con Python 3.10.12, sin paquetes externos ni modo optimizado (los controles usan `assert`). En `original/` están los cinco auxiliares exactos con sus nombres de importación; no se ejecutan sus programas principales ni hacen falta sus certificados JSON. El comprobador usa `independent.py`, auxiliar propio incluido para que el ZIP sea autosuficiente. No importa código del productor. El trazado añade contadores sin editar el guion archivado.

```sh
sha256sum -c SHA256SUMS
python3 original/check_disjoint17_high.py > receipt-reproduced.json
cmp original/disjoint-17-high-receipt.json receipt-reproduced.json
python3 independent17_high.py > independent-reproduced.json
cmp independent17_high.json independent-reproduced.json
python3 replay_scope17_high.py > scope-reproduced.json
cmp replay_scope17_high.json scope-reproduced.json
```

## Alcance de los controles

- Recibo original: 57.102 controles literales, con 24.273 muestras de omisión, 24.087 reemplazos compatibles y 8.742 ejecuciones de los 282 casos dirigidos por cada uno de los 31 torsos. Generar casos en un 4×4 no es lo mismo que activar su rama de nueve colores: esa rama se ejecutó 31 veces. Las 57.102 geometrías con torso son distintas con las etiquetas fijadas, sin tomar cocientes de isomorfismo. No es un censo.
- El trazado registra 5.744 reservas γ, 358 con un W de defecto cero en la larga y 2.635 triángulos de centro opuesto con privado de defecto 5, de los cuales 1.569 reservan α en un hub. No apareció una unión de tres colores que forzara una exclusión final. El original no ejecuta la orientación de cuatro índices.
- El comprobador independiente completa 21.328 coloraciones, verifica 2.239.440 dueños de par y cubre 62 ramas directas de nueve colores, 1.214 reservas γ, 181 últimos hubs libres con lista de `a` de tamaño tres y 19.964 finales AB con cuatro índices, en 103.037 pasos de núcleo.

El manifiesto `SHA256SUMS` permite cotejar originales y archivos de auditoría byte por byte. Las pruebas analíticas y las ejecuciones de control son afirmaciones distintas.
