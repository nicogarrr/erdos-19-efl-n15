# Para reclamaciones: F1 (2,2,2,0,0)

Incluye prueba, fuente, include, datos geométricos, variantes, simetrías, verificadores y recibo del replay integral. El alcance es tres filas dobles y otras dos sin alzadas, con largas puras arbitrarias.

```
python f1_at_most_one_heavy.py > certified.txt
python f1_verify_automorphisms.py
g++ -O3 -std=c++17 f1_three_doubles.cpp -o three-doubles
./three-doubles 4919 0 2 < certified.txt
```

Ejecuta Python sin `-O`. Deben pasar los 4.919 núcleos, 64.639.649 pares iniciales y 41.991.807 representantes, con cero fallos.
