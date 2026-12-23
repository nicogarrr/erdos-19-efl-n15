# Banco W con dos marcas, q=3 a 8

Premisa W de h=2, k=0, r=2, con corte 7|8 dado. En q=3 solo hace falta A común; desde q=4 se cubren las tres orientaciones. Incluye 28 paletas, 21.540 claves ancladas, 466.848 claves de reserva factorizadas y 14.154 registros del núcleo de capacidad.

FAV de E: 23-dic-2026, 11:53 CET. El FAV cubre este banco W, no la parte A, el ensamblaje del coloreo, una prueba Lean ni la existencia de un corte.

## Verificación y reproducción

Descomprime los `.jsonl.gz` conservando los originales (`gzip -dk -- *.jsonl.gz`). Ejecuta el checker con Python 3 desde esta carpeta, sin `-O`.

```sh
python3 check_wmark2.py .
```

Para regenerar los JSONL principales, copia las entradas fuente y el exportador a una copia de trabajo con la misma estructura, y ejecuta:

```sh
python3 export_wmark2.py ../banks-w-marked-q4/w-portfolio.jsonl ../banks-w-marked-q5-q8/wq5.jsonl ../banks-w-marked-q5-q8/whi678.jsonl .
```

Los SHA-256 corresponden a los archivos tal como están publicados, incluidos los gzip.

| Archivo | SHA-256 |
| --- | --- |
| `wmark2-orbits.jsonl.gz` | `7f0ec465bafdf4db6eda3187385ddfe272b027f7ea978c5a31ac5cab0c7c9f59` |
| `wmark2-palette.jsonl` | `722cc48e2931fa9b32265f441e7d5f71eca1b2f23d79e9cf04e11be5ec1accac` |
| `wmark2-reserve.jsonl.gz` | `f2a062fae9b1bb34865aff909034c851002b9621e2d78df4e3658d6c0d800960` |
| `wmark2-capacity-core.jsonl.gz` | `8762d0e9cc38c75405f335437d4e37d501a484125998cfe9cb54737903f907ca` |
| `check_wmark2.py` | `afe5499bef0b4bc963a0e161d02ecae0df6c11ea7899b697f0ec232832898c4e` |
| `export_wmark2.py` | `f78803515d8477e4892110ac900e591c4369623f340f155e92f8eb9efa0c58fb` |
