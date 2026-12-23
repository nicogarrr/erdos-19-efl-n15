# W9 P=9: tres bajos no saturados y alguna ancla vacía

Adenda privada para auditoría. Usa la notación y las listas del pin restringido `8a3f2f78bf28ad580179d345315d33ec4f0f349294c61c50492423a2f25207b5`. Sea W el conjunto de nueve exteriores al sexteto único A en un espacio lineal de quince puntos, sin otras líneas de tamaño mayor que cuatro. En su torso se cuentan P,t,q pares, ternas y cuádruplas. En w se denota por s(w)=t_w+2q_w el excedente y por b(w) las levantadas. Sea e el número de anclas vacías.

**Proposición.** Si P=9, min s=2, existen tres bajos (puntos con s=2) y todos son no saturados, esto es b(w)<6−e para los tres, con e≥1, entonces hay un coloreo de líneas con 15 colores. Es sólo el residual complementario de la adenda de a lo sumo dos bajos activos. Se recorre un número finito de torsos, máscaras de pureza y particiones de los nueve pares; no se enumeran coloraciones ni asignaciones de ternas a anclas.

## 1. Geometría y reducción exacta

Un bajo tiene grado de pares 4 o 5, de la identidad d_P(w)+2t_w+3q_w=8. Si hay tres bajos, la suma de sus grados de pares es al menos 12, y a lo sumo tres pares pueden contribuir doble. Como P=9, necesariamente los tres grados son cuatro, los bajos forman un triángulo en el leave, y todo par proyectado toca algún bajo. En particular un matching de pares proyectados tiene tamaño a lo sumo tres; una fila con p(a)=4 no tiene ningún genuino (para dejar uno tendría que levantar cuatro pares disjuntos). Cada bajo está en dos ternas y cuatro pares del torso, y no coincide con otro bajo en ninguna terna. De ahí t≥6 y q≤1 para t+2q=9.

Fije un bajo en 0, sus dos ternas en 056 y 078, y sus cuatro pares en 01,02,03,04. El replay independiente recorre los 65.780 candidatos etiquetados para los otros cinco pares en 625 órbitas bajo el estabilizador explícito de esos bloques; verifica órbitas disjuntas y cobertura total. En cada representante, la enumeración de cobertura exacta ensaya todas las familias de cuádruplas disjuntas por pares y las ternas que cubren el resto, y verifica el torso literal de cada solución. Con el requisito de tres bajos hay exactamente tres descomposiciones sobre representantes (una con q=1 y dos con q=0). Las definiciones y la reducción coinciden con el caso de dos ternas del pin, pero no se confía en una tabla externa de representantes.

## 2. Certificado de α y de fusiones compatibles

Para cada una de las tres descomposiciones hay quince bloques de torso que tocan algún bajo. El replay recorre todas las máscaras de cuáles de esos quince son puros, sin exigir que tal máscara proceda de un patrón de anclas realizable. Por cada e∈{1,…,5}, retiene las máscaras con b(w)=6−(número de bloques puros por w)<6−e en cada bajo. Con e=6 no puede haber un bajo activo. Toda instancia real entra en el recorrido, incluso aunque los bloques que no tocan bajos se levanten arbitrariamente: ninguno de éstos es un par proyectado y no se necesitan para la elección de α.

El replay certifica por cada máscara una de dos opciones:

- Una clase de k≤3 bloques puros disjuntos que cubre los tres bajos y recibe α.
- e=1, una clase de k≤2 bloques puros disjuntos que cubre dos bajos y deja al tercero y con b(y)=4. Se designa ese y para el remate dirigido. Si hace falta aislar el color de un par proyectado levantado que no toca y, la clase α puede conservarse y la fusión evitar ese par, cualquiera que sea.

Para verificar que la opción realmente precolorea, note que hay m=18−q bloques, así que una clase de k puros para α requiere todavía max(0,4−q−k) fusiones compatibles entre pares proyectados. Se excluyen de las fusiones los pares de la clase α, más, en la segunda opción, el par cuyo color se quiera aislar. Se recorren todas las particiones de los nueve pares en partes que son matchings (los pares puros pueden ser singletons). Las parejas compatibles son pares disjuntos de partes distintas. El verificador calcula, por ramificación exacta, el menor tamaño máximo de un matching de fusiones en todos esos patrones, tras cada supresión de hasta tres pares. Comprueba para la segunda opción todas las supresiones que podrían aislar un par levantado fuera de y, conservando el mismo α. La clase α y las fusiones proporcionan un precoloreado propio del torso y de las levantadas por ancla; los bloques restantes tienen colores individuales.

Recibo: 110.355 pares (máscara, e) admitidos en los tres torsos normalizados. En 75 se usó la segunda opción; el resto admitió la primera. Se verifica en particular que algunos casos necesitan una clase de tres si se exige cubrir todos los bajos con α. Hay controles de geometría de leave realizable y ausente, y rechazo al quitar o repetir un bloque.

## 3. Remate, con las pérdidas por columna incluidas

Para una fila a, sean p(a) sus levantadas y Q(a) la suma de sus tamaños proyectados menos uno por levantada. Para el par genuino aw, tras el torso, la lista tiene al menos 6+s(w)−p(a)+ε(w) colores, donde ε indica α en w. Sus grados de fila y columna son 9−p(a)−Q(a) y 6−b(w). Todo genuino está en una fila p≤3 por la geometría de la sección 1.

En la primera opción, en los tres bajos vale ε=1. En todos los demás puntos s≥3; por tanto todas las listas dominan ambos grados y se aplica BKW directamente.

En la segunda opción, en y hay exactamente dos genuinos: vy hacia la única ancla vacía v, y ay hacia una única ancla no vacía a. Se pinta sólo vy para el arranque. Si Q(a)≥2, tome cualquier color permitido: ay pierde a lo sumo un color, que se absorbe porque s(y)+Q(a)≥4. Si Q(a)=1, la única levantada de a es un par proyectado que no toca y. Aísle su color β al precolorear (la sección 2 lo certifica) y use β en vy: está disponible en y por ser individual en el torso y distinto de α, y ya estaba prohibido en la fila de ay. Así ay no pierde ningún color de su lista. Su grado de columna restante es uno y la cota de fila se conserva en ambos casos. En el resto de columnas las únicas listas que pueden perder un color son las de la fila vacía v, cuyo grado de fila baja en uno; en los otros dos bajos ε=1 y en los altos s≥3, por lo que las listas también dominan el grado de columna. Ninguna otra lista cambia. Aplique BKW.

Referencia: O. V. Borodin, A. V. Kostochka y D. R. Woodall, *List edge and list total colourings of multigraphs*, teorema 3, https://doi.org/10.1006/jctb.1997.1780. Replay: `python3 replay.py` con `compat_table.py` en el mismo directorio; Python 3, sin paquetes externos.
