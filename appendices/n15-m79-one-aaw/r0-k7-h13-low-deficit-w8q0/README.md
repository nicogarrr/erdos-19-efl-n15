# r=0, k=7: h13 de bajo déficit: W8, q=0

Autoría: pipeline #19, auditor I, 23-dic-2026.

Cinco subceldas de bajo déficit, con h=13 y p=q=0, para un corte 7|8 dado. No afirma que el corte exista ni cubre otros perfiles.

- [Envoltorio de publicación v2](m79-r0-k7-h13-low-deficit-w8q0-publication-v2.zip), SHA-256: `d5581ab8f8e643ebd615fb1b113c9d3ac72916cbf1233bddeac03ffac6829810`.
- ZIP auditado dentro del envoltorio: `m79-r0-k7-h13-low-deficit-w8q0-v3.zip`, SHA-256: `0e5935e9cd9b3217e1caaddbdf504695de1cbc2694e9188547192ed64b1260c7`.

El FAV de auditor I y su recibo están dentro del envoltorio. El FAV se refiere al ZIP auditado, conservado sin cambios. Para reproducirlo, extrae el envoltorio, ejecuta `sha256sum -c SHA256SUMS`, extrae el ZIP interior en un directorio vacío y ejecuta allí `bash replay.sh`.
