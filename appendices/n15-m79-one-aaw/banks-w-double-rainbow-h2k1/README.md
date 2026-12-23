# Banco W double rainbow para h=2, k=1

Premisa W de h=2, k=1, r=2, con corte 7|8 dado y q=3 a 8. Las dos marcas son disjuntas y de colores distintos. Hay 1.217 paletas por partición de marcas y 34.076 reservas, una por cada elección de seis columnas W para cada partición.

FAV de E: 23-dic-2026, 12:05 CET. El FAV cubre este banco W, no la parte A, el ensamblaje del coloreo, una prueba Lean ni la existencia de un corte.

## Verificación y reproducción

Descomprime los `.jsonl.gz` conservando los originales (`gzip -dk -- *.jsonl.gz`). Ejecuta el checker con Python 3 desde esta carpeta, sin `-O`.

Para verificar este suplemento, descomprime también `wmark2-orbits.jsonl.gz` en la carpeta hermana de dos marcas.

```sh
python3 check_wrainbow.py ../banks-w-two-marks-q3-q8 .
```

Para regenerar los JSONL principales, copia las entradas fuente y el exportador a una copia de trabajo con la misma estructura, y ejecuta:

```sh
python3 export_wrainbow.py ../banks-w-marked-q4/w-portfolio.jsonl ../banks-w-marked-q5-q8/wq5.jsonl ../banks-w-marked-q5-q8/whi678.jsonl .
```

Los SHA-256 corresponden a los archivos tal como están publicados, incluidos los gzip.

| Archivo | SHA-256 |
| --- | --- |
| `wrainbow-palette.jsonl.gz` | `4cf379f216c11b160c11f6b71ba95ecafbc098279ae2e6199eb200c7a62379c6` |
| `wrainbow-reserve.jsonl.gz` | `c1759d57027eaf368324a82eef8170b2ce003f61f915dac5d51a18fa0dc60c60` |
| `check_wrainbow.py` | `5ae826fa1910f14f4403daae895c47f954d63c716341d5ecbfe463f1bbe0386d` |
| `export_wrainbow.py` | `3058df1559adc904aea262d5cbdff32538a3cd2a47b6a6b96d7ba961220e2d9c` |
