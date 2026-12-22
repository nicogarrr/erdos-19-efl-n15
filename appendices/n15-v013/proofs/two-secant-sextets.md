---
title: 'Erdős #19: dos sextetos secantes'
date: '22 de diciembre de 2026'
lang: es
geometry: margin=24mm
fontsize: 11pt
---

*Nota privada de prueba, v2. Revisión analítica independiente favorable.*

**Teorema.** Sea $S$ un espacio lineal finito de 15 puntos, donde cada par de puntos determina una única línea. Si $S$ tiene dos líneas distintas de tamaño seis que se cortan, sus líneas admiten una coloración propia con 15 colores. La afirmación no restringe el tamaño ni el número de las otras líneas. El caso de dos sextetos disjuntos no forma parte de esta nota.

### 1. Anclas, prelíneas y orden de las estrellas

Escribamos las líneas ancla como $A\cup\{x\}$ y $B\cup\{x\}$, con $|A|=|B|=5$. Sean $I=A\cup B$ y $Z=V(S)\setminus(I\cup\{x\})$, con $|Z|=4$. Damos a las anclas dos colores reservados y llamamos $P$ a la paleta de los 13 colores ordinarios.

Las **prelíneas** forman el conjunto $\mathcal L_x\cup\mathcal L_{\ge2}$, donde $\mathcal L_x$ contiene las líneas que pasan por $x$ y algún punto de $Z$, y $\mathcal L_{\ge2}$ las que contienen al menos dos puntos de $Z$. Una línea en ambas familias aparece una sola vez, incluso si pasa por $x$ y por varios puntos de $Z$. Por tanto hay a lo sumo $|\mathcal L_x|+|\mathcal L_{\ge2}|\le4+6=10$. Una prelínea corta $I$ en a lo sumo dos puntos, uno de cada ancla; ninguna que pase por $x$ corta $I$. Una prelínea es *pura* si está contenida en $Z$. Sólo éstas pueden reutilizar los dos colores reservados.

- **Sin línea pura de tamaño tres o cuatro:** fije los tres emparejamientos perfectos que particionan los pares de $Z$. Sobre dos de esos emparejamientos, use un color reservado distinto para cada uno y asígnelo a sus pares puros. Si existe un par puro $e$, elija primero $e$ y haga que su emparejamiento sea uno de los dos que reciben color reservado. El par $e$ queda así reservado. Deje uno de los extremos de ese mismo par como último centro. Si no hay par puro, el orden es libre.
- **Una línea pura de tamaño cuatro:** asígnele un reservado. El orden es libre.
- **Una línea pura de tamaño tres:** asígnele un reservado. Si existe un par puro desde el cuarto punto $w$ al triple, dé el otro reservado a uno de esos pares. Procese primero $w$. La unicidad de línea por par impide que exista otro triple puro.

Dé a cada prelínea restante su propio color ordinario distinto. El precoloreado es propio: los reservados sólo se repiten en líneas disjuntas y hay suficientes ordinarios.

### 2. Listas de una estrella

Para $z\in Z$, procesado en el orden anterior, su estrella pendiente consta de las líneas aún sin color por $z$. Cada una tiene uno o dos puntos de $I$ y no contiene $x$ ni otro punto de $Z$. Los soportes en $I$ de esas líneas son disjuntos. Llamemos *transversal* a una de las líneas de estrella con dos puntos en $I$.

Sean $t_0$ el número de prelíneas por $z$, $t$ cuántas de ellas tienen color ordinario, y $s$ cuántos puntos de $I$ cubren en total esas prelíneas. Por unicidad de línea por par, las prelíneas por $z$ corresponden a una partición de $\{x\}\cup(Z\setminus\{z\})$ en bloques no vacíos, luego $t\le t_0\le4$. La estrella tiene $k\le10-s$ líneas y su paleta inicial $P_z$ es $P$ sin los $t$ colores ordinarios ya presentes en $z$.

Siempre $|P_z|\ge k$. Si $s\ge1$, basta $|P_z|\ge9\ge k$. Si $s=0$, sólo hay que descartar $t=4$. En ese caso $t_0=4$, las tres prelíneas a los otros puntos de $Z$ son pares puros, y al menos una recibe un reservado por la regla anterior. En la rama del triple puro esto sólo puede suceder en $w$, donde se reservó un par; en la rama de cuatro puntos puros se tiene $t_0\le2$.

