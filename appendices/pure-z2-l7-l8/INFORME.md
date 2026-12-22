# Erdős #19 n=15 — auditoría independiente propio: puro z=2, ℓ=7 y ℓ=8

Fecha: 2026-12-22 ~09:43 CET. **Alcance exacto:** espacios lineales de 15
puntos con z=2 (soporte de líneas ≥3 de 13 puntos), familia pura (toda línea
larga es terna), ℓ=7 y ℓ=8 ternas con soporte completo 13 (m=91 y m=89
líneas totales respectivamente). Son dos filas que constaban «INT completa,
EXT pendiente» en `externa-puro-max5-20261222/INFORME.md` §1 (puro ℓ5..26,
9/22 EXT aceptadas). Esto es una **reproducción independiente completa de
ambas filas**: enumeración propia de órbitas + coloreo 15 colores de cada
representante + verificador independiente en otro lenguaje. Candidatas a
EXT si cabina las acepta; no publicado en cabina, hitos no editados.
No cierra puro entero (quedan ℓ9–12, ℓ18, ℓ21–26 sin EXT), ni z=2, ni
n=15, ni #19.

## 1. Método (propio, sin código ni datos del productor)

**Generación por niveles** (`audit_puro.cpp`, C++): representantes de órbita
bajo S₁₃ para ℓ=0..L. Desde cada representante de nivel ℓ se añade toda
terna par-disjunta (intersección ≤1 con cada terna presente) y se deduplica
por forma canónica. Poda de soporte: solo se conservan packings con
soporte ≥ 13−3(L−ℓ), los que aún pueden llegar a soporte 13.

Completitud: toda órbita de nivel ℓ+1 que pasa la poda tiene un miembro al
que, borrándole una terna, queda un packing de nivel ℓ que también pasa su
poda (el soporte baja ≤3), luego isomorfo a un representante de nivel ℓ;
añadir a ese representante la terna correspondiente produce un miembro de
la órbita, que la deduplicación conserva. Al final se filtra soporte=13.

**Forma canónica propia:** multiconjunto de patrones de punto (patrón =
conjunto de ternas que contienen el punto), con las ternas ordenadas por
tipo (puntos privados, suma de grados, grado de intersección) y minimizado
sobre permutaciones de ternas dentro de cada clase de tipo. El
multiconjunto de patrones determina la incidencia salvo permutar puntos y
ternas, y todo isomorfismo manda ternas a ternas del mismo tipo; por tanto
dos packings son isomorfos sii sus formas canónicas coinciden (la
restricción a permutaciones dentro de tipo no pierde isomorfismos: el
isomorfismo induce una permutación dentro de tipo entre los patrones
reetiquetados por rango, y los mínimos sobre ese grupo coinciden).

**Coloreo:** por representante, espacio completo de 15 puntos (13 del
núcleo + 2 exteriores): ℓ ternas + línea-par por cada par no cubierto
(91 líneas si ℓ=7, 89 si ℓ=8). DSATUR exacto con backtracking, 15 colores,
líneas secantes con colores distintos. El testigo se guarda en
`reps_l7.txt` / `reps_l8.txt`; colorear el representante colorea su órbita.

**|Aut| y órbita etiquetada:** permutaciones de ternas que preservan el
conteo de patrones × factoriales de las clases de patrón; órbita
S₁₃-etiquetada = 13!/|Aut|.

**Verificador independiente** (`checker.py`, Python, implementación
separada): re-parsea los representantes y comprueba ternas par-disjuntas,
soporte 13, formas canónicas dos a dos distintas (no isomorfos), |Aut|
recalculado, órbita×|Aut|=13!, y el testigo de coloreo punto a punto (en
cada punto, colores distintos). `test_checker.py`: ejemplo válido,
invariancia canónica bajo isomorfismo y 4 rechazos (color repetido en
secantes, par repetido, representante isomorfo duplicado, soporte/par
inválido). Limitación honesta: productor y verificador comparten la
*definición* matemática de forma canónica (demostrada arriba); la
independencia es de implementación, no de definición. La completitud
descansa en el argumento de generación + coincidencia de conteos con el
manifiesto (abajo), no en el checker.

