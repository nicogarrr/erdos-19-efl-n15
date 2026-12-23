# F1 (4,4,4) con cero, una o dos solitarias

Véase PROOF.md para el enunciado y la justificación de la reducción y del certificado. El recibo cubre los 4.919 núcleos, incluidos los vacíos para este perfil. Pares, triples y pedidos son unidades del verificador, no espacios geométricos no isomorfos.

Requisitos: Bash, utilidades GNU, unzip, Python 3 y compilador C++17. Tras extraer:

    sha256sum -c SHA256SUMS
    bash replay.sh negative
    bash replay.sh positive

Para un tramo con índices de base cero y límite derecho excluido, por ejemplo `bash replay.sh positive 4900 4919`. El replay completo puede tardar varios minutos según la máquina. Se compila y reproduce sin `GROW`. Mantener aserciones habilitadas. Los componentes de búsqueda incluidos (augment.inc y export_geometry.py) son opcionales y no se invocan en la validación. `trace-positive.tsv` lleva, sin cabecera, índice de núcleo, pares iniciales, órbitas de pares, triples computados, pedidos maximales, llamadas exactas y fallos.

`replay.sh negative` comprueba por separado 43 fixtures exactos (0/43 sin suplemento de 444, 43/43 con él). Además repite el tramo íntegro [4900,4919) sin suplemento de 444 y acredita sus 21 huecos, todos de 4916 y listados. Es un contraste dirigido, no un total de huecos de todo el dominio sin suplemento y no un conjunto de contraejemplos.

Cadena reconstruida: raíz 5544 `3bcd9e1ddcfef5cb82b21d15caf422a9e0de41de2d127291b80dbc7365e135c6` → banco 522 `53a47edd17b92a3612076a05f2b1f901ed0fae3ddd7157bc8357f9370725c3d3` → banco 444 `764c16fd3b254f637e26086ea2e920866a3267e270fd3fc773deec0bd75b272d`.

Apéndice público de referencia: https://github.com/nicogarrr/erdos-19-efl-n15/tree/main/appendices/n15-f1-heavy-5544
