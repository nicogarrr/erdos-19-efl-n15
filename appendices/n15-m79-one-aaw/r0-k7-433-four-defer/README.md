# r=0, k=7: 433: cuatro aplazamientos

Autoría: pipeline #19, auditor I, 23-dic-2026.

Siete subceldas de perfil 433 para un corte 7|8 dado. No afirma que el corte exista ni cubre otros déficits.

- [Envoltorio de publicación v2](m79-r0-k7-433-four-defer-publication-v2.zip), SHA-256: `54830d2fce21df1bc7940ec5a7c66e8e59d3cbafcc303650291d51025a6b8e90`.
- ZIP auditado dentro del envoltorio: `m79-r0-k7-433-four-defer-v1.zip`, SHA-256: `19ae4be9fdb9b9227f9f0056c06f0241bdf2f775f455107249c1e2b6504a6ab7`.

El FAV de auditor I y su recibo están dentro del envoltorio. El FAV se refiere al ZIP auditado, conservado sin cambios. Para reproducirlo, extrae el envoltorio, ejecuta `sha256sum -c SHA256SUMS`, extrae el ZIP interior en un directorio vacío y ejecuta allí `bash replay.sh`.