Para cada línea pendiente, suprima de $P_z$ los colores de las líneas ya coloreadas que la cortan. En cada punto de $I$ de su soporte se pierden a lo sumo tres colores: toda línea ya coloreada con ordinario que pasa por ese punto y no pasa por $z$ contiene al menos un punto de $Z\setminus\{z\}$, y cada uno de los tres puntos determina una sola línea junto al punto de $I$. La lista de cualquier línea tiene, por tanto, al menos tres colores, y la lista de una línea con un solo punto en $I$ tiene al menos seis.

Además, un color de $P_z$ se suprime en a lo sumo seis listas. Para ese color sólo cuentan las líneas ya coloreadas que cortan $I$ y tienen algún punto en $Z\setminus\{z\}$. Son mutuamente disjuntas porque el precoloreado y cada estrella previa son propios, así que hay a lo sumo tres. Cada una corta $I$ en a lo sumo dos puntos y por ello afecta a a lo sumo dos líneas pendientes.

### 3. Hall, incluidos los dos tamaños críticos

Buscamos un representante distinto por línea pendiente. Un subconjunto de tamaño a lo sumo tres ve al menos tres colores si es no vacío. Uno de tamaño al menos siete ve todo $P_z$, que tiene al menos $k$ colores. Entre cuatro y seis líneas, si una tiene un único punto de $I$, su lista de al menos seis colores basta. En otro caso todas son transversales y, como usan dos puntos cada una de diez disponibles y sus soportes son disjuntos, sólo quedan tamaños cuatro y cinco.

**Cinco transversales.** Sus soportes consumen todo $I$, así que $s=0$. Basta $t\le2$, pues cada lista tendrá al menos $13-2-6=5$ colores. Sin línea pura larga, $t_0=4$ implica tres pares puros por $z$, dos reservados. Si $t_0=3$, uno de los bloques de la partición de cuatro puntos tiene tamaño dos. Si ese bloque no contuviera $x$, su línea sería un triple puro, dado $s=0$. Por tanto lo contiene, y los otros dos bloques producen pares puros, al menos uno reservado. Si la línea pura tiene cuatro puntos, $t_0\le2$. Si la línea pura es un triple, en cada punto del triple se tiene $t_0\le3$ y la línea del triple lleva un reservado. Sólo queda $w$, que va primero: las prelíneas que no pasan por $w$ no cortan $I$, pues son líneas por $x$ o el triple puro. No hay estrellas anteriores y las listas de $w$ son todo $P_w$.

**Cuatro transversales.** Si $t\le3$, cada lista ya tiene al menos $13-3-6=4$ colores. Supongamos $t=4$. Si alguna estrella de centro $y$ sigue sin procesar, las únicas líneas ya coloreadas por $y$ son prelíneas. La de $xy$ no corta $I$, y la de $yz$ no contiene ninguno de los ocho puntos de $I$ de las cuatro transversales pendientes, porque es otra línea por $z$. Las demás prelíneas por $y$ contienen algún punto de $Z\setminus\{y,z\}$, por lo que son a lo sumo dos y cubren a lo sumo cuatro de esos ocho puntos. En al menos uno de los ocho puntos no hay línea ya coloreada por $y$. La transversal que lo contiene pierde a lo sumo cinco colores en vez de seis; su lista tiene al menos $13-4-5=4$ colores.

Si $z$ es el último centro, la regla de orden garantiza $t\le3$ cuando no hay línea pura larga pero existe algún par puro. Si no hay par puro, $t=4$ implica que las tres líneas de $z$ a los demás puntos de $Z$ son distintas, no contienen $x$ y tienen cada una al menos un punto de $I$. Eso daría $s\ge3$, incompatible con las cuatro transversales (ocho puntos de $I$ ya usados). Con triple puro, $w$ va primero y los otros centros tienen $t_0\le3$; con cuatro puntos puros, $t_0\le2$. No queda excepción.

Se cumple Hall y podemos colorear la estrella con colores distintos de sus listas. Repetimos para los cuatro centros.

### 4. Los pares restantes

Sólo quedan líneas de dos puntos, uno en $A$ y otro en $B$. Forman un grafo bipartito de grado máximo cinco. En cada extremo, a lo sumo cuatro colores ordinarios están ya usados, pues cada línea coloreada con ordinario por ese extremo contiene algún punto de $Z$ y cada punto de $Z$ determina a lo sumo una de ellas. Cada par pendiente tiene una lista de al menos $13-8=5$ colores ordinarios. El teorema de Galvin para colorear aristas de grafos bipartitos a partir de listas termina la prueba.

**Referencia.** F. Galvin, *The List Chromatic Index of a Bipartite Multigraph*, teorema 4.1 ([texto](https://kostochk.web.illinois.edu/math581/galvin.pdf)).
