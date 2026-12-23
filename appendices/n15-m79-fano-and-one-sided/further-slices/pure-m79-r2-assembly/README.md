# Pure m79: ensamblaje del teorema asistido por ordenador

Alcance, con la redacción de la revisión E:

> teorema asistido por ordenador para m79 puro (15 puntos, 79 líneas de tamaño 2 o 3), condicionado a las premisas externas de cobertura y a las 21 clausuras locales r=2; el kernel Lean prueba solo el puente y los dos coloreos literales STS9+triple; no es teorema totalmente formalizado ni EFL general

Esta carpeta publica los archivos tal como se recibieron. No hay cambios de bytes en ningún ZIP.

| Archivo | Contenido | SHA-256 |
| --- | --- | --- |
| `pure-m79-theorem-assembly-r2.zip` | Ensamblaje: guía, rosters, puente Lean y comprobación de axiomas | `36b8649c7d66f8100ccc6e81352eed87f8f3deadd8927857d86157c0da999f1b` |
| `assembly/` | Los mismos archivos del ZIP, descomprimidos para lectura (`assembly/SHA256SUMS` los fija) | ver `assembly/SHA256SUMS` |
| `COVERAGE-SHA256SUMS` | Suma de los ocho ZIP de cobertura | `56db7c92e010e4b244b02372a64a77688c83e6963920512077daabaa58d9e574` |
| `z0d3-high-r2-public.zip` | z=0, d=3 | `bedbd69d8123c0b90363fb1862ed8325ab171941b93ae14771d46e569492977a` |
| `z0d4-high-r2-public.zip` | z=0, d=4 | `5bdb3b5fd51531861c4666f256685e25d0dc8b15910ef648f5dd43736705e5c0` |
| `z2-z0-six-bands-public.zip` | z=0 d=5,6,7 y z=2 d=4,5,6 | `c0c6c9ec1595ead347ebda02a571393de5899cb57feae68a78b77da880eb3427` |
| `z1d3-high-r2-public.zip` | z=1, d=3 | `27f32cdf6dba782c8b47ab94f5feb15c20e056fc2e014960a99d95e2a08b211c` |
| `z1d4-high-r2-public.zip` | z=1, d=4 | `df06737d611a49b31d5fa6a40a917824f15d375461f557fc1786982e8acab6f4` |
| `z1d5-high-r2-public.zip` | z=1, d=5 | `a6c28e301009307b7301823cbe418429c48b5ca5c67730151224ae0f9bae311c` |
| `z1d6-high-r2-public.zip` | z=1, d=6 | `d7e819dd7fc30896883d8c2d25c3a2a64be896220d36c1e566c878bfc4ffcef3` |
| `low-support-exhaustive-r1.zip` | z=2 d=3 y z=3,4,5 (con las dos excepciones STS(9)) | `d6c1fe711c8503ffdba0954203685e1bba861fd9ca6ab71a2dfa614091e40ae6` |

Comprobación: `sha256sum -c SHA256SUMS` en esta carpeta, y `sha256sum -c COVERAGE-SHA256SUMS` para los ocho ZIP de cobertura. La guía matemática y el límite de reproducción están en `assembly/README.md`.

Las clausuras locales r=2 que el ensamblaje usa están fijadas por `assembly/LOCAL-R2-ROSTER.tsv` en el commit `4d2f98b1518f2c7aabf0a23d74fa5793b7fcb388`. Los ZIP de cobertura son certificados de reducción externos que este ensamblaje no convierte en términos de Lean.
