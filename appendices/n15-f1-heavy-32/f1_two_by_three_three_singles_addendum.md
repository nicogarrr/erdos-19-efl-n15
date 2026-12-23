# Ampliación: una fila doble, una triple y las tres solitarias

La proposición de `f1_two_by_three_up_to_two_proof.md` también vale para el perfil `(3,2,1,1,1)`. La demostración de extensión no cambia: los tres factores restantes pueden alojar las tres aristas ficticias, y su flujo de borrado calcula las cuotas con las multiplicidades de las tres solicitudes. El C++ admite hasta tres solitarias (último parámetro igual a 3).

Al usar el banco original para comprobar todos los núcleos, quedaron dos representantes sin testigo, uno en el índice 2485 y otro en el 2487. Esto solo era un déficit del banco de variantes. Se añaden seis variantes propias de capacidad cuatro para cada uno de esos núcleos. Los doce registros son literales y el verificador `f1_verify_two_by_three_extra.py` valida sus colores en **todas** las líneas del núcleo, las cinco selecciones distintas y libres por punto y la capacidad cuatro por color. No hace falta reproducir ni confiar en la búsqueda de esos registros. El resto de los núcleos usa exactamente el mismo banco anterior.

El segundo replay del tramo 2360–2939, ahora con los suplementos, no dejó ningún representante sin cubrir. En el recibo, los demás tramos son del primer replay, que es idéntico fuera de ese tramo porque la semilla es por núcleo y las variantes extra se añaden solo a esos dos núcleos.

## Replay

Una vez reunidas las dependencias de `f1_at_most_one_heavy.py`, `f1_two_by_three.cpp`, `f1_two_heavy_adaptive.inc`, `f1_exterior_automorphisms.txt` y `f1_verify_automorphisms.py`, guarda también el verificador y los datos suplementarios en el mismo directorio. Ejecuta sin `-O` en Python:

```
python f1_at_most_one_heavy.py > certified.txt
python f1_verify_automorphisms.py
python f1_verify_two_by_three_extra.py < certified.txt > extended.txt
g++ -O3 -std=c++17 f1_two_by_three.cpp -o two-by-three
./two-by-three 4919 0 2 3 < extended.txt
```

Se puede dividir por los intervalos del recibo, siempre con los dos últimos parámetros `2 3`. Los totales esperados son 4.919 núcleos, 264.218.201 pares de grupos pesados de tamaños 2 y 3, 156.080.303 representantes de sus órbitas y cero fallos. Cubrir el máximo de solitarias cubre los tamaños menores por la monotonía de Hall y de las cuotas. No se afirma nada aquí sobre otras parejas de tamaños pesados ni sobre tres o más filas pesadas.
