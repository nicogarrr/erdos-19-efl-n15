# Erdős #19: m=21 y tres o cuatro elevadas entre dos quintetos disjuntos

Nota privada para auditoría. Espacio lineal de quince puntos, máximo de línea cinco, exactamente dos quintetos disjuntos A,B, exterior W, exactamente veintiuna ternas transversales A–B–W, y exactamente tres o cuatro elevadas como las únicas otras largas externas (una elevada contiene al menos un privado y al menos dos W). El torso en W es arbitrario. Se demuestra una coloración propia con quince colores. No se supone completabilidad ni EFL menor. Este texto no incluye el caso de exactamente dos elevadas.

## Capacidad y clasificación

Sea d=5−t el defecto de transversales. Cada bloque suma cuatro; en cada bipartito entre bloques hay cuatro contactos que no cubren las transversales y los grados son d. Cada elevada cuesta al menos dos incidencias W–privado por lado que toca; para todo w∈W, d(w)≥max(r_A(w),r_B(w)), donde r_A,r_B cuentan las elevadas incidentes que tocan el lado respectivo. Las proyecciones a W no repiten pares.

**Cuatro elevadas.** Todas son pares proyectados con un solo privado, dos por lado, y d(w)=r_A(w)=r_B(w). Dos pares de un lado que se cortan tendrían un vector de grados 2,1,1 que fuerza exactamente los mismos pares en el otro lado. Por eso son dos matchings de dos pares diferentes sobre los mismos cuatro W, y forman un 4-ciclo con lados privados alternantes. El quinto W tiene defecto cero y los cuatro del ciclo tienen defecto uno.

**Tres elevadas.** Si alguna toca ambos lados, se consumen las ocho incidencias W–privado mínimas y las dos elevadas restantes son pares con una privada cada una, de lados opuestos. Como r_A=r_B=d, tras cancelar la incidencia de la elevada doble sus pares W tendrían que coincidir, imposible. Así se reparten dos de A y una de B, o viceversa. Las dos de A tienen proyecciones pares, y agotan sus cuatro incidencias, de modo que d(w)=r_A(w). La proyección de B vive en el soporte de los dos pares de A, y no puede ser triple: toda terna en ese soporte contiene alguno de los dos pares. Si los pares de A se cortan, los tres pares forman un triángulo, siendo de B el opuesto al centro común de A. Si los pares de A son disjuntos, la de B los une en un camino P4.

En ambos casos los dos privados A de las elevadas son distintos: si fueran el mismo, tendría d=4, los cuatro pares residuales AB formarían su estrella y todo B tendría d≤1, incompatible con una elevada de B. Los dos A tienen exactamente d=2. Toda privada elevada B tiene también d≥2, y como sólo puede ser adyacente en AB a los dos A deficientes, tiene d=2. Si hay dos privadas B, son distintas por el argumento simétrico de la estrella.

## Coloración

Las transversales usan once colores. Para recordar el lema de paleta: designe una privada elevada a de A y b de B, con defectos al menos dos; retire las transversales por a o b, de grado de conflicto original a lo sumo diez. Una terna restante de grado once tiene al menos un privado saturado, y una de grado doce tiene los dos saturados. Un privado saturado del lado de A comparte una transversal con b y uno de B con a; esos dos vecinos retirados son distintos cuando se necesitan ambos. El grafo restante tiene grado máximo diez y se pinta vorazmente; las retiradas se reinsertan en once colores. Reserve los otros colores α,β,λ,μ, con α para el quinteto A y β para B. Una vez fijados colores en las elevadas, use en W sus proyecciones como aristas prefijadas. Las listas de los pares del torso, antes de descontar proyecciones o largas internas, tienen tamaño ≥5+d(w)+d(w′).

### Cuatro elevadas, ciclo alternante

Pinte de β las elevadas de A y de α las de B; las dos de un lado son disjuntas tanto en W como en privados. Cada W del ciclo ya vio α,β. Llamemos r al W exterior al ciclo. Los seis pares de W no proyectados son las cuatro aristas de la estrella de r y las dos diagonales disjuntas del ciclo. Las únicas posibles largas internas son las dos ternas formadas por r y una diagonal cada una. Pueden coexistir y se les dan λ,μ si son dos; entonces no queda ningún par. Con una interna en λ, complete las dos aristas restantes de la estrella, cada una con lista ≥3, y luego la diagonal restante, con lista inicial ≥7 y que pierde los dos colores de ancla y a lo sumo dos colores de dichas aristas. Sin interna, las cuatro aristas de la estrella pueden usar cuatro colores distintos (cada lista ≥4); las diagonales retienen ≥7−2−2=3 y son disjuntas.

