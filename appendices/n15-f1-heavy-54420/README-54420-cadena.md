# Reclamación 89: cadena de insumos y perfil (5,4,4,2,0)

Este complemento reconstruye el banco necesario y verifica únicamente el perfil exacto `(5,4,4,2,0)`, con quinta fila vacía. No incluye una solitaria. Los archivos denominados `5443` son solamente testigos de coloraciones exteriores y sus validadores; su inclusión no reivindica ese perfil ni depende de un replay sobre él.

## Dependencia previa

Use el apéndice `(5,4,4,4,0)`, `f1_54440_para_reclamaciones.zip` con SHA-256 `c31c495f2636ede586b58b5a10b27c76451fc704d5ae5cda04a9993a13114175`, y la cadena descrita en ese apéndice para reconstruir `bank-54440.txt`. SHA-256 `049bee4c6e194a788139052ca264cedde2b30a76d76342d4792e0dfcf9c97165`. Se reutilizan el catálogo exterior, el módulo `f1_isolated_verify.py` y los automorfismos de la reclamación 75 que trae esa cadena. Este complemento no duplica esos archivos ni los bancos.

## Reconstrucción y verificación

Extraiga este ZIP en el mismo directorio. Con Python 3 sin `-O`, `sha256sum` y GNU C++17:

```sh
sha256sum -c SHA256SUMS-54420
sh reconstruir-54420.sh
```

El script valida los dos suplementos de 33.404 y 580 testigos que construyen `bank-5443-v2.txt` desde 54440. Comprueba la coloración exterior propia de cada variante completa, los cinco colores libres distintos por privada y la capacidad cuatro por color. Luego valida las 136 variantes de 54420. SHA-256 de `bank-5443-v2.txt`: `eb50793b42aa680ec8a5f06a1a13a70604f8abf27a8e53eaae8745c925edc06c`; de `bank-54420.txt`: `42b624f14f9c667c9a044ff366d5e5172b4ef074d20643fdc7a53ab4b6c39566`.

Con el banco final ya generado, compile `f1_54420.cpp` y ejecute los siete intervalos de `f1_54420_proof.md`. El recibo original SHA-256 `8ae2c57f4d3df78506c1c49b3f692530f5f6f5e9bfb03154b18711d65d91c459` cubre 4.919 núcleos y cero fallos. Los suplementos reconstruyen el insumo desde testigos comprobables, sin invocar ningún enumerador de perfiles anteriores.
