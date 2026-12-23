# Un quinteto: cuatro pesadas (5,5,4,4) y hasta una solitaria

**Proposición.** Un espacio lineal de 15 puntos con único quinteto `A`, demás líneas de tamaño a lo sumo cuatro, que tiene exactamente cuatro filas pesadas de tamaños `(5,5,4,4)` y una quinta fila de tamaño 0 o 1, admite una coloración propia de las líneas con 15 colores. Las largas puras son arbitrarias.

Las dos filas de cinco no tienen pares genuinos. En una variante, se exige que los colores de marcas sean distintos dentro de cada pesada y que existan dos matchings genuinos compatibles para las filas de cuatro, evitando en cada fila los colores de sus propias marcas y sin repetir una selección `(privada, color)` entre filas. Cada una tiene hasta dos privadas genuinas. Borradas esas selecciones, el grafo `D` tiene entre 3 y 5 opciones por privada y a lo sumo 4 incidencias por color. Si todo conjunto no vacío `T` de privadas satisface `|N_D(T)|≥|T|+1`, se puede prohibir el color de cualquier solitaria, o cualquier color si la quinta fila es vacía, y Hall obtiene un matching para las diez privadas de esa fila. Se descartan las selecciones no usadas, se suprime el par ficticio debajo de la eventual solitaria, y las marcas quedan coloreadas como sus proyecciones, incluida la solitaria. El ancla recibe el color 15.

En general, un corte es automático si `|T|≤2` (mínimo tres opciones por privada) o si hubo menos de `|T|` retiradas de incidencias cuyo extremo privado está en `T`: quedan entonces más de `4|T|` incidencias. En este perfil hubo a lo sumo cuatro retiradas en total. Para `|T|=3`, un fallo requeriría que las tres privadas tengan grado residual 3, lo que exige seis retiradas. Para `|T|=4`, un fallo requiere exactamente cuatro colores vecinos y que cada uno cubra las cuatro privadas, pues quedan al menos 16 incidencias. Como el grado por color antes de borrar era a lo sumo cuatro, estos cuatro colores ya tenían exactamente el mismo soporte `T` en la variante inicial. Así, si no hay cuatro colores con el mismo soporte de tamaño cuatro, cualquier par de matchings genuinos compatibles satisface Hall estricto.

El auditor combina ese test rápido de seguridad de la variante con el test de resistencia de `f1_55544_proof.md` para encontrar dos matchings compatibles. Toda solicitud no resuelta así se comprueba por DFS exacta de ambas filas, verificando en cada hoja los cortes que no son automáticos. El test no presupone seguridad de la variante para esta rama. Los grupos de cinco se consideran como par no ordenado módulo los automorfismos exteriores certificados; los dos grupos de cuatro se ordenan por intercambio de sus filas. Nunca se repite una marca entre grupos. Una misma variante certifica todos los grupos del perfil. La solitaria no se enumera porque Hall estricto funciona para cualquier color.

## Replay autocontenido

`bash rebuild-bank.sh` verifica los núcleos, sus automorfismos, las coloraciones exteriores y todas las selecciones. Se reconstruyen los bancos de coloraciones reutilizados y se añaden 9.738 y 967 variantes específicas de este perfil. El banco final se comprueba por SHA-256. La enumeración se puede reproducir entonces sin ningún otro archivo:

```
g++ -O3 -Wall -Wextra -std=c++17 f1_5544.cpp -o f1-5544
./f1-5544 < bank-5544.txt
```

El recibo esperado es `TOTAL CORES 4919 PAIRS 961314 ORBITS 86559 FAILURES 0`, con código de salida 0. Los pares representan los dos grupos completos, no una cuenta de espacios no isomorfos.