Todos los contactos W–privado no cubiertos por transversales pertenecen a las elevadas. Restan cuatro AB en un K2,2, con cada privado viendo tres transversales y los dos colores de ancla, de modo que cada par tiene al menos siete opciones. Se pueden usar cuatro distintas.

### Tres elevadas, triángulo de proyecciones

Escriba xy,xz para las proyecciones de A y yz para la de B. Elija β,λ,α, respectivamente. Son tres colores diferentes, libres en las transversales y compatibles con sus anclas. Aquí d(x)=2, d(y)=d(z)=1, y los otros W (r,s) tienen defecto cero. El torso proyectado de pares genuinos en W es K3,2 entre {x,y,z} y {r,s}, más rs. Toda larga interna sólo puede ser una terna formada por uno de x,y,z junto con r,s, y a lo sumo hay una. Si existe, déle μ. Queda K2,2 con listas ≥6−2−1=3, suficiente para pintar vorazmente. Si no existe, pinte primero rs, y las seis aristas de K3,2 tienen listas ≥6−2−1=3. Son coloreables: su grafo de conflictos es el prisma, cúbico y conectado al borrar cualquier vértice. Recorte sus listas a tres; si todas coinciden, use dos permutaciones cíclicas de tres colores en las columnas de K3,2. Si no, algún par adyacente v,u tiene un color en v que no está en u. Pinte v con él y el resto en distancia decreciente a u en el prisma sin v. Cada vértice distinto de u deja un vecino sin pintar, y u no perdió ninguna opción por v. Esto da una coloración propia.

Los únicos pares genuinos W–privado son dos desde x hacia dos B distintos y no elevados: r_A(x)=2 y r_B(x)=0. Cada privado B tiene como mucho cuatro transversales y su ancla β, que también vio x en la elevada de color β. Como x ve tres transversales y como máximo cuatro líneas en el torso proyectado, cada par tiene al menos 15−(4+3+4)=4 opciones antes de la otra arista. Úsense colores distintos.

### Tres elevadas, camino de proyecciones

Escriba xy,yz,zt para el camino, con A en los dos extremos y B en medio. Pinte las dos elevadas de A con β y la de B con α. Las primeras son disjuntas en W y privados. Los cuatro W son singleton de defecto uno, y el quinto r tiene defecto cero. Las aristas sin proyectar en los cuatro vértices son xz,xt,yt (otro P4); el resto es la estrella de r. Una larga interna sólo puede ser una terna sobre r y una de esas tres aristas: el P4 no tiene triángulo, ni se puede formar una cuádruple con tres hojas que lo necesitarían. Dos ternas internas tienen aristas de P4 disjuntas y se pintan con λ,μ; una usa λ.

Complete primero la estrella genuina de r: sin larga interna hay cuatro aristas con listas ≥6−2=4; con una larga, quedan dos aristas de lista ≥6−2−1=3; con dos largas no queda ninguna. Después complete las aristas genuinas del P4. Sin largas pierden a lo sumo α,β y los dos colores de la estrella en sus extremos (listas ≥3). Con una larga pierden como máximo además λ (listas ≥2). Con dos largas sólo queda una arista, lista ≥7−4=3. Con listas ≥2 el residual de P4 se colorea recorriendo los caminos.

Los dos W–privado genuinos salen de x y t hacia B no elevados, uno en cada centro. Cada uno conserva al menos tres colores: cuatro transversales en cada extremo como máximo, hasta cuatro en el torso proyectado y la ancla β ya contada en ese torso por la elevada de A. Si ambos tienen el mismo privado, basta usar colores distintos. Así termina W.

### Final AB de las dos formas de tres elevadas

Toda pareja genuina AB toca uno de los dos A marcados, que vio tres transversales y, como máximo, dos colores más (su ancla y su elevada); no tiene ningún par W genuino. Una B elevada ve tres transversales, β y α, y no tiene pares W genuinos. Una B no elevada ve su ancla y a lo sumo cinco colores entre transversales y pares W genuinos, por el total de cinco contactos posibles hacia W. Por tanto cada AB pierde a lo sumo once colores en total y conserva al menos cuatro. Hay exactamente cuatro pares AB y se les pueden dar colores distintos.

No se reclama un censo, no se extiende a dos elevadas ni a anclas secantes y no se publicó nada.
