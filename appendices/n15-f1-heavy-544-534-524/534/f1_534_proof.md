# Un quinteto: tres pesadas (5,3,4) y hasta dos solitarias

**Proposición.** Las líneas de un espacio lineal de 15 puntos con único quinteto, todas las demás líneas de tamaño a lo sumo cuatro, y exactamente tres filas pesadas `(5,3,4)` admiten 15 colores. Las otras dos filas pueden tener tamaño cero o uno y las largas puras son arbitrarias.

Usamos el modelo exterior, el flujo uniforme y el criterio de búsqueda de `f1_544_proof.md`. La fila de cinco no tiene pares genuinos. La de tres tiene a lo sumo cuatro y la de cuatro tiene a lo sumo dos. Exigimos una sola variante que distinga los colores de las marcas dentro de cada fila y permita elegir matchings genuinos compatibles para las dos filas activas, sin repetir una selección de color en una misma privada ni usar un color de marca de su fila. Si `D` es el grafo tras borrar ambos matchings, basta certificar `Σ min(2,d_c(T))≥2|T|+2` para `|T|≥2`, con el caso de tamaño uno automático por grado al menos tres. El flujo retiene dos selecciones por privada y acomoda cualquier distribución de solicitudes de a lo sumo dos solitarias; se agregan las peticiones en una columna ficticia y se factorizan los dos matchings restantes por König.

El corte de tamaño dos también es automático: quedan al menos seis incidencias, sin truncamiento inicial. Un corte de tamaño `t` tiene a lo sumo `min(t,4)+min(t,2)` borrados, y a lo sumo dos borrados por color. Para tamaños desde tres el auditor usa esta cota y la fórmula de pérdida de la suma truncada de `f1_544_proof.md` para calcular el menor número de borrados que podría hacer insuficiente el corte. El argumento que da esa fórmula usa a lo sumo dos borrados por color y sigue siendo válido con hasta seis borrados totales. Los cortes automáticos se omiten. En la búsqueda exacta se omiten también los que no pueden llegar a su umbral con los conjuntos genuinos reales; los demás se prueban al terminar los dos matchings, y se puede podar una rama cuando una retirada parcial ya viole el corte. La criba usa asignabilidad individual de la fila de tres y resistencia de la fila de cuatro a perder una opción por privada. La búsqueda exacta no presupone resistencia. Se reutilizan los mismos resultados exactos solo si coinciden variante, máscaras de colores prohibidos y posiciones genuinas, o el par de grupos activos.

El grupo inicial de cinco se reduce por los automorfismos exteriores certificados. Se prueban los dos grupos restantes compatibles; no se ordenan entre sí porque sus tamaños son distintos. Se exigen marcas globalmente distintas. Se descartan selecciones no usadas y pares ficticios, las alzadas conservan el color proyectado y el quinteto recibe el color 15.

## Replay

Desde `bank-544-v2.txt` de `f1_544_proof.md`, con las simetrías comprobadas:

```
python3 f1_verify_534_extra_v1.py < bank-544-v2.txt > bank-534.txt
g++ -O3 -std=c++17 -Wall -Wextra f1_534.cpp -o f1-534
./f1-534 < bank-534.txt
```

Se verifican 10.144 nuevas variantes literales. El replay abarca los 4.919 núcleos, 54.428 grupos iniciales de cinco y 28.389 representantes, con cero fallos. La etiqueta `PAIRS` cuenta grupos iniciales de cinco en este ejecutable, no pares de grupos ni espacios no isomorfos.
