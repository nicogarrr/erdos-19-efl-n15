# Un quinteto: pesada de tres y de cuatro, o dos pesadas de cuatro

**Proposición.** Sea un espacio lineal de orden 15 con exactamente un quinteto y todas las demás líneas de tamaño a lo sumo cuatro. Si tiene exactamente dos filas pesadas, de tamaños `(3,4)` o `(4,4)`, admite una coloración propia con 15 colores. Las otras tres filas pueden tener cero o una alzada cada una, y las largas puras son arbitrarias.

Se usa sin cambios la construcción de extensión de `f1_two_by_two_three_singles_proof.md` y la generalización de la enumeración de `f1_two_three_up_to_two_proof.md`: se eligen las marcas de cada fila, disjuntas en las privadas dentro de la fila, y no repetidas entre filas. Dos grupos de igual tamaño forman un par no ordenado. Se reduce por las simetrías exteriores verificadas y se prueban, por representante, todas las posibles selecciones de máximo tres solitarias fuera de las marcas pesadas. Solitarias más pequeñas se obtienen por monotonía. El comprobador intenta los factores prefijados, la refactorización del remanente y el flujo de retirada en las posiciones absorbidas, sin cambiar ninguna condición del argumento.

Se usa el banco comprobado en la prueba de una pesada de cinco (banco original más sucesivos suplementos). Para estos perfiles se añaden 4.542 variantes comprobadas en un primer suplemento literal. Un único contexto de (4,4), en el núcleo 1550, requirió seis variantes adicionales, también comprobadas. La validez de cada variante depende solo de su coloración, disponibilidades y capacidad, no de la búsqueda que la produjo. El CSV registra replays completos y sin fallos de ambos perfiles; el tramo de 1550 se repitió con el último suplemento.

## Replay

Una vez generado el banco final `ext5.txt` de `f1_with_five_proof.md`, y con `f1_two_large.cpp` y `f1_two_heavy_adaptive.inc` en el mismo directorio:

```
python f1_verify_two_34_44_extra_v1.py < ext5.txt > last1.txt
python f1_verify_two_34_44_extra_v2.py < last1.txt > last2.txt
g++ -O3 -std=c++17 f1_two_large.cpp -o two-large
./two-large 4919 0 2 3 f1_exterior_automorphisms.txt 4 3 < last2.txt
./two-large 4919 0 2 3 f1_exterior_automorphisms.txt 4 4 < last2.txt
```

Puede dividirse en los tramos indicados en el recibo. Verifica 4.919 núcleos y cero fallos para cada pareja de tamaños. Los recuentos son de pares marcados y sus representantes, no de espacios no isomorfos.

Combinado con los paquetes anteriores, esto agota los posibles tamaños de **exactamente dos** filas pesadas: las parejas no ordenadas de tamaños en `{2,3,4,5}`. No afirma que esté cerrado el caso de tres o más filas pesadas.
