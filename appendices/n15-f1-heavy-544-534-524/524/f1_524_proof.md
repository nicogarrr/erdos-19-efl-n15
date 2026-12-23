# Un quinteto: tres pesadas (5,2,4) y hasta dos solitarias

**Proposición.** Sea un espacio lineal de 15 puntos con un único quinteto, todas sus demás líneas de tamaño a lo sumo cuatro y exactamente tres filas pesadas `(5,2,4)`. Las dos filas restantes pueden tener cero o una alzada cada una. Entonces las líneas admiten 15 colores, sin restringir las largas puras.

Se aplican el criterio de flujo, la enumeración de grupos y la búsqueda exacta de `f1_534_proof.md`. La fila de cinco no tiene pares genuinos. Las otras dos tienen a lo sumo seis y dos privadas genuinas. Se eligen dos matchings genuinos compatibles en una misma variante, sin repetir selecciones `(privada,color)` ni utilizar colores de las alzadas de su propia fila. Las marcas de cada fila deben tener colores distintos. El grafo `D` después de retirar los matchings debe satisfacer la cota uniforme `Σ min(2,d_c(T))≥2|T|+2` para todos los cortes de tamaño al menos dos. Los cortes de tamaño uno son automáticos por grado mínimo tres y los de tamaño dos porque no se trunca la contribución de ningún color y quedan al menos seis incidencias. Esta cota permite que el flujo acomode hasta dos peticiones de solitarias y se finaliza por factorización de dos matchings, como en `f1_544_proof.md`.

El límite de borrados para un corte `T` es ahora `min(|T|,6)+min(|T|,2)`; el de dos borrados por color no cambia, pues cada fila usa colores genuinos distintos. Por ello vale el mismo cálculo de la pérdida máxima de la suma truncada por corte. El auditor descarta cortes automáticos y usa el umbral con los conjuntos genuinos concretos para omitir los que no pueden fallar. La criba combina un matching individual de la fila de dos y la resistencia de la fila de cuatro a perder una opción por privada. Si no basta, se buscan ambos matchings exactamente y se comprueban los cortes potenciales; una violación en una retirada parcial persiste en toda extensión. Se consideran representantes del grupo inicial de cinco bajo las simetrías certificadas y, para cada uno, todos los grupos legalmente compatibles de dos y cuatro. Las dos filas activas tienen tamaños distintos y no se identifican entre sí.

## Replay

Desde `bank-534.txt` reconstruido según `f1_534_proof.md` y con los automorfismos verificados:

```
python3 f1_verify_524_extra_v1.py < bank-534.txt > bank-524.txt
g++ -O3 -Wall -Wextra -std=c++17 f1_524.cpp -o f1-524
./f1-524 2 900 0 f1_exterior_automorphisms.txt 4 < bank-524.txt
./f1-524 2 4919 900 f1_exterior_automorphisms.txt 4 < bank-524.txt
```

Se añaden 416 variantes literales verificadas. Entre ambos tramos, de base cero y extremo derecho excluido, pasan los 4.919 núcleos, 54.428 grupos iniciales de cinco y 28.389 representantes con cero fallos. La etiqueta histórica `PAIRS` cuenta grupos iniciales, no pares ni clases de isomorfismo.
