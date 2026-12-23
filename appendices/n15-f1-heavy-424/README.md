# F1 (4,2,4): tres pesadas, sin fila de cinco

Paquete de auditoría de Erdős #19. Véase `PROOF.md` para el enunciado y la justificación. Las dos filas restantes pueden estar vacías o tener una marca cada una. Las líneas exteriores son arbitrarias dentro de la hipótesis de un único quinteto y todas las demás líneas de tamaño a lo sumo cuatro.

Requisitos: Bash, utilidades GNU, unzip, Python 3 y un compilador C++17 (probado con GCC 11.4, con las aserciones habilitadas). Desde el directorio extraído:

```sh
sha256sum -c SHA256SUMS
bash replay.sh negative
bash replay.sh positive
```

El modo positivo completo tarda varios minutos. Para repartir la ejecución o probar un tramo, por ejemplo: `bash replay.sh positive 4850 4919`. Los índices empiezan en cero, con extremo derecho excluido. Todos los modos reconstruyen y comprueban la cadena completa antes de usarla. El modo positivo ejecuta `(4,4,2)` sin `GROW`, desde el mismo banco verificado, y coteja las trazas de cada núcleo. `trace-positive.tsv` lleva, sin cabecera: índice de núcleo, pares, órbitas de pares, triples, pedidos maximales, llamadas exactas y fallos. La extensión `.tsv` conserva la convención de la cadena; sus campos están separados por espacios ASCII.

El modo negativo coteja 48 fixtures dirigidos: 0/48 con el banco 444 y 48/48 después del suplemento. También reproduce íntegramente [4850,4919) sin el suplemento y registra los 1.283 huecos en `negative-tail-requests.txt`. Son fallos del banco sin suplemento, no contraejemplos matemáticos ni un censo negativo completo. Cada línea `FAIL` contiene el índice del núcleo, las tres máscaras de marcas y los dos índices de pedido (`-1` significa ausente); los bits y los índices se refieren al orden de líneas elegibles del banco.

Cadena de bancos SHA-256:

| Banco | SHA-256 |
|---|---|
| 5544 (raíz) | `3bcd9e1ddcfef5cb82b21d15caf422a9e0de41de2d127291b80dbc7365e135c6` |
| 522 | `53a47edd17b92a3612076a05f2b1f901ed0fae3ddd7157bc8357f9370725c3d3` |
| 444 | `764c16fd3b254f637e26086ea2e920866a3267e270fd3fc773deec0bd75b272d` |
| 424 | `fc9495c6e06b46d33c7dcbedc95a36147a8dcfb28552fc15195dc6ba21574443` |

`variants-424.json` contiene 1.489 variantes exteriores nuevas sobre 958 núcleos, comprobadas una por una. Los ZIP antecesores se incluyen en la cadena sin modificación. No se necesita conexión a Internet.
