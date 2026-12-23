# Reclamación 75: un quinteto, perfil (3,2,2,1,0)

Prueba y replay para el perfil exacto indicado: tres filas pesadas (tres, dos y dos alzadas), una solitaria y una fila vacía, con un único quinteto y todas las demás líneas de tamaño a lo sumo cuatro. No supone que falten líneas puras largas. No cubre una segunda solitaria ni afirma el cierre del caso general del quinteto único.

## Preparación y replay

Extraiga todo en un mismo directorio. Se requiere Python 3 sin `-O`, GNU C++17 y `gzip` / `sha256sum`.

```sh
sha256sum -c SHA256SUMS
python3 f1_isolated_verify.py
python3 f1_verify_automorphisms.py
gzip -dc bank-523-v2.txt.gz > bank-523-v2.txt
printf '%s\n' 'a2d7b0aec5d16166562188302c547235279afb4cdde135b11aa44aaf868bc3fc  bank-523-v2.txt' | sha256sum -c -
python3 f1_verify_32210_extra_v1.py < bank-523-v2.txt > bank-32210.txt
printf '%s\n' 'de99d9406c8b5056e7f9125fe91792e19f7ab9880a92d808689179d17be9d059  bank-32210.txt' | sha256sum -c -
```

Seguir las seis órdenes de `f1_32210_proof.md` para compilar y recorrer los 4.919 núcleos en seis intervalos disjuntos. `f1_32210_receipt.txt` fija los totales esperados; `f1_32210_replayed_cores.txt` detalla los cuatro núcleos afectados por el suplemento. Se esperan 41.991.807 pares representantes, 958.657.111 solicitudes de solitaria y cero fallos.

El catálogo se verifica por 50.380 extensiones explícitas; los 3.466 automorfismos se validan aparte. El banco de partida 523 v2 se entrega como insumo fijado por hash. El paquete reconstruye el banco final 32210 desde ese insumo y valida las 128 variantes nuevas, incluidas las coloraciones de todas las líneas exteriores y las incidencias de los colores libres. El banco de partida no se vuelve a generar desde sus testigos íntegros dentro de este paquete; su origen es la cadena de suplementos de los perfiles anteriores. El manifiesto verifica los bytes suministrados, no sustituye esa validación histórica.
