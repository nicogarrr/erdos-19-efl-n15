# F1 (5,2,2), exactamente tres filas pesadas

Paquete de reproducción. Véase PROOF.md para el enunciado, la prueba y la interpretación de los contadores. Las otras dos filas pueden estar vacías o tener una marca cada una. Las líneas puras son arbitrarias. No es un censo de espacios ni un cierre de otros perfiles.

Requisitos: Bash, utilidades GNU, unzip, Python 3 y un compilador C++17. Ejecutar desde el directorio extraído:

    sha256sum -c SHA256SUMS
    bash replay.sh positive
    bash replay.sh negative

El replay positivo completo tarda varios minutos, según máquina. El modo negativo verifica el mismo perfil sin el suplemento y debe acreditar exactamente los 47 huecos de gaps-negative.txt. El éxito del modo negativo certifica que se reprodujeron esos huecos, no que el banco raíz los cubra.

Banco raíz 5544: 3bcd9e1ddcfef5cb82b21d15caf422a9e0de41de2d127291b80dbc7365e135c6. Banco 522: 53a47edd17b92a3612076a05f2b1f901ed0fae3ddd7157bc8357f9370725c3d3. Se verifican 27 variantes suplementarias en 24 núcleos. El apéndice original está incluido sin modificaciones.

Apéndice público de referencia: https://github.com/nicogarrr/erdos-19-efl-n15/tree/main/appendices/n15-f1-heavy-5544
