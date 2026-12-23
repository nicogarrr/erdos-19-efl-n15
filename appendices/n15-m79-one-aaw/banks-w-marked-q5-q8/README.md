# Banco W con una marca, q=5 a 8

Premisa W de h=1, k=0, r=2, con corte 7|8 dado. Cubre las orientaciones disjunta, A común y W común. Incluye 18 paletas, 17.940 claves ancladas y 132.126 reservas.

FAV de E: 23-dic-2026, 11:46 CET. El FAV cubre este banco W, no la parte A, el ensamblaje del coloreo, una prueba Lean ni la existencia de un corte.

## Verificación y reproducción

Descomprime los `.jsonl.gz` conservando los originales (`gzip -dk -- *.jsonl.gz`). Ejecuta el checker con Python 3 desde esta carpeta, sin `-O`.

```sh
python3 check_wmark58.py .
```

Para regenerar los JSONL principales, copia las entradas fuente y el exportador a una copia de trabajo con la misma estructura, y ejecuta:

```sh
python3 export_wmark58.py wq5.jsonl whi678.jsonl .
```

Los SHA-256 corresponden a los archivos tal como están publicados, incluidos los gzip.

| Archivo | SHA-256 |
| --- | --- |
| `wmark58-orbits.jsonl.gz` | `5531cc186e63deb84dd8beb049411c6656031edbb99518db771cb3b6e270d90a` |
| `wmark58-palette.jsonl` | `e2f915047c3ad253f191e19a4b17d11dfc5d553091a0e71928dd5a8d505b21e9` |
| `wmark58-reserve.jsonl.gz` | `fa9ac513ad20dd953994fed3d3f8b4b1099919d0de43a9bf4f25b32655a82037` |
| `check_wmark58.py` | `76919903e0d82fee314a62dcb9cb0dc344eeaa3bff6d5cfc48f86e93f37a3459` |
| `export_wmark58.py` | `71980f62503a5eaba76c53e191d76f144eae6a33a03f34e820855f3b91f33f1b` |
| `wq5.jsonl` | `c3f01f9c8a2ca255ef0e0474593560f1d2a52367438e052dcf4a35e6a7a37f9b` |
| `whi678.jsonl` | `d10d13a98c3723e941ad03a0b213587d843bfa151aa6711cd038fe6ef5f2fd88` |
