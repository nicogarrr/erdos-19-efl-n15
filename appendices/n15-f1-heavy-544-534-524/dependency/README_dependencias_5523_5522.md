# Insumos de reconstrucción de banco para 544, 534 y 524

Estos archivos son únicamente bancos de coloraciones exteriores y selecciones libres, con sus verificadores. Los nombres 5523 y 5522 identifican insumos históricos, no enunciados que se reivindiquen con su distribución. No se incluyen argumentos, enumeradores ni recibos de esos dos perfiles. Este complemento no afirma ninguna cota o cierre para ellos, y no depende de que sus replays de perfiles pasen. El `544` usa el banco final como conjunto de testigos comprobados individualmente.

A partir de `bank-5533.txt`, SHA-256 `116ac7530a8cbe0c8f3f49b6c104a8d98dfa21bc5271086a69f03f6b2aaa480f`, y de `f1_isolated_verify.py` y `f1_isolated_colours.json.gz` del apéndice autocontenido 5544 en este directorio:

```
sha256sum -c SHA256SUMS_dependencias_5523_5522
python3 f1_verify_5523_extra_v1.py < bank-5533.txt > bank-5523.txt
python3 f1_verify_5522_extra_v1.py < bank-5523.txt > bank-5522-v1.txt
python3 f1_verify_5522_extra_v2.py < bank-5522-v1.txt > bank-5522-v2.txt
```

SHA-256 esperado de `bank-5523.txt`: `ad08a835dca91161f232adf9f43f30f9a0e90cf3f255f4c9ec61c2bf83c03ec1`. SHA-256 esperado de `bank-5522-v2.txt`: `b5caf03f1874dead2ff6505ef9b3db88f3f786d8cbef6dfd89bc8b86a97c5308`. El verificador solo añade una variante cuando su coloración exterior es propia, preserva cinco selecciones libres y distintas por privada y respeta capacidad cuatro de cada color. Los insumos no incluyen los materiales de Dots.
