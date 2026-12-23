# Un quinteto: tres pesadas (5,3,3) y hasta dos solitarias

**Proposición.** Si un espacio lineal de 15 puntos tiene un único quinteto, demás líneas de tamaño a lo sumo cuatro y exactamente tres filas pesadas `(5,3,3)`, admite una coloración propia con 15 colores. Las otras dos filas pueden tener tamaño cero o uno, y las largas puras son arbitrarias.

Usamos el flujo uniforme de `f1_544_proof.md` y el criterio de cortes de `f1_534_proof.md`. La fila de cinco absorbe todas sus privadas y cada fila de tres tiene a lo sumo cuatro genuinas. Se buscan dos matchings compatibles para las filas de tres, en una misma variante que distinga los colores de alzadas de las tres filas pesadas. Los matchings evitan los colores de alzada de su propia fila y no repiten ninguna selección `(privada,color)` entre filas. Tras retirarlos, basta la cota `Σ min(2,d_c(T))≥2|T|+2` para los cortes de tamaño al menos dos, y el corte unitario es automático. El flujo y la factorización descritos en 544 acomodan uniformemente hasta dos peticiones de solitarias.

El límite de borrados para `T` es `2 min(|T|,4)` y a lo sumo dos retiradas del mismo color. Se computan los umbrales por corte como en 544, según el costo de cada borrado para la suma truncada. El umbral permite descartar cortes que no pueden fallar, tanto globalmente como al conocer los conjuntos genuinos. Si ningún corte puede fallar, la criba busca una fila resistente a perder una opción por privada y un matching de la otra. Para un corte de las listas de una fila, un conjunto de colores puede desaparecer del vecindario tras tales borrados si y solo si sus soportes en ese corte son disjuntos dos a dos. Se verifica resistencia buscando exactamente el empaquetamiento necesario para violar Hall. Si no se cubre así el perfil, se buscan exactamente los dos matchings y se prueban los cortes pertinentes en cada hoja. Las retiradas parciales nunca aumentan el valor de un corte; por eso se puede podar si ya es insuficiente. Los resultados reutilizados dependen solo de la variante y las listas activas, no del grupo de cinco.

El grupo inicial de cinco se reduce por las simetrías exteriores certificadas. Para cada representante se prueban los dos grupos de tres de marcas compatibles, ordenados por el intercambio de esas dos filas. No se repite ninguna marca entre grupos. Las marcas conservan su color proyectado y el quinteto recibe el color 15.

## Replay

Desde `bank-524.txt` reconstruido según `f1_524_proof.md` y las simetrías verificadas:

```
python3 f1_verify_533_extra_v1.py < bank-524.txt > bank-533.txt
g++ -O3 -Wall -Wextra -std=c++17 f1_533.cpp -o f1-533
./f1-533 3 100 0 f1_exterior_automorphisms.txt 3 < bank-533.txt
./f1-533 3 250 100 f1_exterior_automorphisms.txt 3 < bank-533.txt
./f1-533 3 400 250 f1_exterior_automorphisms.txt 3 < bank-533.txt
./f1-533 3 1350 400 f1_exterior_automorphisms.txt 3 < bank-533.txt
./f1-533 3 4919 1350 f1_exterior_automorphisms.txt 3 < bank-533.txt
```

Se añaden 668 variantes verificadas. Los cinco tramos disjuntos, con extremo derecho excluido, abarcan 4.919 núcleos y terminan con cero fallos. `PAIRS` es la etiqueta histórica que cuenta aquí grupos iniciales de cinco, no pares ni clases de isomorfismo: hay 54.428, con 28.389 representantes.
