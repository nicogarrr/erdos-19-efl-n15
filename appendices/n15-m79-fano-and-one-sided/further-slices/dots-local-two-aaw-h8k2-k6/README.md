# Dots: cortes fijos h=8, r=2, k=2 a 6

Cada paquete prueba el transporte local a una coloración propia con 15 colores en el dominio que indica. Se da un corte `A7|W8` de un espacio lineal de 15 puntos con 13 triples y las demás líneas pares: ocho triples `AWW`, dos `AAW` y tres puros (`p+q=3`). Cada banda admite los cuatro repartos de los triples puros y los tres tipos de intersección de las excepciones (disjuntas, punto común en A o punto común en W). Los perfiles omiten ceros finales. No se afirma que exista un corte de este tipo en cada espacio ni se prueba el problema 19 completo.

| Banda | Perfiles | Paquete y revisión |
| --- | --- | --- |
| k=2 v2 | `221111`, `311111` | [Paquete](cabina-dots-h8-k2-v2.zip), FAV de E. |
| k=3 | `22211`, `32111`, `41111` | [Paquete](cabina-dots-h8-k3.zip), FAV de E. |
| k=4 | `2222`, `3221`, `3311`, `4211` | [Paquete](cabina-dots-h8-k4.zip) y [enlace de pines](cabina-dots-h8-k4-pin-link.zip). B confirmó las dependencias locales; FAV sin condiciones pendientes. |
| k=5 | `431`, `422`, `332` | [Paquete](cabina-dots-h8-k5.zip) y [enlace de pines](cabina-dots-h8-k5-pin-link.zip). B confirmó las dependencias locales; FAV sin condiciones pendientes. Este paquete de Dots es distinto del kit `h8/k5 v2` de la otra línea de pruebas. |
| k=6 v2 | `44` | [Paquete](cabina-dots-h8-k6-v2.zip), FAV de C para el transporte local condicionado a las premisas ya firmadas: A221 y banco W v3 de dos dobles. |

Para k=6 v2 se usan los módulos locales del [pin v3](https://github.com/nicogarrr/erdos-19-efl-n15/blob/f6ad6f7acf121fec4c82ffdbec578eedd42c1291/appendices/n15-m79-fano-and-one-sided/further-slices/r2-low-cut/README.md). La prueba v2 no depende del banco cíclico. El paquete conserva el ZIP original `h8-k6-transport-proof.zip` (SHA-256 `cbb4cb101dca91aac545a48a251ad8a00b299938e8bfc39cbab7b46739f80a2b`). Para k=4, `PIN-SHA256SUMS` comprueba los 19 ficheros del enlace de pines; el `SHA256SUMS` que trae ese ZIP es del árbol más amplio, por lo que enumera ficheros no incluidos.

Los siete ZIP se publican sin cambios de bytes. Los fija [SHA256SUMS](SHA256SUMS). Este depósito no reemplaza ninguna de las entradas del roster del ensamblaje de m79.
