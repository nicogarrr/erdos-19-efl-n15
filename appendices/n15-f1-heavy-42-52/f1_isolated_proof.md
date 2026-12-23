# Un quinteto aislado en 15 puntos

**Proposición.** Un espacio lineal de 15 puntos con exactamente un quinteto `A`, todas las demás líneas de tamaño a lo sumo 4, y ninguna otra línea de tamaño 3 o 4 que toque `A`, admite una coloración propia de líneas con 15 colores. No se limita el número, distribución o incidencia de las ternas y cuádruplas puras fuera de `A`. No cubre espacios con alzadas por `A`.

Sea `X` el conjunto de diez puntos fuera de `A`. Todas las líneas que cortan ambos `A` y `X` son pares genuinos. Pon el color de ancla 14 en `A`; usaremos los colores `0,…,13` para todas las demás líneas. La restricción a `X` es un espacio lineal de rango a lo sumo 4. Sus líneas de tamaño 3/4 forman una familia sin pares repetidos; los pares restantes son precisamente las líneas de tamaño 2. Una familia de ese tipo se puede producir comenzando por la vacía y añadiendo una terna o cuádrupla a la vez sin repetir pares.

## Certificado de exhaustividad, sin depender de un algoritmo de formas canónicas

El archivo `f1_isolated_colours.json.gz` da 4.919 familias exteriores concretas sobre 0,…,9. Para cada una, `f1_isolated_augmentations.bin.gz` da, en orden lexicográfico de ternas y luego de cuádruplas, un testigo para cada adición admisible: índice de familia de destino y una permutación literal de los diez puntos que manda la familia ampliada exactamente a ese destino. El verificador comprueba cada adición **enumerándolas por su cuenta** desde la familia, y verifica que todas las permutaciones son válidas y que no sobran registros. Puesto que contiene la familia vacía, inducción sobre el número de largas prueba que toda familia exterior posible es isomorfa a alguna de la tabla. No se necesita confiar en un conteo externo ni probar unicidad de representantes para esta implicación. Como control independiente del productor, la enumeración sin límite de rango da 5.250 clases en diez puntos, en línea con [OEIS A001200](https://oeis.org/A001200), y el etiquetado canónico usado sólo para producir los mapas dio 4.919 clases de rango ≤4.

## Certificado de color y extensión

Cada familia trae un coloreado de **todas** las líneas de `X` con los 14 no-ancla, y cinco colores disponibles distintos para cada `x∈X`, cada color utilizado en a lo sumo cinco de esas selecciones. Verificamos al nivel punto/color que el coloreado sea propio y que ninguno de los 50 colores seleccionados esté ya presente en el punto correspondiente. Forma el grafo bipartito entre `X` y los colores `0,…,13`, con las cinco aristas seleccionadas en `x`. Tiene grado máximo cinco, y por el teorema bipartito de König se descompone en cinco matchings. Indexa esos matchings por los cinco puntos de `A`: si `(x,c)` está en el matching de `a`, colorea `a–x` con `c`. Cada `x` tiene grado cinco, por lo que recibe exactamente una arista de cada matching; en cada `a` los colores son distintos porque hay un matching. Los colores seleccionados están libres en `x` y excluyen el ancla, así que la extensión es legal.

Ejecutar con Python 3.10+ (biblioteca estándar, sin `-O`), manteniendo los tres archivos en el mismo directorio:

```
python f1_isolated_verify.py
```

Salida esperada: `PASS: 4919 rank<=4 exterior systems; 50380 explicit augmentation maps; 4919 proper 14-colourings and extension matchings.`
