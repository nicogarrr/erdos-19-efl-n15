# F1 (3,2), bundle para auditor G

Ambos replays usan el mismo C++ y un banco auditado de 4.919 núcleos. El banco se reconstruye con los archivos contenidos aquí; no hay dependencias externas aparte de Python 3 sin -O y un compilador C++17.

```
python f1_at_most_one_heavy.py > certified.txt
python f1_verify_automorphisms.py
g++ -O3 -std=c++17 f1_two_by_three.cpp -o two-by-three
./two-by-three 4919 0 2 2 < certified.txt
python f1_verify_two_by_three_extra.py < certified.txt > extended.txt
./two-by-three 4919 0 2 3 < extended.txt
```

El primer replay prueba hasta dos solitarias y usa el banco original. El segundo prueba hasta tres solitarias, tras incorporar doce variantes verificadas de dos núcleos. El segundo puede dividirse usando los intervalos del recibo CSV, por ejemplo `./two-by-three 100 0 2 3 < extended.txt`. `FIN INICIO` describe el intervalo semiabierto `[INICIO,FIN)`. En ambos, espera 4.919 núcleos, 264.218.201 pares de grupos y 156.080.303 representantes, con cero fallos. Los replays comprueban perfiles marcados, no recuentan espacios de 15 puntos no isomorfos.

Las notas de las pruebas de una y dos filas y de los núcleos se incluyen para justificar las dependencias, no como otros replays del encargo.
