# Exacta Q=6,z=1,T=9: 039/01/9.6.2.0.0.0.0.0.0.0.0.0.0

Paquete privado para revisión. Afirmación: toda geometría del registro con exactamente dos quintetos, seis cuádruples, nueve ternas y un punto fuera de largas tiene coloración de quince colores. No se afirma nada para otras cantidades de ternas ni otros valores de z.

## Orientación y partición

Con quintetos disjuntos quedan cuatro exteriores activos (cinco exteriores, uno sin largas). Toda cuádruple gasta algún par exterior; las seis cuádruples agotan los seis pares y son de tipo ABUU. No hay ternas que usen dos exteriores, por lo que las nueve deberían ser transversales. En cada lado privado sólo quedan 5·4−2·6=8 contactos hacia U, contradicción.

Para secantes, quedan cinco exteriores activos U; los otros puntos son cuatro A, cuatro B, el cruce x y el punto y sin largas. Si u de las seis cuádruples son ABUU, la cuenta u+3(6−u)≤10 exige 4≤u≤6. Para u=4,5 las no AB proyectan exactamente triángulos: una cuádruple pura U gastaría seis pares y violaría el presupuesto. La nota adjunta `f2-secant-q6-z1-t9-u4-u5private.md` prueba analíticamente los casos u=4 y u=5 con triángulo de soporte privado. Quedan u=5 con triángulo por x, y u=6 sin triángulo.

## Reducción exacta de los casos restantes

1. Para u=5 se eligen cinco pares AB de los diez pares U y un triángulo disjunto en pares. Para u=6 se eligen sólo los seis pares AB. Se toma el mínimo lexicográfico en la órbita S5 de cada firma `(pares AB, triángulo)`. No es necesario quitar posteriores duplicados de estabilizador. Resultan 4 y 6 firmas de proyección en u=5 y 6.
2. Ordenados los pares AB, se asigna a cada uno una etiqueta privada A y otra B. En cada lado se normaliza por primera aparición de la etiqueta. Los pares U con una etiqueta común deben ser disjuntos; los pares A–B de las cuádruples deben ser todos distintos. No existen otras colisiones de pares entre estas cuádruples, ni con el triángulo por x o con las anclas. Resultan 38 y 94 asignaciones.
3. Una terna es posible si no usa ningún par ya ocupado y no contiene y. Se prueban todos los conjuntos de nueve ternas compatibles por pares. El orden de generación separa transversales de no transversales; estas últimas usan cada una al menos un par U residual, así que hay a lo sumo dos para u=5 y cuatro para u=6. No hay más recortes. Se obtienen 846 y 510 configuraciones de largas. Las líneas de dos puntos son los pares no usados, sin más elecciones. Si una firma admitida tuviese un U sin largas, verificarla también sería un exceso inocuo.

## Testigos y reejecución

`build-q6-z1-t9.py` elige dos parejas disjuntas de largas para compartir colores, pinta la estrella de catorce pares por y por un emparejamiento de listas, y pinta los ocho pares restantes por el orden de menor lista (con retroceso permitido). En los 1.356 intentos exitosos no hubo retroceso en los ocho pares finales. El constructor no se usa como autoridad de verificación; se guardan los colores de todas las líneas.

`verify-q6-z1-t9.py` es separado. Recrea las órbitas por comparación explícita de cada permutación (el constructor elimina órbitas), prueba todas las secuencias privadas y filtra por normalización (el constructor las produce por recurrencia), enumera las ternas por pares libres y compara por igualdad de conjuntos con las firmas certificadas. Para cada testigo comprueba que cada par de puntos está en exactamente una línea, que todas las largas son las de la firma y que no se repite punto dentro de un mismo color. Sólo usa Python estándar.

```
python3 verify-q6-z1-t9.py q6-z1-t9-colourings.json.gz
FAV 1356 {5: 4, 6: 6} {5: 38, 6: 94} {(5, 0): 56, (5, 1): 406, (5, 2): 384, (6, 1): 30, (6, 2): 262, (6, 3): 116, (6, 4): 102}
```

Los recuentos son por u y número de ternas no transversales. Son firmas exhaustivas de esta reducción, no recuentos de clases de isomorfismo completas ni de todas las ramas analíticas.
