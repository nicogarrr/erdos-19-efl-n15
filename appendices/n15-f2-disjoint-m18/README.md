# Erdős #19: corte disjunto de 18 transversales

## Veredicto editorial

**Aceptado con la enmienda de abajo.** El predicado es un espacio lineal de 15 puntos, tamaño máximo 5, exactamente dos quintetos disjuntos A y B y, fuera de ellos y del torso W, exactamente 18 triples A–B–W como únicas largas. Se permiten cualquier torso W válido y centros repetidos. La prueba da una coloración con 15 colores sin requerir completabilidad a un cuadrado latino. El corte no cierra F2 ni da cobertura a V6. El manuscrito original se conserva intacto en `original/`.

### Enmienda: privado de defecto 4 y W=(2,2,2,1)

Sea `a` el privado de defecto 4. En este patrón, los cuatro puntos deficientes de W son sus cuatro vecinos genuinos. Elija `wβ` **siempre entre los tres centros de defecto 2**, incluso si el singleton admite reservar β. Con cero o una larga en W, reserve β en ese centro (si existe una larga, píntela con α). Con dos triples, elija un centro de defecto 2 distinto del punto de intersección y dé β al triple que evita ese centro. Imponga la prohibición de β en sus pares del torso y fije `awβ` con β.

Pinte este centro primero. Al haber fijado `awβ`, las dos aristas hacia B conservan listas de al menos tres, pues β ya estaba prohibido por su ancla; la otra arista hacia A conserva una lista de al menos dos. Esas tres listas satisfacen Hall. En los otros dos centros, la arista hacia `a` conserva una lista de al menos cuatro: comenzó con al menos seis y, aun en el último centro, puede perder a lo sumo los dos colores usados en los dos centros anteriores. El par prefijado forma parte del primer centro y no es una tercera pérdida. Las otras listas conservan al menos tres por la cota general en su hoja privada, así que Hall sirve en ambos centros. Complete al final el singleton.

**Por qué no basta la elección original:** si `awβ` se fija en el singleton, la cota general permite que la lista de `a` en el último centro pierda tres colores (el del singleton y los de los otros dos centros). Sólo queda garantizado un tamaño de tres, no de cuatro; la inferencia de Hall del manuscrito original no se sigue de esas cotas. Esto no afirma que esa elección haga imposible colorear el grafo.

### Otros pasos comprobados

- En (3,3,1), los conjuntos `D_x` son disjuntos porque no hay color inicialmente prohibido en las seis hojas del segundo centro. Se verifican las restricciones de una a tres aristas, y las listas de cuatro, cinco y seis por las compartidas sin marcar y la distinción o el solape de anclas.
- En (4,3), el de defecto tres va primero. Su núcleo tiene a lo sumo seis contactos por la intersección de ternas y cuaternas. En el de cuatro, un color común tras el primer centro en siete u ocho hojas ya cubría al menos seis o siete, y necesita dos o tres contactos dobles respectivamente; la precoloración acota cuántos colores pueden hacerlo.
- Los dos tipos de triángulo AB usan argumentos distintos: el triángulo de centro opuesto sólo requiere escoger fuera de la unión si es una terna y existe la arista entre centros; el del mismo lado permite cambiar una elección de un sistema de representantes que dejara un par común. También se comprobó el núcleo AB K2,3 cuando el grado máximo es tres.

## Reproducción local

Verificado con Python 3.10.12, sin paquetes externos ni modo optimizado (se usan `assert`). En `original/` están los cinco auxiliares exactos con sus nombres de importación; no se ejecutan sus programas principales ni hacen falta sus certificados JSON. El comprobador usa `independent.py`, incluido como auxiliar propio para que este ZIP sea autosuficiente. No importa código del productor. El trazado añade contadores sin editar el guion archivado.

Desde la carpeta en que se descomprimió el ZIP:

```sh
sha256sum -c SHA256SUMS
python3 original/check_disjoint18.py > receipt-reproduced.json
cmp original/disjoint-18-receipt.json receipt-reproduced.json
python3 independent18.py > independent-reproduced.json
cmp independent18.json independent-reproduced.json
python3 replay_scope18.py > scope-reproduced.json
cmp replay_scope18.json scope-reproduced.json
```

## Alcance de los controles

- Recibo original: 105.258 controles literales, 53.506 muestras de omisión y 51.752 reemplazos compatibles, en 863 claves de firma/variante y 31 torsos. Las 105.258 geometrías son distintas con las etiquetas fijadas, sin tomar cocientes de isomorfismo. No es un censo.
- En la rama que se enmienda, el original marcó 5.059 singleton y 523 centros de defecto 2. En (3,3,1) se aplicaron 1.166/637/191 conjuntos de restricciones con 1/2/3 marcas y hubo seis `D_x` no vacíos, ninguno con un color que estuviera presente en la lista restringida. En (4,3) se observan 260 instancias y 520 visitas a sus dos centros, en orden 3→4. Los controles originales no alcanzaron una terna que obligara a cambiar la elección para el triángulo AB de centro opuesto, ni rechazaron un primer sistema de representantes por el triángulo del mismo lado.
- El comprobador independiente ejecuta 51.739 coloraciones y revisa 5.432.595 dueños de par. Aplica la enmienda en 1.705 configuraciones; cubre los 186 órdenes 3→4, 1.240 y 372 triángulos AB del mismo lado y del opuesto respectivamente, y 1.519 núcleos prisma.

El manifiesto `SHA256SUMS` permite cotejar los originales y los archivos de auditoría. Los ensayos no sustituyen la prueba analítica.
