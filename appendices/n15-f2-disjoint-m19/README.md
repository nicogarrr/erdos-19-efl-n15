# Erdős #19: corte disjunto de 19 transversales

## Veredicto editorial

**Aceptado con la enmienda de Hall de abajo.** El predicado exacto es un espacio lineal de 15 puntos, tamaño máximo 5, exactamente dos quintetos disjuntos A y B y, fuera de los quintetos y del torso W, exactamente 19 triples A–B–W como únicas líneas de tamaño ≥3. El torso W es arbitrario, los centros pueden repetirse y la coloración con 15 colores no requiere completabilidad a un cuadrado latino. El resultado no cierra F2 y no acredita V6. El manuscrito de `original/` se conserva sin cambios.

### Enmienda de Hall para incorporar

Supóngase que el privado `a` tiene defecto 4 y que `w` es el único centro de W de defecto 3. Antes de colorear la estrella de `w` se ha fijado sólo el par `awβ`, con color β, en otro centro de W (un singleton). La arista `aw` conserva una lista de al menos seis y las otras cinco tienen listas de al menos cuatro. Para Hall, los subconjuntos de hasta cuatro aristas se cubren por el mínimo cuatro, y la estrella completa se cubre por la lista de `aw`. Si un subconjunto de cinco contiene `aw`, su lista de al menos seis basta. Si no contiene `aw`, ninguna de las cinco listas perdió un color por el par prefijado `awβ`, pues no toca `a` ni su centro singleton. Esas cinco aristas tocan privados de ambos lados, así que ningún color de ancla libre en `w` está prohibido en común. Como cada privado deficiente vio a lo sumo cuatro colores de transversales, el conjunto de colores prohibidos en común contiene a lo sumo cuatro. La paleta libre de `w` tiene al menos nueve colores, luego la unión de esas cinco listas tiene tamaño al menos cinco. Esto completa Hall para las seis aristas.

### Dos precisiones de redacción

- Los colores asignados a las largas del torso son **distintos entre sí y se toman de** `{α,β}`; no son colores fuera de `{α,β}`.
- Si `a` tiene defecto 4 y hay un único centro alto en W, el de defecto 3 necesariamente toca `a`, porque los cuatro W deficientes son sus cuatro vecinos genuinos. En el caso de defecto 2 hay cinco W deficientes y el centro puede no tocar `a`. En tal caso su estrella queda intacta tras fijar `awβ` y se aplica Hall a la estrella de cuatro sin recortes.

### Otros pasos comprobados

- Con W=(3,3), dos ternas en un conjunto de cinco se cortan en cada lado, así que hay al menos dos privados compartidos. Cuando se marcan de una a tres aristas, todo subconjunto de cuatro o cinco contiene una compartida sin marcar, con lista de tamaño al menos cinco. Para las seis aristas, una compartida sin marcar gana por solape de ancla o se distingue por el ancla que admite una arista sin marcar del otro lado. Las restricciones dejan a lo sumo tres colores comunes nuevos en el segundo centro.
- Con W=(3,2,1) y cuatro compartidos, entre las otras cinco hojas del centro grande hay otro compartido, que vio como máximo tres colores de transversales. La arista elegida del centro pequeño tiene al menos cuatro opciones para evitar el conjunto peligroso. Se completan las otras tres con listas de tamaño al menos tres.
- Revisados también los solapes para privado de defecto 4/5, los tres centros de defecto 2 y el único núcleo de grado de conflicto mínimo tres posible en el residual AB de seis aristas con Δ≤3, K2,3. Su grafo de conflictos es el prisma, coloreable desde listas de tamaño tres.

## Reproducción local

Verificado con Python 3.10.12, sin paquetes externos ni modo optimizado (las comprobaciones usan `assert`). En `original/` figuran los cinco auxiliares exactos con sus nombres de importación. No se ejecutan sus programas principales ni hacen falta sus certificados JSON. El comprobador independiente comparte funciones con `independent.py`, incluido como auxiliar para que este ZIP funcione por sí solo; no importa el código del productor. El trazado ejecuta el original sin modificarlo.

Desde la carpeta en que se descomprimió el ZIP:

```sh
sha256sum -c SHA256SUMS
python3 original/check_disjoint19.py > receipt-reproduced.json
cmp original/disjoint-19-receipt.json receipt-reproduced.json
python3 independent19.py > independent-reproduced.json
cmp independent19.json independent-reproduced.json
python3 replay_scope19.py > scope-reproduced.json
cmp replay_scope19.json scope-reproduced.json
```

## Alcance de los controles

- El recibo original tiene 25.644 controles literales: 13.082 muestras de omisión de dos cuadrados latinos y 12.562 reemplazos compatibles de un triple. Las 25.644 geometrías con torso son distintas con las etiquetas fijadas, sin tomar cocientes de isomorfismo. Se muestrean 211 claves de firma/variante, con 31 torsos etiquetados; no es un censo.
- El trazado encuentra 189/124/62 aplicaciones de restricciones de 1/2/3 aristas en (3,3). Entre 734 ensayos de (3,2,1) con cuatro compartidos, sólo cuatro tuvieron conjunto peligroso no vacío, y en ninguno intersectó la lista de la arista marcada. El original contiene 372 residuales AB K2,3, resueltos por búsqueda, no por el lema del prisma.
- El comprobador independiente hace 33.759 controles de partición y coloración, verifica 3.544.695 dueños de par y cubre 372 comprobaciones del subconjunto de cinco de la enmienda, 372 núcleos prisma en AB y 248 dobles solapes.

El manifiesto `SHA256SUMS` permite cotejar los originales y los archivos de auditoría byte por byte. La prueba analítica es independiente de estos muestreos.
