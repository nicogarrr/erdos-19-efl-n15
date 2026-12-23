# FAV de G, F1 (5,4,4,4,2)

Alcance firmado: espacios lineales de 15 puntos con exactamente una línea de cinco puntos, todas las demás líneas de tamaño como máximo cuatro y perfil de alzadas (5,4,4,4,2). Estos espacios admiten una coloración propia de líneas con 15 colores. El FAV no cubre otros perfiles, todo F1 ni el problema #19 completo.

## Resultado de la auditoría independiente

G reprodujo el recorrido íntegro del ZIP auditado en 109 trabajos, sin huecos ni solapes. Mantuvo las cuatro ventanas del núcleo 51 y reconstruyó por separado los matchings completos y sus órbitas para los 4.919 núcleos. El resultado por núcleo coincide con el del productor. También regeneró el banco v5 desde el banco auditado de 54443: los 196 testigos suplementarios fueron aceptados y el banco regenerado coincidió byte a byte. Los controles negativos rechazaron un mapa de aumento alterado y un color exterior inválido.

Recibo independiente: `recibo-auditor-G.tsv`, idéntico byte a byte a `recibo-productor.tsv`. SHA-256: `201970149dd9a81571785b158854e5a8d8cf883ddd94226545ace830e40888ed`. Totales del recorrido: 4.919 núcleos, 54.373 grupos completos, 28.354 representantes, 163.562.167 pasos de pares, 4.550.526.673 pasos de ternas, 2.224 llamadas exactas y 0 fallos. Estos contadores no son un censo de espacios.

## ZIP auditado y edición corregida

- SHA-256 del ZIP auditado: `0777db5d33603a6a85895457736e8b8f6f1deb7b39b3b88d64caceace27a9521`.
- SHA-256 del manifiesto `SHA256SUMS` del ZIP auditado: `8b84e6da3f1e9e34ed86bee6abf56a591985a9ff63be51cf5e86716a27e8d5c4`.
- SHA-256 de `prueba.md` en el ZIP auditado: `a668dbf35a1bae718da1609e706f36aa88e33adc33087f232a2f38c91c9f2463`.
- SHA-256 de `SHA256SUMS-contenido`, manifiesto del contenido corregido: `216b94e3007f6931a61a1b776090150143e055c5e7d95b085cfc7ad9884a0b48`.

La edición corregida solo cambia dos textos de los archivos auditados: en `prueba.md`, el segundo lote pasa de 164 a 3 (161 + 3 + 22 + 8 + 2 = 196); en `f1_verify_54442_v5.py`, el docstring indica el nombre correcto del script y el banco de entrada 54443. El código ejecutable, el banco, la receta de replay y el recibo del productor no cambian. Se añaden esta nota y la copia del recibo independiente, y se actualizan los manifiestos. El FAV se refiere al ZIP original identificado arriba; el ZIP corregido tiene su propio SHA-256 en el archivo `.zip.sha256` que lo acompaña.
