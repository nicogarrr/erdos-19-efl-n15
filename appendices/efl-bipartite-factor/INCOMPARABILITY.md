# Problema 19 de Erdős: dos criterios de completado incomparables

Resultados sobre sistemas lineales cuyas únicas líneas de tamaño mayor que dos son ternas. No se afirma censo ni cierre de ningún orden. Comparamos solo el flujo por clases de color y el factor bipartito con listas locales en sus formulaciones fijadas al final.

## Obstrucción para todas las paletas

En una coloración de las ternas con `t<n` colores reservados, sea `C(v)` el conjunto de colores de ternas que contienen a `v` y `d_v=|C(v)|`. El criterio del factor necesita grados prescritos `h_v≥max(0,t−2d_v)`, y toda arista del factor usa un par libre con lista de tamaño al menos `max(h_u,h_v)`. Sea `d_v=r`. Si `t>2r`, cualquier vecino `w` del factor satisface

```
t−2r ≤ h_v ≤ |[t] \ (C(v) ∪ C(w))| ≤ t−d_w,
```

y por tanto `d_w≤2r`. En particular, si `M(v)` cuenta los otros vértices de grado a lo sumo `2r` unidos a `v` por un par libre, necesariamente `M(v)≥t−2r`. La cuenta ignora deliberadamente el corte, otros grados prescritos y las intersecciones de paletas, así que basta para rechazar el criterio para todos los cortes y todas las prescripciones `h` si falla. En una instancia que obliga a `t≥q`, la condición `M(v)<q−2r` es una obstrucción para todas las paletas. Por ejemplo, con `s>0` puntos aislados en el núcleo de ternas y `q≥s`, un punto aislado tiene `M(v)=s−1`.

## Contraejemplo conectado al criterio del factor

Toma tres Fanos en bloques `0..6`, `7..13`, `14..20`, usando en cada bloque la misma translación de `012,034,056,135,146,236,245`. Añade la terna transversal `{5,12,19}` y la pendiente `{1,21,22}`. Cada terna nueva usa pares no ocupados, no se cruzan entre sí y el núcleo de ternas queda conectado. Los únicos puntos de grado 1 son 21 y 22 y su par está dentro de la terna pendiente; los demás puntos tienen grado 3 o 4. Con `v=21` se tiene `r=1`, `M(v)=0`. Las siete ternas de un Fano son dos a dos secantes y fuerzan `q=7`. El factor no admite ni una arista en `v` aunque exige al menos cinco; esto no depende del coloreo de las ternas, del corte, ni de la elección de `h`.

## El flujo por clases sí pasa

Asigna a los Fanos en paralelo los colores 0 a 6 en el orden anterior; a la transversal, 0; a la pendiente, 1. Es propio: el punto local 5 no ve 0 y el punto local 1 no ve 1 en su Fano. Para `t=7`, los puntos de grado 4 no demandan, los 17 de grado 3 demandan 1, y 21 y 22 demandan 5 cada uno. Estas son asignaciones enteras por color; en cada columna los puntos son distintos y están fuera de las ternas de su color:

| Color | Capacidad | Puntos asignados |
|--:|--:|:--|
|0|4|4, 17, 21, 22|
|1|4|2, 6, 8, 15|
|2|7|9, 16, 21, 22|
|3|7|7, 14, 21, 22|
|4|7|10, 21, 22|
|5|7|11, 18, 21, 22|
|6|7|0, 3, 13, 20|

Saturan las 27 demandas. El replay, `python3 check_reverse.py` tras descargar [check_reverse.py](check_reverse.py), reconstruye esta asignación y además produce 21 pares en los matchings de reserva y verifica 163 pares libres residuales, grado máximo 15. Por Vizing bastan 16 colores nuevos, para un total de 23; el replay no construye esa paleta final. El hecho de que un matching pueda cubrir a la vez a dos puntos ya demandantes no cambia el cómputo de la asignación, y en las clases posteriores se omiten puntos que ya lograron su cuota.

## Alcance exacto

El criterio del flujo pasa este ejemplo y el del factor falla para todo `t`. El criterio del factor pasa los dos ejemplos de 16 puntos que fallan para el flujo. Hay incomparabilidad de las dos condiciones suficientes, no de EFL ni de sus estrategias más generales. En particular, no quedan descartadas reducciones con etapas mixtas, listas coloreables bajo condiciones distintas de BKW, ni otros modos de elegir las aristas de completado.

- Flujo anterior: https://github.com/nicogarrr/erdos-19-efl-n15/blob/547a802dbb5364e80df82bb239e31d8818e1467a/appendices/efl-flow-completion/README.md
- Factor irregular, incluyendo los testigos del sentido contrario: https://github.com/nicogarrr/erdos-19-efl-n15/blob/82642573b475a760168d8be9c169376e494aa145/appendices/efl-bipartite-factor/IRREGULAR.md
