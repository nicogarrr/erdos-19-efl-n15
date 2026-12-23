# Ampliación a las tres solitarias

La proposición de `f1_two_by_four_five_two_singles_proof.md` cubre también `(4,2,1,1,1)` y `(5,2,1,1,1)`. No cambia la demostración: para un par de grupos pesados se consideran todas las selecciones de hasta tres solitarias legales. Se reparte el remanente entre tres filas, de modo que su columna ficticia puede tener tres aristas. Se aplican Hall, las cotas residuales y, si hace falta, el flujo de borrado del mismo modo que con una o dos solitarias. Si se suprime una solitaria, suprimir la restricción o reducir la cuota conserva un testigo; basta comprobar el máximo disponible de hasta tres.

Usa los mismos 3.828 testigos suplementarios de la prueba con hasta dos solitarias; no hizo falta añadir otros. Los comandos son:

```
python f1_at_most_one_heavy.py > certified.txt
python f1_verify_automorphisms.py
python f1_verify_two_by_four_five_extra.py < certified.txt > extended.txt
g++ -O3 -std=c++17 f1_two_by_four_five.cpp -o two-by-four-five
./two-by-four-five 4919 0 2 3 f1_exterior_automorphisms.txt 4 < extended.txt
./two-by-four-five 4919 0 2 3 f1_exterior_automorphisms.txt 5 < extended.txt
```

El primer replay completo fue por intervalos, como consta en el CSV de recibo; el segundo se ejecutó entero. El resultado es cero fallos en los 4.919 núcleos para ambos tamaños. Al reunir las pruebas (2,2), (3,2), (4,2) y (5,2), queda cubierto todo caso con exactamente dos filas pesadas en el que alguna tiene exactamente dos alzadas. No se afirma lo mismo cuando ambas pesadas tienen al menos tres alzadas.
