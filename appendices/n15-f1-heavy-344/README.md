# F1 (3,4,4) con cero, una o dos solitarias

Véase PROOF.md para el enunciado y la justificación del certificado. El checker pone primero las dos filas intercambiables de cuatro y luego la de tres, en el orden `(4,4,3)`. El recibo cubre los 4.919 núcleos, incluidos los vacíos para este perfil. Pares, triples y pedidos son unidades del verificador, no espacios geométricos no isomorfos.

Requisitos: Bash, utilidades GNU, unzip, Python 3 y compilador C++17. Tras extraer:

    sha256sum -c SHA256SUMS
    bash replay.sh negative
    bash replay.sh positive

Para un tramo con índices de base cero y límite derecho excluido, por ejemplo `bash replay.sh positive 4900 4919`. El replay completo lleva tiempo y puede repartirse en tramos independientes. Se compila y reproduce sin `GROW`. Mantener aserciones habilitadas. Los componentes de búsqueda incluidos (augment.inc y export_geometry.py) son opcionales y no se invocan en la validación. `trace-positive.tsv` lleva, sin cabecera, índice de núcleo, pares iniciales, órbitas de pares, triples computados, pedidos maximales, llamadas exactas y fallos.

`replay.sh negative` comprueba 79 fixtures exactos (0/79 sin el suplemento de 344, 79/79 con él). Además repite el tramo íntegro [4700,4705) sin suplemento de 344 y acredita los 1.584 huecos listados. Es un contraste dirigido, no un total de huecos de todo el dominio sin suplemento y no un conjunto de contraejemplos.

Cadena reconstruida: raíz 5544 `3bcd9e1ddcfef5cb82b21d15caf422a9e0de41de2d127291b80dbc7365e135c6` → banco 522 `53a47edd17b92a3612076a05f2b1f901ed0fae3ddd7157bc8357f9370725c3d3` → banco 444 `764c16fd3b254f637e26086ea2e920866a3267e270fd3fc773deec0bd75b272d` → banco 344 `9aa121d0dfed3644d13bb7352e43b08bea08e224049933d6c33f5ffb95c01b88`.

Apéndice público de referencia: https://github.com/nicogarrr/erdos-19-efl-n15/tree/main/appendices/n15-f1-heavy-5544
