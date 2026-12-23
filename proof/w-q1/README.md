# W q=1: pintura ordinaria para h4/k0

`w-q1-palette.jsonl` copia sin cambiar bytes la única fila con una triple WWW del banco `r2-low-cut/src/ref/w-portfolio.jsonl`, pin `4d2f98b1518f2c7aabf0a23d74fa5793b7fcb388`, SHA-256 `72b9170df85bca704430247b216d5f7a781bad142e851138f7e92e0fa4500541`. Es un extracto con auditoría, no un catálogo nuevo de paletas.

Datos: `pure` contiene la triple representante `(0,1,2)`; `bank` lista las 14 pinturas. `k` conserva el ID en el portfolio original y `n` conserva sus conteos originales (no son premisas de h4/k0). Los 26 hue de cada pintura corresponden a la triple y a los 25 pares que la triple no posee, en orden lexicográfico mezclado de tuplas. Las etiquetas W son 0..7. La comprobación reconstruye esas 26 líneas, exige hue 0..7 y verifica que no se repita un hue en líneas incidentes al mismo W. Para cobertura, se permutan las ocho etiquetas de la triple representante y se exige que su órbita sea exactamente el conjunto de las 56 ternas de W.

Para h4/k0, los cuatro pares virtuales de las AWW están entre esos pares W. No se exige que tengan cuatro hue distintos; se usa la pintura propia del esqueleto y se transfieren sus hue a las AWW correspondientes, retirando los pares virtuales. El recibo certifica q=1; para q=2..7 se usan los bancos separados ya auditados. No certifica ensamblado Lean.
