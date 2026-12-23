# r=0, k=7: 442: dos cuádruples

Autoría: pipeline #19, auditor I, 23-dic-2026.

Nueve subceldas de perfil 442 para un corte 7|8 dado. No afirma que el corte exista ni cubre otros déficits.

- [Envoltorio de publicación v2](m79-r0-k7-442-two-quads-double-publication-v2.zip), SHA-256: `6f0739f382899e64e913435476008f5dcf04c5a156ab5153fb7266616a5a478a`.
- ZIP auditado dentro del envoltorio: `m79-r0-k7-442-two-quads-double-v1.zip`, SHA-256: `f4dfda217f4e32b23a00a86a438b620426eb23f28b754cecc02713d260e60494`.

El FAV de auditor I y su recibo están dentro del envoltorio. El FAV se refiere al ZIP auditado, conservado sin cambios. Para reproducirlo, extrae el envoltorio, ejecuta `sha256sum -c SHA256SUMS`, extrae el ZIP interior en un directorio vacío y ejecuta allí `bash replay.sh`.
