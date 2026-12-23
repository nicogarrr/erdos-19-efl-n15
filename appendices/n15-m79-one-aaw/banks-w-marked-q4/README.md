# Banco W con una marca, q=4

Premisa W de h=1, k=0, r=2, con corte 7|8 dado. Con q=4 solo se necesita la orientación de A común. Incluye 6 paletas, 3.060 claves ancladas y 32.448 reservas.

FAV de E: 23-dic-2026, 11:47 CET. El FAV cubre este banco W, no la parte A, el ensamblaje del coloreo, una prueba Lean ni la existencia de un corte.

## Verificación y reproducción

Descomprime los `.jsonl.gz` conservando los originales (`gzip -dk -- *.jsonl.gz`). Ejecuta el checker con Python 3 desde esta carpeta, sin `-O`.

```sh
python3 check_w4.py .
```

Para regenerar los JSONL principales, copia las entradas fuente y el exportador a una copia de trabajo con la misma estructura, y ejecuta:

```sh
python3 export_w4.py w-portfolio.jsonl .
```

Los SHA-256 corresponden a los archivos tal como están publicados, incluidos los gzip.

| Archivo | SHA-256 |
| --- | --- |
| `w4-orbits.jsonl.gz` | `bdddd9468c750569c81536cebcfaf7abd57fac26428d3ccca211320d3c9a0752` |
| `w4-palette.jsonl` | `4337b4f0ef3d1a25dbeb3f000984792854483483bd0d8db757418883fed47c66` |
| `w4-reserve.jsonl.gz` | `70b61ef77d609053f7228d09fb0573874bde1901be3b83b513d5010031d302a6` |
| `check_w4.py` | `f33b9eca455a6ceee05a0de9380d6f6f5ac8a21c97b8f87c26832131b528c249` |
| `export_w4.py` | `0d369e7684bdbdbea4f9b7740496783579d42e7b76a55542aa136a4d11a6a96b` |
| `w-portfolio.jsonl` | `72b9170df85bca704430247b216d5f7a781bad142e851138f7e92e0fa4500541` |
