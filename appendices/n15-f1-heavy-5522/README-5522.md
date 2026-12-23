# Reclamación 77: un quinteto, cuatro pesadas (5,5,2,2)

El resultado admite cero o una solitaria y líneas puras largas arbitrarias, bajo la hipótesis de un único quinteto, con las demás líneas de tamaño a lo sumo cuatro. No reclama otros perfiles ni el cierre general.

## Prerrequisitos y ejecución

Use el apéndice 5523 (`f1_5523_para_reclamaciones.zip`, SHA-256 `46e8188ddebfc5eb2c90e4092ff47a9b01a51829d4befca6c1fa206a48f80ea3`) y su cadena de bancos `5544 → 55Q4 → 5533 → 5523`. Reconstruya `bank-5523.txt` según la prueba de 5523. Mantenga en el mismo directorio `f1_isolated_verify.py`, `f1_isolated_colours.json.gz` y `f1_exterior_automorphisms.txt` de esa cadena. No es necesario repetir el recorrido de perfiles de 5523. Estos insumos no se duplican aquí.

Use Python 3 con comprobaciones activas (sin `-O`) y GNU C++17. Compruebe los insumos y siga las instrucciones de `f1_5522_proof.md`:

```sh
sha256sum -c SHA256SUMS-5522
printf '%s\n' 'ad08a835dca91161f232adf9f43f30f9a0e90cf3f255f4c9ec61c2bf83c03ec1  bank-5523.txt' | sha256sum -c -
```

Los dos suplementos añaden 16 y 32 registros de testigos validados. Se conserva el primer suplemento para reproducir el banco histórico exacto aunque no haga falta para cerrar el perfil. SHA-256 esperados: `bank-5522-v1.txt`, `5cb4e2a435adf00321fec79ec38e328d7fa121fa65cc6de1b719f03d384c033d`; `bank-5522-v2.txt`, `b5caf03f1874dead2ff6505ef9b3db88f3f786d8cbef6dfd89bc8b86a97c5308`.

El recibo de los tres intervalos cubre 4.919 núcleos, 961.314 pares iniciales, 86.559 representantes de pares y cero fallos. SHA-256 del recibo: `21286d78d92c40b0d0f815f3b11113e459ddcf18e954c6d567981c9c9ae452a5`.
