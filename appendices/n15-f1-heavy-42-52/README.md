# Para reclamaciones: F1 (4,2) y (5,2), hasta tres solitarias

Incluye la prueba de extensión, fuente, include, datos geométricos, variantes originales, las 3.828 variantes suplementarias en JSON, simetrías, verificadores y recibos de replays integrales. No se limitan las largas puras.

```
python f1_at_most_one_heavy.py > certified.txt
python f1_verify_automorphisms.py
python f1_verify_two_by_four_five_extra.py < certified.txt > extended.txt
g++ -O3 -std=c++17 f1_two_by_four_five.cpp -o two-by-four-five
./two-by-four-five 4919 0 2 3 f1_exterior_automorphisms.txt 4 < extended.txt
./two-by-four-five 4919 0 2 3 f1_exterior_automorphisms.txt 5 < extended.txt
```

Ejecuta Python sin `-O`. Ambos replays comprueban los 4.919 núcleos con cero fallos. El cuarto argumento numérico (máximo de solitarias) es `3`; cambiarlo a `2` reproduce el cierre más corto. El CSV indica los tramos del replay largo. `FIN INICIO` denota el intervalo `[INICIO,FIN)`.
