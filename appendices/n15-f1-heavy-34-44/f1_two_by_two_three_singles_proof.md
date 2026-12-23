# Un quinteto: dos filas dobles, todas las demás a lo sumo solitarias

**Proposición.** En un espacio lineal de orden 15 con exactamente un quinteto `A` y todas las demás líneas de tamaño a lo sumo cuatro, supón que dos puntos de `A` pertenecen cada uno a exactamente dos largas aparte de `A`, y los otros tres puntos a lo sumo a una larga cada uno aparte de `A`. Entonces el espacio se colorea propiamente con 15 colores. No se imponen condiciones a las largas puras. Este replay amplía al tercer singleton la prueba `f1_two_by_two_two_singles_proof.md`.

## Reducción por automorfismos

La familia cubierta es la proyección exterior de las pruebas anteriores. Para cada uno de los 4.919 núcleos certificados, un par pesado es un par no ordenado de grupos dobles disjuntos como conjuntos de marcas. Dentro de cada grupo las dos proyecciones no comparten privada; entre los grupos las proyecciones sí pueden compartir privadas, pero no ser iguales. Para cada par se consideran todas las posibles marcas solitarias restantes, a lo sumo tres. Es suficiente comprobar las selecciones de tamaño máximo disponible, porque retirar una marca solitaria relaja todas las restricciones de cualquiera de los tres métodos de extensión que siguen. Se añaden símbolos vacíos para completar tres solicitudes donde haga falta.

El archivo `f1_exterior_automorphisms.txt` da 3.466 permutaciones explícitas en el orden de los núcleos del banco. El primer entero es el número de núcleos; para cada núcleo sigue el número de permutaciones y luego sus imágenes de los diez puntos. El programa `f1_verify_automorphisms.py` comprueba cada permutación y que preserve el conjunto de largas exteriores de rango 3 y 4. Las parejas del núcleo son las parejas no cubiertas por esas largas, por lo que se preservan también. El auditor calcula la acción sobre las marcas y sobre los grupos pesados. Procesa un representante de cada órbita de pares pesados bajo las simetrías **suministradas** (y las compuestas que descubre por búsqueda). No es preciso suponer que sean todas las simetrías. Cuando un representante está cubierto para todas sus solitarias, se transporta el coloreado para cada imagen del representante. No se presupone que el banco de variantes sea estable por estas simetrías.

## Tres maneras de aceptar una selección de marcas

**Factores completos.** Se usa un coloreado exterior propio con 14 colores y un grafo de selección `G`, con grado cinco en cada privada y a lo sumo cuatro en cada color. Cada factorización probada se valida directamente: los cinco factores saturan las privadas, cada factor usa cada color a lo sumo una vez, y toda arista usada estaba aún presente. Para cada posible asignación de dos factores distintos a los grupos dobles se exige que cada grupo tenga dos colores de marca distintos y que su factor evite ambos colores en sus privadas genuinas. Para los tres factores restantes se usa Hall entre las marcas solitarias y factores válidos. Los símbolos vacíos admiten cualquier factor. Esto produce un coloreado como en la prueba de una solitaria.

**Refactorizar el remanente.** Si la asignación de los factores pesados es válida pero los tres factores preasignados no cubren las solitarias, se retiran los dos factores pesados y se calcula el grado residual `d'_c` de cada color `c`. Sean `m_c` las solicitudes solitarias de color `c`. Si `m_c≤3−d'_c` para todos los colores, añade la columna ficticia con `m_c` aristas al color `c` y factoriza de nuevo el multigrafo por König. Las aristas ficticias eligen filas distintas y garantizan que su color no aparece en ningún par de su fila. Se usan solo los pares genuinos. Esta segunda condición se comprueba para las mismas asignaciones pesadas y cubre perfiles que no cubre Hall con la factorización anterior ya fijada.

**Borrar en privadas absorbidas.** Para las selecciones no aceptadas por ninguna de las dos maneras anteriores, se aplica la condición exacta de borrado de la prueba de hasta dos solitarias, ahora con hasta tres. Enumera las asignaciones genuinas de las dos filas pesadas, con aristas distintas en cada privada y colores distintos en cada fila. Un flujo de cuotas elige qué otras aristas borrar en las posiciones absorbidas; cada arista color–privada tiene capacidad uno, y la capacidad de una privada hacia el destino es su número de posiciones absorbidas. Una vez satisfechas las cuotas se completan los borrados arbitrariamente a dos por privada, sin repetir aristas. El auditor conserva a continuación las cotas residuales `3−d'_c` obtenidas con esos borrados. El mismo testigo cubre cualquier otra selección cuyas multiplicidades satisfagan esas cotas, por la refactorización con el dummy. Solo después de esto se busca un nuevo testigo para otra selección pendiente.

En los tres casos, las alzadas conservan sus colores exteriormente y el quinteto recibe el color 15. Las tablas de bits son de selecciones concretas de solitarias, incluyendo los símbolos vacíos. En cada par pesado se quitan las selecciones que reutilizan alguna de sus cuatro marcas, después se intersectan las tablas de fallos de toda asignación admisible de factores pesados en todas las variantes y factorizaciones probadas. El método final actúa sobre todos los restantes hasta que no queda ninguno o se detecta falta de testigo. No se necesita exhaustividad de las factorizaciones o de las variantes; sí se comprueban exhaustivamente todos los perfiles de los representantes geométricos.

## Replay

Con los seis archivos de dependencias del generador y los cuatro archivos de esta ampliación en el mismo directorio, ejecutar:

```
python f1_at_most_one_heavy.py > certified.txt
python f1_verify_automorphisms.py
g++ -O3 -std=c++17 f1_two_by_two_three_singles.cpp -o plus3
./plus3 4919 0 2 3 < certified.txt
```

El paso final se puede dividir: `./plus3 FIN INICIO 2 3 < certified.txt` comprueba el intervalo `[INICIO,FIN)`. La semilla es por índice del núcleo, por lo que los mismos perfiles se comprueban y los contadores se suman sin importar el corte. Para el resultado auditado comprobar `FAILURES 0` y que la suma de los pares de grupos sea 64.639.649 en los 4.919 núcleos. El número de grupos y sus órbitas no es un recuento de espacios de 15 puntos. No se cubren grupos pesados de otros tamaños ni tres o más grupos pesados.
