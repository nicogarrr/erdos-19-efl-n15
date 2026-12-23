# Un quinteto, como máximo una alzada en cada uno de sus puntos

**Proposición.** Sea un espacio lineal de 15 puntos con exactamente un quinteto `A`, todas las demás líneas de tamaño a lo sumo 4, y a lo sumo una línea de tamaño ≥3 distinta de `A` pasando por cada punto de `A`. Entonces admite una coloración propia de sus líneas con 15 colores. Se permiten hasta cinco alzadas simultáneas, en filas distintas, de tamaños 3 y 4 mezclados; no hay restricción sobre las líneas puras fuera del quinteto. No cubre dos alzadas en una misma fila.

Sea `X` el conjunto de diez puntos fuera de `A`. Proyectamos cada línea sobre `X` y conservamos las proyecciones de tamaño al menos dos. Obtenemos un espacio lineal `H` de diez puntos y rango a lo sumo cuatro: cada par de `X` pertenece a una única proyección, con lo que tampoco hay proyecciones repetidas. Una línea distinta de `A` no puede tocar dos puntos de `A`. Cada alzada es pues una línea de rango 2 o 3 de `H` marcada con su único punto de `A`; las otras líneas de `H` son puras. Las líneas de proyección tamaño uno son precisamente pares `a–x` para `a∈A` y `x∈X` tales que ninguna alzada de `a` contiene a `x`. Hay por hipótesis a lo sumo una marca en cada fila `a`, y los lugares marcados de `H` son un conjunto de tamaño a lo sumo cinco.

Para cada una de las 4.919 familias exteriores completas hasta isomorfismo (prueba de exhaustividad en `f1_isolated_proof.md`), el nuevo certificado aporta de 15 a 30 testigos. Cada testigo consiste en:

1. Un coloreado propio de todas las líneas de `H` con 14 no-anclas.
2. Una elección de cinco colores distintos disponibles por `x∈X`, con cada color seleccionado por **a lo sumo cuatro** privadas.

El certificado comprueba que **para cada conjunto de hasta cinco líneas elegibles** (tamaño 2 o 3), algún testigo les da colores distintos entre sí. Esto se verifica sin enumerar el producto de marcar y etiquetar filas. Si un conjunto pequeño falla en todos los testigos, contiene una pareja del mismo color para cada testigo. A partir del conjunto vacío, toma cualquier testigo sin pareja aún contenida y ramifica añadiendo los dos extremos de cada una de sus parejas monocromáticas; poda un conjunto en cuanto tiene más de cinco elementos. Si no se encuentra un conjunto que contenga una pareja para todos los testigos, el certificado pasa. Es una búsqueda finita de **contraejemplos** a una colección dada, no un generador de coloreados. Es completa porque cualquier conjunto malo contiene una de las extensiones examinadas para el testigo seleccionado en cada nodo.

Dado un espacio original, usa el testigo que separa sus lugares marcados. Forma el grafo bipartito de selecciones `X–colores` (un punto por privada, cinco aristas salientes). Añade una sola columna ficticia `*` con una arista a cada color de las alzadas. Son colores distintos, cada uno tenía grado a lo sumo cuatro y `*` tiene a lo sumo cinco vecinos; el grado máximo de todo el grafo sigue siendo cinco. Por König se descompone en cinco matchings. Cada color de alzada aparece en una fila distinta por el hecho de que las aristas de `*` son incidentes. Identifica esas filas con los puntos de `A` correspondientes a las alzadas y las demás arbitrariamente con los puntos restantes. En esa fila, el color de su alzada sólo aparece en la columna ficticia: no está en ningún par genuino que se vaya a asignar a la fila.

Da a `A` el color de ancla. Mantén el color de todas las líneas de `H`, extendiéndolas a su punto de `A` si están marcadas. Para cada `a–x` que de hecho es un par genuino, asigna el color de la arista por `x` del matching indexado por `a`. Cada `x` tiene grado cinco, luego esa arista existe y su color está libre en `x`; en cada fila los colores son distintos y evitan el color de su única alzada, si la hay. Los pares ficticios `a–x` que no son genuinos se omiten. Esto da la coloración requerida.

## Replay

Mantén en un mismo directorio `f1_isolated_verify.py`, `f1_isolated_colours.json.gz`, `f1_isolated_augmentations.bin.gz`, `f1_separate_rows_verify.py` y `f1_separate_rows_colours.bin.gz`. Ejecuta con Python 3.10+ sin `-O` y biblioteca estándar:

```
python f1_separate_rows_verify.py
```

La salida final esperada es `PASS: 4919 exterior systems; 78628 cap-4 witnesses; every set of <=5 eligible lines separated.` No hay dependencia de un buscador de coloreos, un isomorfizador o un censo de perfiles de 15 puntos para el replay. No se reclama cobertura de una fila con dos o más alzadas.
