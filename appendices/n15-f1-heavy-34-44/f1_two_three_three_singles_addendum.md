# Ampliación: dos filas triples y hasta tres solitarias

La proposición de `f1_two_three_up_to_two_proof.md` se extiende a `(3,3,1,1,1)` sin cambiar el argumento. Cambia solamente el número máximo de solicitudes solitarias que se prueban: tres. Hay tres filas residuales, y la columna ficticia admite tres aristas. Hall y el cálculo de las cuotas usan las multiplicidades correspondientes. Suprimir cualquiera de las solitarias conserva un testigo por monotonía.

Además de las 504 variantes del paquete de hasta dos solitarias, se añaden otras 36. El banco anterior dejó sin testigo seis representantes en dos tramos. Tras validar e incorporar los 36 registros por los mismos criterios de coloración y capacidad, se repitieron esos tramos enteros. Los contadores de los tramos no afectados no cambian, porque el auditor inicializa la semilla por índice de núcleo. No se confía en la búsqueda que produjo los registros ni en un recuento preliminar de fallos; el último replay no deja huecos.

Usa las mismas dependencias y C++ que en `f1_two_three_up_to_two_proof.md`. Después de generar `extended-large.txt` con el verificador v1, añade las últimas variantes:

```
python f1_verify_two_large_extra_v2.py < extended-large.txt > extended-final.txt
./two-large 4919 0 2 3 f1_exterior_automorphisms.txt 3 3 < extended-final.txt
```

El recibo CSV desglosa cuatro intervalos de replay. Totales: 4.919 núcleos, 278.109.747 pares de grupos, 144.468.137 representantes y cero fallos. No es un recuento de espacios no isomorfos de orden 15.
