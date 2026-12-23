# Un quinteto: perfil exacto (5,4,4,3,0)

Este paquete de productor contiene la [prueba](f1_54430_proof.md), el comprobador C++17, la cadena para reconstruir el banco y los recibos de replay. Comprueba solo el perfil indicado: cuatro filas pesadas de 5, 4, 4 y 3 marcas, y una quinta fila vacía. No cubre una solitaria ni supone ausencia de ternas o cuádruplas exteriores.

## Reproducir

Requiere Python 3.10+ sin `-O`, GNU C++17, `gzip` y `sha256sum`. Tras extraer el ZIP:

```sh
sh replay.sh verify
sh replay.sh positive --jobs 2
sh replay.sh negative --jobs 2
```

`verify` coteja el manifiesto y las CRC, reconstruye la cadena desde el banco 523 v2 incluido como insumo fijo de la reclamación 75, verifica todos los suplementos y coteja cada SHA de salida. Vuelve a validar el catálogo, sus mapas de ampliación y los automorfismos, y comprueba por separado los 258.697 testigos compactos y todas las soluciones de la vía exacta. `positive` añade el replay de los 4.919 núcleos y exige correspondencia literal de todos los recibos por núcleo y de la traza exacta. `sh replay.sh positive 330 345` selecciona un intervalo semiabierto de núcleos. El productor comprobó que los replays portables y con `CXXFLAGS=-march=native` coinciden. `sh replay.sh verify --bank-out bank-54430.txt` guarda una copia del banco validado; el archivo de destino no debe existir.

`negative` usa el banco más pequeño 54440. Exige salida 1 y coteja el recibo y las solicitudes no cubiertas para `[330,390)` y `[1350,1550)`. Hay 1.390 solicitudes sin testigo en 156 de los 260 núcleos de esos intervalos. No son contraejemplos: el banco final cubre todas esas solicitudes, como comprueba su replay completo.

## Insumos y recibos

El banco 54430 coincide byte por byte con 54420 reconstruido, SHA-256 `42b624f14f9c667c9a044ff366d5e5172b4ef074d20643fdc7a53ab4b6c39566`; **no se añaden testigos nuevos**. El gzip separado `bank-54430.txt.gz` tiene SHA-256 `0076d1d5a0b7f8a165e2173ae64aa0c1f4f85a932f0f47f8aa23bb9312443536`. `chain/` conserva los archivos de la cadena sin modificar, incluido el mismo catálogo, módulo y automorfismos de la reclamación 75. Los archivos llamados `5443` aportan únicamente testigos exteriores: se comprueban sus coloraciones y no se invoca ningún enumerador 5443. El insumo 523 v2 se verifica por SHA-256 y las variantes del banco final se validan por separado; no se vuelve a ejecutar la cadena histórica anterior a la reclamación 75. [Procedencia por archivo](ORIGEN-INSUMOS.tsv).

- `recibo-54430.tsv`: 4.919 núcleos, 54.418 grupos iniciales de cinco (`full`), 28.384 representantes (`orbits`), 164.073.726 pasos de pares de grupos de cuatro (`pairs`), 30.887.001.216 solicitudes legales de cuatro grupos de tamaños 5, 4, 4 y 3 (`quadruple`), 83 solicitudes en la vía exacta (`exact`), cero fallos (`gap`). Son pasos de verificación, no un recuento de clases de espacios. Las solicitudes se contabilizan antes de la criba; `exact` no cuenta por separado las variantes del banco ensayadas para una solicitud.
- `exact-witnesses.txt`: `EXACTPASS núcleo F A B C -1 variante`. Las máscaras de marcas son decimales; `-1` indica que no hay solitaria y `variante` es el índice desde cero en el banco del núcleo. El verificador Python obtiene una coloración literal de los genuinos para los 83 testigos sin el algoritmo de cuotas o el flujo C++.
- `recibo-control-54440.tsv` y `solicitudes-control-54440.txt`: control con menos testigos. Las líneas `FAIL` tienen las mismas máscaras y `-1`, sin índice de variante.
