# Lean: ensamblador por índices para cortes r=2

Capa aditiva de dos archivos Lean para el caso puro de 79 líneas sobre 15 puntos. Usa la lista fija `R2Gap.all` y no añade pruebas de coloreo de celdas. Un índice se puede inscribir solo con una demostración de su `Closure` completa, para todas sus asignaciones puras posibles. Las pruebas del conjunto inscrito y de su complemento quedan separadas. El indicador `witnessed` no es una prueba de coloreo.

`r2_given_cut_iff_indexed` demuestra que colorear todos los packs **dado** un corte con `r=2` equivale a aportar los cierres de las 23 bandas registradas y los de las 108 celdas residuales. Las celdas residuales se reparten en 81 con `h≤6`, 21 con `h=7, 3≤k≤5` y seis con `h=7, k=2`. Los 23 cierres registrados son las 21 bandas de `h≥8` y `h=7,k=0,1`. El resultado no prueba que todo pack tenga un corte con `r=2`. Este módulo no incorpora ningún cierre: sus 108 celdas siguen siendo obligaciones de prueba. El complemento tendría 105 entradas si se incorporaran los cierres de las tres orientaciones h1/k0 (`[3,4,5]`, índices desde cero); este overlay no los incorpora ni acredita celdas nuevas.

## Reproducción desde la base pública

- Archivo base: [h1-k0-lean-kernel-sources.zip](https://raw.githubusercontent.com/nicogarrr/erdos-19-efl-n15/5286970334063434aa36ce79987cf2e442a410d8/appendices/n15-m79-fano-and-one-sided/further-slices/pure-m79-colour-assembly/lean/sources-h1-k0/h1-k0-lean-kernel-sources.zip)
- SHA-256 de la base: `47bbda12c59452f2001cb792ad642253d34ed230305cffdda3f0d26f0d951133`
- Lean 4.37.1; Mathlib `58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf`, según el manifiesto de la base.

En Linux, con Bash, `curl`, `unzip`, `sha256sum`, `git` y [Elan](https://github.com/leanprover/elan) (o Lean y Lake 4.37.1 en `PATH`), ejecuta desde la carpeta del overlay:

```sh
bash verify.sh
# O, si ya tienes el ZIP público exacto:
bash verify.sh /ruta/a/h1-k0-lean-kernel-sources.zip
```

El script verifica ambos manifiestos, extrae la base en una carpeta temporal e instala los dos archivos sin modificar las fuentes de la base. Necesita red para obtener las dependencias fijadas de Lean. Compila solo `EFLF3.WeakCut.R2GapIndexLedger` con avisos fatales y compara las firmas y la salida de `#print axioms` con su SHA-256 fijado. No compila `H1GapFinal` ni reconstruye sus tablas. El ensamblador usa únicamente `propext`, `Classical.choice` y `Quot.sound`; el recuento de 108 no usa axiomas.
