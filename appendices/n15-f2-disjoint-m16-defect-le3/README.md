# Erdős #19: 16 transversales con defectos privados hasta tres

## Veredicto editorial

**Aceptado para el predicado exacto:** espacio lineal de 15 puntos, tamaño máximo de línea 5, exactamente dos quintetos disjuntos A y B y, fuera de ellos y del torso W, exactamente 16 triples A–B–W como únicas líneas de tamaño al menos 3. El torso W es arbitrario, se permiten centros repetidos y **cada privado de A∪B aparece en dos o más transversales**, es decir, tiene defecto a lo sumo 3. La prueba da una coloración con 15 colores sin exigir completabilidad a un cuadrado latino. Este paquete no cubre privados de defecto 4 o 5, anclas secantes, otras largas exteriores, triángulo, todo F2 ni V6.

### Pasos analíticos comprobados

- **Reservas enlazadas en K5.** El primer color reservado está en una transversal del segundo hub que no puede tocar a la hoja compartida elegida. El segundo está en una transversal del tercero y se protege en el primero si su hoja también incide allí. Si incide en los tres hubs, la hoja tiene defecto 3, lo que paga la restricción sin echar a perder Hall. Los dos matchings del K4 con las anclas dejan ambos colores de ancla presentes en cada hub y la terminación evita los dos colores reservados en el torso. En el segundo y tercer hubs, la primera y la segunda reserva respectivamente se solapan con un color ya ausente de su paleta.
- **Umbrales del tercer hub.** Un hub de defecto 3 que pertenece a una larga del torso tiene paleta de tamaño al menos diez. Para cinco listas hay un reparto 3+2, por lo que a lo sumo un ancla se prohíbe en común: para quitar el otro ancla en el lado de tres harían falta tres pérdidas, pero cada hub previo sólo puede retirar ese color en una hoja. En las seis listas ninguna ancla pasa a ser común. Si hay un único hub exterior a las largas, se pinta primero; con dos exteriores, el caso de una triple se resuelve con la reserva que enlaza esos dos hubs.
- **W=(3,3,2,1).** Las marcas `D_x` evitan el testigo `b` y dejan una A y dos B sin marca `D_x`. Si `b` comparte los dos hubs grandes, tiene defecto 3 contando el menor, de modo que conserva el tamaño necesario con la reserva de α. Los conjuntos `D_x` son disjuntos dentro del núcleo, de tamaño a lo sumo seis cuando se marcan tres hojas; alguna de esas tres pierde como máximo dos colores.
- **Final AB.** El original busca coloraciones desde listas, no ejecuta el lema de núcleos. El comprobador independiente sí regulariza AB, orienta por los índices de tres matchings, calcula núcleos mediante aceptación diferida y comprueba tras cada paso la desigualdad entre tamaño de lista y grado saliente restante. La prueba analítica no depende de la búsqueda del original.

## Reproducción local

Verificado con Python 3.10.12, sin paquetes externos ni modo optimizado (se usan `assert`). En `original/` están los cinco auxiliares exactos con sus nombres de importación. No se ejecutan sus programas principales ni hacen falta sus certificados JSON. `independent.py` es un auxiliar propio incluido para que el ZIP sea autosuficiente. El comprobador no importa código del productor. El trazado añade contadores sin editar el guion archivado.

```sh
sha256sum -c SHA256SUMS
python3 original/check_disjoint16_low.py > receipt-reproduced.json
cmp original/disjoint-16-low-receipt.json receipt-reproduced.json
python3 independent16_low.py > independent-reproduced.json
cmp independent16_low.json independent-reproduced.json
python3 replay_scope16_low.py > scope-reproduced.json
cmp replay_scope16_low.json scope-reproduced.json
```

## Alcance de los controles

- El recibo original tiene 84.010 controles literales: 42.005 muestras de omisión y 42.005 reemplazos de un triple, en 1.355 claves de firma/variante y 31 torsos. Las 84.010 geometrías con torso son distintas con las etiquetas fijadas, no se ha tomado un cociente por isomorfismo y no es un censo.
- En los 56 casos K5 con tres hubs, el trazado encontró 24 protecciones de la segunda reserva en el primer hub. Para W=(3,3,2,1) verificó 10.375 marcas que evitaban el testigo, 144 conjuntos `D_x` no vacíos y ninguno con un color presente en la lista restringida. El alcance empírico de esas marcas no sustituye la justificación analítica.
- El comprobador independiente ejecuta 63.860 coloraciones, verifica 6.705.300 dueños de par y realiza 383.695 pasos de núcleo AB. Incluye 51 K5 con tres hubs, 153 triples con dos hubs exteriores, 9.639 comprobaciones del umbral de anclas del tercer hub y 6.541 configuraciones (3,3,2,1) con al menos una marca que evita el testigo.

El manifiesto `SHA256SUMS` coteja originales y archivos de auditoría byte por byte. La validez para todo el predicado se apoya en la prueba analítica, no en las muestras.
