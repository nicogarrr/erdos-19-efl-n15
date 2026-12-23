# Un quinteto: cuatro pesadas (5,5,2,3) y hasta una solitaria

**Proposición.** En un espacio lineal de 15 puntos con un único quinteto, otras líneas de tamaño a lo sumo cuatro y exactamente cuatro filas pesadas `(5,5,2,3)`, con o sin una solitaria, existe una coloración propia con 15 colores. Se incluyen largas puras arbitrarias.

Se usa la representación y el criterio de cortes de `f1_55Q4_proof.md` y la criba de resistencia por empaquetamiento de soportes expuesta en `f1_5533_proof.md`. Las dos filas de cinco carecen de genuinos. Sean `U,V` los conjuntos genuinos de las otras dos filas, de tamaños a lo sumo 6 y 4. Tras elegir sus dos matchings disjuntos como selecciones `(privada,color)`, queremos conservar Hall estricto para que cualquier color de una solitaria pueda prohibirse en la fila restante. Cada privada conserva como mínimo tres opciones y cada color tiene grado a lo sumo cuatro. En un conjunto `T` de `t` privadas, el umbral de retiradas necesario para un posible fallo es `5t−M_T`, donde `M_T` suma las `t` mayores frecuencias de color en las selecciones originales sobre `T`. Se pueden omitir `t≤2`, los cortes cuyo umbral excede `min(t,6)+min(t,4)`, y dado `U,V`, los cortes cuyo umbral excede `|T∩U|+|T∩V|`. Esta condición no depende del color ni de la ubicación de la solitaria.

Para una variante libre de cortes pertinentes, se puede usar un matching individual de una fila y la resistencia de la otra a perder a lo sumo una opción por privada. La prueba exacta de la resistencia con cortes en las listas es la de `f1_5533_proof.md`, ahora con hasta seis posiciones genuinas. Si la criba no cubre un perfil se buscan ambos matchings por DFS dentro de la misma variante y se comprueban los cortes pertinentes. Si falla un corte en una retirada parcial, seguirá fallando en toda extensión porque borrar incidencias no amplía vecindarios. La comprobación es exacta en las hojas. Se reutilizan resultados del test exacto para la misma variante y los mismos conjuntos genuinos y máscaras prohibidas, o para el mismo par de grupos activos. Ningún test exacto reutilizado depende de los dos grupos completos, que solo exigen distinguir sus propias marcas en la variante.

Se reduce el par de dos grupos de cinco por los automorfismos exteriores certificados. Luego se conservan todos los grupos activos compatibles, con sus tamaños distintos. No se reutilizan marcas entre grupos. Una misma variante debe satisfacer las cuatro filas. En la fila restante se obtiene el matching después de excluir por Hall estricto el eventual color de solitaria. Las alzadas conservan los colores proyectados y se asigna el color 15 al ancla.

## Replay

A partir de `bank-5533.txt` de `f1_5533_proof.md`, con automorfismos ya verificados:

```
python3 f1_verify_5523_extra_v1.py < bank-5533.txt > bank-5523.txt
g++ -O3 -Wall -Wextra -std=c++17 f1_5523.cpp -o f1-5523
./f1-5523 2 180 0 f1_exterior_automorphisms.txt 3 < bank-5523.txt
./f1-5523 2 800 180 f1_exterior_automorphisms.txt 3 < bank-5523.txt
./f1-5523 2 1800 800 f1_exterior_automorphisms.txt 3 < bank-5523.txt
./f1-5523 2 4919 1800 f1_exterior_automorphisms.txt 3 < bank-5523.txt
```

Los cuatro intervalos disjuntos (con extremo derecho excluido) cubren los 4.919 núcleos con cero fallos. El primer tramo usó el mismo banco, pues las 132 adiciones verificadas son todas para núcleos de índice al menos 517. Los pares iniciales no cuentan espacios no isomorfos.
