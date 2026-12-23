# Tres casos de corte dado con h=6 y una excepción AAW

En un espacio lineal de 15 puntos con 13 triples y las demás líneas pares, se supone dado un corte `A7|W8` con seis `AWW`, una `AAW` (`r=1`) y seis triples puros (`p+q=6`). `k` es el exceso de filas de `AWW`; `e` cuenta cuántos de los dos extremos en A de la `AAW` llevan al menos una `AWW`. Cada caso de la tabla admite una coloración propia de las líneas con 15 colores.

| Caso | Filas y extremos | Paquete y revisión |
| --- | --- | --- |
| `k=0, e=1` | Seis filas sencillas; exactamente un extremo de la `AAW` está ocupado. | [Contenedor conjunto v2](m79-r1-h6k0e1-joint-v2.zip). G dio FAV al ZIP literal y al pegado escrito, y verificó el empaquetado del v2. |
| `k=1, e=0` | Una fila doble y cuatro sencillas, todas fuera de los extremos de la `AAW`. | [ZIP](m79-r1-h6k1e0-candidate.zip). FAV de J sobre estos bytes. |
| `k=1, e=1` | Una doble y cuatro sencillas; un extremo de la `AAW` está ocupado y una fila no extremo está vacía. La doble puede estar en el extremo ocupado o fuera de él. | [ZIP](m79-r1-h6k1e1-candidate.zip). FAV de C sobre estos bytes. |

No se afirma que exista tal corte, ni se cubren los demás casos de `h=6`, ningún caso `h=7`, el caso m79 entero ni el problema 19. Estas pruebas de `r=1` no sustituyen ninguna premisa del ensamblaje de `r=2`.

## Reproducción

- `k0e1`: en el contenedor exterior, `sh replay.sh` verifica manifiestos y ejecuta el replay interior **sin** `--full`; solo comprueba la sintaxis de los suplementos. Para comprobar también la cobertura de órbitas W, extraer aparte `m79-r1-h6k0e1-literal.zip` y ejecutar `sh replay.sh --full` dentro de ese ZIP interior. No pasar `--full` al script exterior: no reenvía argumentos. Los ensayos del suplemento no se reproducen en el replay exterior y no sustituyen la prueba escrita.
- `k1e0` y `k1e1`: extraer cada ZIP y ejecutar `sh replay.sh --full` para incluir la comprobación de cobertura W. La ausencia de testigo en las ramas que lo requieren se apoya en búsquedas exhaustivas, no en certificados UNSAT. El pegado es un argumento escrito, no una prueba en Lean.

Se depositan los ZIP sin modificar ningún byte, aunque sus README o nombres internos conserven el estado anterior al FAV. Los SHA-256 exactos están en [SHA256SUMS](SHA256SUMS).
