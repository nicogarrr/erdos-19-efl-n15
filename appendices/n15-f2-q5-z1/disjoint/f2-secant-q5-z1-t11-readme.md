# Q=5,z=1,T=11: 040/01/11.5.2.0.0.0.0.0.0.0.0.0.0

Paquete privado para revisión. La clave tiene quince puntos, exactamente dos quintetos, cinco cuádruples, once ternas y un punto y fuera de todas las largas. Se prueba coloración con quince colores, sin extrapolar a otras claves.

## Disjuntas imposibles

Con quintetos disjuntos sólo hay cuatro puntos exteriores activos U. Las cinco cuádruples usan al menos un par U cada una. Una cuádruple no AB usaría por lo menos tres, y 4+3 excede los seis pares; por tanto todas son AB, con una privada de cada lado y dos U. Queda sólo un par U libre. Así hay al menos diez ternas transversales (una privada de cada lado y un U). Cada lado privado deja veinte menos diez igual a diez contactos U que no se gastaron en cuádruples. Exactamente diez transversales es el único caso posible, y gastan todos los contactos U por lado. La undécima terna debe usar dos U y una privada (tres U gastarían tres pares), imposible pues todos los contactos se agotaron.

## Secantes: reducción y testigos

Dos quintetos secantes dejan cinco U activos además de y. Denote u el número de cuádruples AB. El presupuesto de diez pares U da u+3(5−u)≤10 y, por tanto, u=3,4,5. Cada cuádruple no AB es un triángulo U soportado en A, B o x (el cruce), o U4 puro. Se eligen pares U de las AB y trazas de cuádruples no AB todas disjuntas en pares, y se aceptan las firmas proyectadas mínimas módulo las permutaciones de U. Después se asignan etiquetas privadas en cada lado, normalizadas por primera aparición en el orden de las trazas. Dos trazas con una privada común no pueden compartir U; las celdas A–B de las AB deben ser distintas; toda candidata se valida también por disjunción de pares. No se cocientan estabilizadores ni se elimina una firma por no realizabilidad no demostrada.

Las ternas son todos los conjuntos compatibles de once triples a partir de pares libres, excluido y. El único filtro previo por cardinalidad es que no puede haber más ternas no transversales que pares U libres. Toda configuración que nos interesa aparece, y una candidata con algún U sin largas sería únicamente más trabajo de verificación. El constructor encuentra para cada geometría tres pares de largas disjuntas, pinta las largas y asigna por Hall los 14 colores distintos de la estrella en y. Quedan ocho genuinos, pintados por selección de lista más corta, sin retroceso para estos testigos.

El verificador por separado construye las firmas proyectadas comparando las 120 permutaciones de U, prueba y filtra todas las asignaciones de etiquetas normalizadas (en vez de generarlas directamente), y reconstruye las ternas compatibles con una recurrencia distinta. Comprueba igualdad exacta, en bytes, de las firmas que recorre y de las certificadas. Por cada testigo verifica que los 105 pares pertenecen a exactamente una línea, que las largas coinciden y que cada color es disjunto en puntos. No depende de paquetes externos.

```
python3 verify-q45-z1.py 5 q5-z1-t11-colourings.jsonl.gz
FAV 5 11 8543 {3: 6, 4: 19, 5: 6} {3: 11, 4: 119, 5: 118} {(3, 0): 22, (3, 1): 40, (4, 0): 108, (4, 1): 1575, (4, 2): 2732, (4, 3): 1962, (5, 1): 12, (5, 2): 320, (5, 3): 982, (5, 4): 626, (5, 5): 164}
```

Los tres conjuntos de cifras son firmas de proyección, asignaciones de cuádruples y testigos completos por (u, número de ternas no transversales). No son recuentos de clases de isomorfismo completas.