## 2. Resultados

| ℓ | órbitas propias | manifiesto cabina | coloreados | nodos DSATUR | suma etiquetada S₁₃ propia |
|---|---|---|---|---|---|
| 7 | **380** | 380 órbitas | 380/380 | 35.025 | 441.266.225.400 |
| 8 | **4.249** | 4.249 órbitas (4.242 AP + 7 DSATUR) | 4.249/4.249 | 389.022 | 12.731.553.034.200 |

Conteos por nivel (con poda de soporte; no son el censo sin poda de niveles
intermedios): objetivo ℓ=7 → 1, 1, 2, 5, 16, 54, 216, 380.
Objetivo ℓ=8 → 1, 1, 2, 5, 16, 54, 250, 1.378, 4.249.
Candidatos generados en el último nivel: 8.120 (ℓ=7), 65.753 (ℓ=8).

**Reconciliación de denominadores:** las «etiquetadas» del manifiesto
(ℓ=7: 1.133.265; ℓ=8: 137.920.720) **no** son el conteo S₁₃-etiquetado de
packings sobre el núcleo fijo de 13 puntos: ese conteo, sumando
13!/|Aut| sobre las órbitas, es 441.266.225.400 (ℓ=7) y
12.731.553.034.200 (ℓ=8), sin cociente entero simple respecto a las
cifras del manifiesto. Deben ser un conteo enraizado/fijado por perfil
(p. ej. con partición de grados fijada; el manifiesto cita «20
particiones» en ℓ=7), cuya definición no consta en el registro. El
denominador comparable, el de órbitas, coincide exactamente en ambas
filas. No citar las «etiquetadas» del manifiesto como etiquetadas S₁₃.

## 3. Comandos y resultados

```
g++ -O2 -std=c++17 -o audit_puro audit_puro.cpp
./audit_puro 7   # 380 orbitas, coloreados 380/380, 0.40s
./audit_puro 8   # 4249 orbitas, coloreados 4249/4249, 11.8s
python3 test_checker.py            # TODOS LOS TESTS OK
python3 checker.py reps_l7.txt reps_l8.txt
# reps_l7.txt: 380 representantes OK, suma etiquetada S13 = 441266225400
# reps_l8.txt: 4249 representantes OK, suma etiquetada S13 = 12731553034200
# TOTAL OK: 4629 representantes verificados   (32.2s)
```

Logs del productor: `run_l7.log`, `run_l8.log`.

SHA-256:
- `audit_puro.cpp` `96a3098ea123254668f60b3eac32deccd61dc76e23091859d67aa145f26dc58d`
- `checker.py` `90c2bf529a5f09b2bb3d71c1074f60d458f21e983ca77dbbfdda2ba6a46d8f3f`
- `test_checker.py` `526ab40cf9040482d3d93cd64be379748072f7af30dd6210012766d832775069`
- `reps_l7.txt` `ad3f6eb4bac609a1efa12f1ed4a8cf04ace4c3752a249e2da21e86fcfa693db9`
- `reps_l8.txt` `bfd447c66cfee641a6ffff1694db7f01a230f682c17fd7e22fbe66f48f038228`

## 4. Qué prueba y qué NO prueba

Prueba (en su alcance): toda configuración pura z=2 con ℓ=7 o ℓ=8 ternas y
soporte 13 es isomorfa a uno de los 380 / 4.249 representantes enumerados
—conteos que reproducen los del manifiesto interno— y cada representante
tiene testigo literal de coloreo con 15 colores del espacio completo,
verificado por implementación independiente. Es la auditoría externa que
faltaba para estas dos filas, pendiente solo de aceptación en cabina
(pasaría puro de 9/22 a 11/22 EXT si se acepta).

No prueba: ninguna otra fila pura (ℓ9–12, ℓ18, ℓ21–26 siguen EXT
pendiente), ni mixto, ni z≠2, ni n=15 entero, ni #19. No valida la
definición de «etiquetadas» del manifiesto (solo muestra que no es el
conteo S₁₃). Sin publicación en cabina ni edición de hitos/registro, por
instrucción.
