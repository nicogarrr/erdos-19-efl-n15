# Lean: integración de tres cierres existentes de h1/k0

Este overlay incorpora al [ensamblador por índices](https://github.com/nicogarrr/erdos-19-efl-n15/blob/11f6a93984ed1a2f03decf8c16dd2b9383c18083/appendices/n15-m79-fano-and-one-sided/further-slices/r2-index-assembly/README.md) tres cierres ya probados de `R2Gap.all` (índices desde cero): [3] A-común, [4] W-común y [5] disjunta. Cada uno tiene `h=1,k=0`. El módulo no añade una demostración nueva de coloreo.

`R2Gap.h1ImportedSlots_closed` reúne las tres pruebas completas, importadas de `H1GapFinal`. `Pack.colour_of_given_r2_cut_with_h1` sigue pidiendo un corte dado con `P.r c = 2`, los cierres de las 23 bandas registradas y las 105 entradas del complemento de esta selección. El número 105 no es un recuento global de celdas abiertas. El teorema no produce un corte con `r=2` ni afirma que todo pack sea coloreable sin esas hipótesis.

## Versiones y comprobación

- [ZIP base h1/k0](https://raw.githubusercontent.com/nicogarrr/erdos-19-efl-n15/5286970334063434aa36ce79987cf2e442a410d8/appendices/n15-m79-fano-and-one-sided/further-slices/pure-m79-colour-assembly/lean/sources-h1-k0/h1-k0-lean-kernel-sources.zip): SHA-256 `47bbda12c59452f2001cb792ad642253d34ed230305cffdda3f0d26f0d951133`.
- [Ledger](https://github.com/nicogarrr/erdos-19-efl-n15/blob/11f6a93984ed1a2f03decf8c16dd2b9383c18083/appendices/n15-m79-fano-and-one-sided/further-slices/r2-index-assembly/EFLF3/WeakCut/R2GapIndexLedger.lean): SHA-256 `e1257eea5110324bbe94126a87cd003a0893b61438b53c69e8b38c95ba6ad776`.
- Lean `4.37.1`, Mathlib `58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf`, y dependencias según el manifiesto de la base.

Verifica el ZIP de la base, extráelo y ejecuta `sha256sum -c SHA256SUMS` en la raíz extraída. Si aún no hay objetos del build exacto, sigue el README de la base: descarga la caché de Mathlib con `lake exe cache get` y la lista `mathlib-imports.txt`, y usa `lake env python3 verify.py --jobs 1` para producir `.h1-rebuild`. Usa un solo trabajador si la memoria es limitada. Este paso compila los 467 módulos existentes; su verificador no trata sus avisos históricos como errores.

Añade el ledger fijado en `EFLF3/WeakCut/R2GapIndexLedger.lean` y los dos archivos Lean de este overlay en sus rutas. Con los objetos del build exacto ya disponibles, la comprobación corta recompila solo dos módulos y verifica la salida del consumidor:

```sh
lake env bash -s <<'REPLAY'
set -euo pipefail
out=$(mktemp -d)
trap 'rm -rf -- "$out"' EXIT
cp -as "$PWD/.h1-rebuild/." "$out/"
rm -f "$out/EFLF3/WeakCut/R2GapIndexLedger.olean"* \
      "$out/EFLF3/WeakCut/R2GapIndexLedgerH1.olean"*
export LEAN_PATH="$out:$LEAN_PATH"
lean -j1 -DwarningAsError=true -R . \
  -o "$out/EFLF3/WeakCut/R2GapIndexLedger.olean" \
  EFLF3/WeakCut/R2GapIndexLedger.lean
lean -j1 -DwarningAsError=true -R . \
  -o "$out/EFLF3/WeakCut/R2GapIndexLedgerH1.olean" \
  EFLF3/WeakCut/R2GapIndexLedgerH1.lean
lean -j1 -DwarningAsError=true -R . \
  checks/R2GapIndexLedgerH1Axioms.lean | tee "$out/axioms.txt"
printf '%s  %s\n' 7e716b2d4a4cc836c0f8eb4ace51a8d6bc8f51ce25440dc9bf17c4c5b57a661f \
  "$out/axioms.txt" | sha256sum -c -
REPLAY
```

Los dos teoremas nuevos y los tres cierres importados usan únicamente `propext`, `Classical.choice` y `Quot.sound`. El replay del productor compiló los 467 módulos de la base más los dos locales; los dos locales y el chequeo pasaron con avisos fatales.
