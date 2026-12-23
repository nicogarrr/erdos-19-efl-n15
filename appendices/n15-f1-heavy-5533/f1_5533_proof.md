# Un quinteto: cuatro pesadas (5,5,3,3) y hasta una solitaria

**Proposición.** Si un espacio lineal de 15 puntos tiene un único quinteto `A`, otras líneas de tamaño a lo sumo cuatro y cuatro filas pesadas `(5,5,3,3)`, con o sin una solitaria, tiene una coloración propia con 15 colores. No se restringen las largas puras.

Se usa exactamente el criterio de asignación y vecindario de `f1_55Q4_proof.md`: hallar en la misma variante dos matchings genuinos en las filas de tres, cada uno evitando los colores de alzada de su fila y sin repetir `(privada,color)` entre filas. Las dos filas de cinco no tienen genuinos. La variante debe distinguir las alzadas dentro de cada fila. El grafo residual debe satisfacer Hall estricto para cubrir la última fila excluyendo el color de una eventual solitaria. Para un conjunto `T` de `t` privadas, sea `M_T` la suma de las `t` mayores contribuciones de color en el grafo de selecciones inicial sobre `T`. Se pueden omitir los cortes de `t≤2`, y los cortes cuyo umbral `5t−M_T` excede `2 min(t,4)`. Después de fijar los grupos, se omiten también los cortes cuyo umbral excede las retiradas efectivas `|T∩U|+|T∩V|`, para los conjuntos genuinos `U,V`.

Cuando una variante no registra cortes por encima del chequeo anterior, la criba usa la resistencia de una de las filas a perder una opción por privada, y un matching individual de la otra. La resistencia se comprueba tal como en `f1_55533_proof.md`: una colección de colores desaparece del vecindario de un conjunto si y solo si sus soportes dentro del conjunto son disjuntos por pares, pues solo se puede quitar una opción por privada. Se busca un empaquetamiento de `|C|−|T|+1` soportes, para el conjunto `C` de vecinos original en las listas de esa fila, en todos los conjuntos `T` de hasta cuatro posiciones genuinas. Si no se puede romper ningún corte de las listas, la fila es resistente y admite un matching tras elegir el de la otra. Cuando no basta la criba, se enumeran las selecciones de ambas filas por DFS y se prueban los cortes residuales pertinentes. El criterio exacto no presupone resistencia. Hall estricto funciona para todo color posible y no se enumeran las solitarias.

Se reduce el par de dos grupos de cinco por los automorfismos exteriores. Las dos últimas filas pesadas son intercambiables. Nunca se reutiliza una misma marca entre grupos. Una variante debe funcionar para el perfil entero. El resultado trata todas las proyecciones permitidas, no solo pares.

## Replay

Desde `bank-55Q4-v2.txt` reconstruido según `f1_55Q4_proof.md` y con los automorfismos comprobados:

```
python3 f1_verify_5533_extra_v1.py < bank-55Q4-v2.txt > bank-5533.txt
g++ -O3 -Wall -Wextra -std=c++17 f1_5533.cpp -o f1-5533
./f1-5533 < bank-5533.txt
```

Se verifican 3.992 variantes adicionales literales. El replay comprueba 4.919 núcleos, 961.314 pares iniciales y 86.559 representantes y termina con cero fallos. Los pares no se cuentan como espacios no isomorfos.
