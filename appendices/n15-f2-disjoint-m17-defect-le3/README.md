# Erdős #19: 17 transversales con defectos privados hasta tres

## Veredicto editorial

**Aceptado para el predicado exacto:** espacio lineal de 15 puntos, tamaño máximo de línea 5, exactamente dos quintetos disjuntos A y B y, fuera de ellos y del torso W, exactamente 17 triples A–B–W como únicas líneas de tamaño al menos 3. El torso W es arbitrario, los centros pueden repetirse y **cada privado de A∪B pertenece a dos o más transversales** (defecto a lo sumo 3). La prueba da una coloración con 15 colores sin exigir completabilidad a un cuadrado latino. El resultado no cubre privados de defecto 4 o 5, anclas secantes, otras largas exteriores, todo F2 ni V6.

### Pasos analíticos revisados

- **W=(5,3).** Al menos dos de las tres hojas A del centro de defecto 3 admiten una transversal hacia uno de los dos B excluidos: si dos de esas A carecieran de tal transversal, consumirían cuatro pares genuinos de los dos B excluidos, que sólo disponen de dos. Se eligen y protegen dos. En un grupo de nueve hojas queda al menos una de ellas, cuyo contacto precoloreado de color fuera del núcleo C deja a lo sumo dos colores de C prohibidos. Los conjuntos `D_x` son disjuntos, por lo que una marca no puede crear un color común en más de una hoja.
- **W=(3,3,2).** Si en la misma arista hacia `b` se aplica una marca `D_x` y una reserva de α, entonces `b` toca ambos centros de defecto 3 y el menor, así que tiene defecto 3. La lista inicial de tamaño al menos seis paga ambas restricciones. Dejar al menos dos B sin marca `D_x` permite usar una de ellas como testigo de α aun si la otra la tiene reservada. En el segundo centro, si α se prohíbe en común en cinco hojas, la hoja marcada sólo admite hasta tres prohibiciones no ancla.
- **Testigos para los centros de defecto 2.** Las hojas testigo se eligen distintas por Hall. Cada marca precede a la arista del centro que usa ese testigo, así que en la hoja ya se gastaron a lo sumo `d(p)−2` colores antes de retirar el color reservado. De ahí salen los tamaños de lista requeridos para completar los centros pequeños.
- **Final A–B.** Tres matchings de la regularización bipartita dan índices propios. Orientar hacia menor índice en A y mayor en B deja grado saliente a lo sumo dos. La aceptación diferida produce, en cada inducido, un matching estable que es un núcleo: toda arista no elegida apunta a una del matching. Al usar un color en el núcleo de las aristas que lo admiten, cada lista que pierde el color pierde a la vez un vecino saliente, de modo que sigue siendo mayor que su grado saliente restante. **El original resuelve AB por búsqueda de listas; no ejecuta el lema de núcleos. El comprobador independiente sí ejecuta ese procedimiento y verifica sus invariantes.**

## Reproducción local

Verificado con Python 3.10.12, sin paquetes externos ni modo optimizado (se usan `assert`). En `original/` están los cinco auxiliares exactos con sus nombres de importación. No se ejecutan sus programas principales ni hacen falta sus certificados JSON. El comprobador usa `independent.py`, auxiliar propio incluido para que este paquete funcione por sí solo; no importa código del productor. El trazado añade contadores sin editar el guion archivado.

Desde la carpeta en que se descomprimió el ZIP:

```sh
sha256sum -c SHA256SUMS
python3 original/check_disjoint17_low.py > receipt-reproduced.json
cmp original/disjoint-17-low-receipt.json receipt-reproduced.json
python3 independent17_low.py > independent-reproduced.json
cmp independent17_low.json independent-reproduced.json
python3 replay_scope17_low.py > scope-reproduced.json
cmp replay_scope17_low.json scope-reproduced.json
```

## Alcance de los controles

- Recibo original: 80.778 controles literales. Se obtienen de 40.486 muestras de omisión y 40.292 reemplazos de un triple, en 1.306 claves de firma/variante y 31 torsos. Las 80.778 geometrías con torso son distintas con las etiquetas fijadas, sin tomar cocientes de isomorfismo. No es un censo.
- El trazado registra 165.969 elecciones de testigo, 31 casos de dos hojas protegidas en (5,3), 50 selecciones de `D_x` que coincidieron con una reserva de α en la misma arista y 28 conjuntos `D_x` no vacíos en el resto. Ninguna de las 50 coincidencias tenía `D_x` no vacío y ninguno de los 28 conjuntos intersectó la lista a la que se aplicaría. La compatibilidad fuerte se justifica en la prueba, no por esas ejecuciones.
- El comprobador independiente hace 80.755 controles completos, verifica 8.479.275 dueños de par y realiza 428.767 pasos de núcleo en AB. Comprueba directamente los diez subgrupos de nueve hojas en cada una de las 31 instancias (5,3), para un total de 310.

El manifiesto `SHA256SUMS` permite cotejar los originales y archivos de auditoría byte por byte. La universalidad se apoya en el argumento analítico, no en las muestras.
