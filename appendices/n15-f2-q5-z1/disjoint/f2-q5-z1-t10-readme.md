# Q=5,z=1,T=10 y rama disjunta para toda T

La fila 042/01/10.5.2.0.0.0.0.0.0.0.0.0.0 tiene cobertura en ambas orientaciones. En secantes, el constructor `build-q6-z1-neighbours.py` y el verificador `verify-q6-z1-neighbours.py` se reutilizan con Q=5,T=10. Se usan cinco cuádruples, 31 formas W (6/19/6 por u=3/4/5) y 248 asignaciones de privadas (11/119/118). El verificador reconstruyó de forma independiente las firmas y comprobó los 132.713 testigos. No hubo retroceso en los pares posteriores a la estrella por y. Replay:

```sh
python3 build-q6-z1-neighbours.py 5 q5-t10-secant.gz 0 5 10
python3 verify-q6-z1-neighbours.py 5 q5-t10-secant.gz 10
sha256sum q5-t10-secant.gz
```

SHA-256 del gzip reproducido: `a9698da049e6ee780bc377ea9f6571f823dd1068c2c4c1fed50e173202d26b97`. Recuento por (u, número de ternas no transversales): {(3,0):530, (3,1):986, (4,0):1677, (4,1):20144, (4,2):37536, (4,3):25132, (5,0):2, (5,1):390, (5,2):7570, (5,3):19350, (5,4):14836, (5,5):4560}. El gzip no es necesario para reejecutar; los programas usan sólo Python estándar.

En disjuntas, cuatro U activos, cada no AB gastaría tres pares de U, así que las cinco cuádruples son AB; sus trazas son K4 menos un par. Fije ese par por simetría en U, asigne privadas por primera aparición y valide que una privada no ve el mismo U dos veces y que las celdas AB no se repiten. Resultan nueve asignaciones. Hay a lo sumo una terna no transversal, que debe ser ese par levantado en una privada de A o B. Se enumeran primero las alternativas compatible de esa terna (incluida ninguna), luego todos los conjuntos compatibles de transversales. El comprobador `check-disjoint-q5-z1.py` reconstruye este dominio, invoca el constructor de color del paquete Q6 y valida localmente que toda pareja esté en exactamente una línea y todos los colores sean disjuntos. Cubre T=0..10; T≥11 es imposible por la prueba adjunta al paquete T=11 (diez transversales agotan los contactos restantes y no admiten una undécima terna). Ejecutar junto al constructor y con los nombres originales. Replay: `FAV disjoint 9 {0: 9, 1: 222, 2: 2180, 3: 11160, 4: 32558, 5: 55452, 6: 54422, 7: 29536, 8: 8275, 9: 1066, 10: 48}`.

La rama disjunta para T=0..9 no cierra sus filas enteras. Quedan las correspondientes secantes sin entregar en este paquete. La fila de T=11 ya se entregó aparte. No se infiere ninguna otra z o Q.
