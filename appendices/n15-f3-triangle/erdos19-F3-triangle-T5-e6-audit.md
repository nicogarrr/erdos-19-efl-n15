# Acta de auditoría independiente: triángulo F3, T=5, e=6

Autor del resultado: **Nicolás Iglesias García** ([contacto](mailto:nicoiglesiasgarcia10@gmail.com)).

**FAV, prueba asistida por ordenador.** 22 de diciembre de 2026.

## Alcance

Espacio lineal de 15 puntos con exactamente tres quintetos y ninguna recta mayor. Los quintetos se cortan dos a dos en tres puntos distintos. Hay exactamente cinco triples transversales privados y seis largas exteriores (triples o cuádruples que tocan los tres puntos exteriores). Se verificó que todas las rectas admiten una coloración propia con a lo sumo 15 colores. El resultado no afirma nada sobre otros valores de T o e, otras ramas ni Erdős #19 en general.

## Resultado y evidencia

- Archivo original recibido: `candidato.zip`, SHA-256 `e93c0e3954f3fae41fd7eab7bb8f40c6c545c1d7d4cfdfb3662cbd6ec260f299`. El manifiesto original cubre exactamente sus 818 otros miembros; se cotejaron todas las huellas.
- Se revisó la normalización. Las tres capas exteriores son invariantes: M usa al menos un par exterior, P tiene un exterior y ninguna intersección de quintetos, J son tres familias compatibles de emparejamientos parciales. La normalización sucesiva por estabilizadores es exhaustiva y no depende del éxito del coloreador. El límite M/P de seis es necesario y preserva todas las completaciones con e=6.
- Replay C++17 con aserciones de los 381 intervalos disjuntos de los nueve núcleos: 10.427 filas M, 15.195.518 familias M/P y 155.844.504 perfiles. Se comprobó literalmente la coloración y la cobertura exacta de los 105 pares por perfil; 327 intentos de búsqueda fueron rechazados antes del éxito, ninguno sin testigo final. Código de retorno 0 y stdout/stderr idénticos a los aportados en cada intervalo. También se reejecutaron y cotejaron byte a byte los 9 contadores sin color y los 9 de solape.
- Recuento de dominio independiente: `independent-domain.cpp` aplica Burnside sobre el estabilizador de cada núcleo. Las no-J fijas son uniones compatibles de ciclos de marcas. Las J fijas se cuentan multiplicando polinomios de emparejamientos por ciclos de alas, filtrados por compatibilidad con las marcas no-J. El archivo `burnside-0-9.txt` da índice, máscara, tamaño del estabilizador, las siete cuentas para noJ=0..6 y total. Coinciden las nueve cuentas de alcance y el descuento no-J<=1: 6.019 + 376.612 = 382.631; quedan 155.461.873 perfiles fuera de ese solape. `independent-overlap.py` también obtiene las 3.834 familias privadas etiquetadas por compatibilidad de ternas, los nueve núcleos y el solape por separado. Burnside no revalida las coloraciones.

## Reproducción

1. `sha256sum -c SHA256SUMS`; luego `unzip candidato.zip`. Compruebe el manifiesto original desde el directorio extraído. Ningún archivo de salida literal conserva una asignación de colores individual: para verificar cada asignación hay que ejecutar el código.
2. `python3 reconcile.py status` coteja los recibos de auditoría en `fresh/` con todos los intervalos originales y sus filas de referencia.
3. Para un nuevo replay, aparte `fresh/`, compile `c++ -std=c++17 -O3 -march=native erdos19-F3-n15-T5-e6/src/runner-t5-e6.cpp -o colour` (sin `-DNDEBUG`; se puede omitir `-march=native`). Ejecute `python3 reconcile.py run 200000000 2` o use un límite menor repetidamente. Cada recibo se guarda sólo tras verificar retorno, stdout y stderr. Con `python3 reconcile.py status` se ve el avance persistido.
4. Para repetir los contadores originales sin color, compile de la misma forma `src/count-t5-e6.cpp` y `src/overlap-t5-e6.cpp` y ejecute cada uno con índices 0..8; las salidas están en `fresh-nocolor/`.
5. `c++ -std=c++17 -O3 independent-domain.cpp -o burnside && ./burnside > burnside-nuevo.txt && cmp burnside-nuevo.txt burnside-0-9.txt`; `python3 independent-overlap.py`. Se requiere Python 3 y C++17 con libstdc++ para el recuento C++ de dominio, que usa los iteradores de bits de esa biblioteca.
