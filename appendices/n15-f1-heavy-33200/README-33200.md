# Reclamación 76: un quinteto, perfil (3,3,2,0,0)

Prueba y replay del perfil exacto: dos filas con tres alzadas, una con dos y dos filas vacías. No se impone ninguna restricción sobre las líneas puras largas. No incluye solitarias ni cierra el caso general del quinteto único.

## Dependencia y preparación

Use el apéndice de la reclamación 75 (`f1_32210_para_reclamacion_75.zip`, SHA-256 `e8ea85f70ed5addb70d27b6831513c97121af2d6d6d9d5086779b4e1252f3350`). Siga su README hasta obtener `bank-32210.txt` (partiendo de `bank-523-v2.txt`); no hace falta ejecutar antes sus seis recorridos de perfiles. Extraiga este ZIP en ese mismo directorio. El catálogo, el módulo `f1_isolated_verify.py`, el archivo de automorfismos, el include C++ y el banco inicial vienen de la reclamación 75 y no se duplican aquí. El suplemento nuevo consta de 2.548 testigos exteriores literales.

```sh
sha256sum -c SHA256SUMS-33200
printf '%s\n' 'de99d9406c8b5056e7f9125fe91792e19f7ab9880a92d808689179d17be9d059  bank-32210.txt' | sha256sum -c -
python3 f1_verify_33200_extra_v1.py < bank-32210.txt > bank-33200.txt
printf '%s\n' '15935de577b63be3e040ab04ee0fe53773a9940381006709b736ff52fc58a466  bank-33200.txt' | sha256sum -c -
```

Con Python 3 sin `-O` y GNU C++17, siga `f1_33200_proof.md` para compilar y ejecutar los cuatro intervalos. Compare con `f1_33200_receipt.txt`: 4.919 núcleos, 144.468.137 pares representantes, 1.132 llamadas al verificador exacto y cero fallos. Los pares no corresponden a un conteo de clases de isomorfismo.
