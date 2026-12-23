# Fuentes Lean para h=0, k=0: W anclado, q=5

Fuentes de datos y verificación (`PilotWQ5Data`, `PilotWQ5Core`), 55 módulos `PilotWQ5J00` a `PilotWQ5J54` y el agregador `PilotWQ5All`. El orden de compilación es Data, Core, los 55 bloques J y All, con las dependencias W disponibles.

- [ZIP de fuentes](PilotWQ5-kernel-sources.zip), SHA-256: `58befa5b804cb10aeb158e9598dfdf43f249c896b84286b75dac373c376bea9e`.
- Pin del repositorio: [`4d2f98b1518f2c7aabf0a23d74fa5793b7fcb388`](https://github.com/nicogarrr/erdos-19-efl-n15/commit/4d2f98b1518f2c7aabf0a23d74fa5793b7fcb388).
- Verificado por compilación independiente con Lean 4.37.1 el 23-dic-2026, como parte de la cadena de 37 módulos A comunes, q=5, W y módulos finales.

El ZIP conserva las fuentes exactas y su manifiesto. Tras extraerlo, ejecuta `sha256sum -c SHA256SUMS-q5`. Este archivo reúne fuentes de una parte de la cadena; no es una distribución autónoma de toda la prueba.
