# Erdős #19: corte disjunto de 20 transversales

## Veredicto editorial

**Aceptado para este predicado exacto:** espacio lineal de 15 puntos, tamaño máximo 5, exactamente dos quintetos disjuntos A y B. Si W es su complemento, fuera de los dos quintetos y del torso W sólo hay 20 triples A–B–W. El torso W es arbitrario y los centros pueden repetirse. La prueba da una coloración con a lo sumo 15 colores sin requerir completabilidad a un cuadrado latino. El veredicto se limita a m=20; no afirma el cierre de F2 ni cobertura de V6.

### Precisión para incorporar al manuscrito

En el caso de defecto 5 en W, ocho hojas pueden repartirse 4+4 o 5+3 entre los dos lados (incluido 3+5 por simetría). En el reparto 5+3 no hay color común prohibido en la paleta libre del centro: cada color puede aparecer en como máximo cuatro transversales fuera del centro de W y puede cubrir, por tanto, como máximo cuatro privados de cada lado. En el reparto 4+4, al menos tres de las dieciséis celdas pertenecen al matching genuino A–B; las trece celdas restantes admiten a lo sumo tres colores comunes, pues cada uno necesita cuatro celdas distintas. El manuscrito de `original/` se conserva sin cambios.

### Tres pasos comprobados

- **W=(3,2), cuatro compartidos.** Los privados compartidos y el vecino restante de cada lado agotan las cinco unidades de defecto, de modo que las cinco aristas genuinas A–B están en el 3×3 y el núcleo tiene exactamente cuatro colores. El centro pequeño puede usar uno fuera del núcleo: si vio un ancla, el solape deja al menos cinco opciones en una lista; si no, puede usar el ancla del lado contrario. Un color que se vuelva común a las seis listas del centro grande ya tenía que cubrir a cinco privados antes de colorear el pequeño, así que necesita una transversal doble del núcleo. Quedan a lo sumo tres colores comunes al reservar uno fuera del núcleo en el centro pequeño.
- **Privado de defecto 5.** Las dos reservas diferentes en W permiten repetir ambas anclas en las aristas que afectan al par final distinguido; su lista tiene al menos cinco colores, mientras las otras cuatro tienen al menos cuatro.
- **Cinco aristas A–B con grado máximo 3.** Si algún subgrafo tuviera grado de conflicto mínimo 3, cada vértice bipartito no aislado tendría grado al menos 2. Con cinco aristas como máximo, eso deja únicamente K2,2, cuyo grado de conflicto es dos. Por tanto el grafo de conflictos es 2-degenerado.

## Reproducción local

Reproducción efectuada con Python 3.10.12, sin paquetes externos y sin modo optimizado (las comprobaciones usan `assert`). Los cinco auxiliares exactos están en `original/`, con sus nombres de importación. No hace falta ejecutar los programas principales de esos auxiliares ni traer sus certificados JSON. El comprobador independiente comparte funciones con `independent.py`, auxiliar de auditoría incluido para que este ZIP funcione por sí solo; no importa código del productor. El trazado de cobertura sí ejecuta el guion original sin modificarlo.

Desde la carpeta en que se descomprimió el ZIP:

```sh
sha256sum -c SHA256SUMS
python3 original/check_disjoint20.py > receipt-reproduced.json
cmp original/disjoint-20-receipt.json receipt-reproduced.json
python3 independent20.py > independent-reproduced.json
cmp independent20.json independent-reproduced.json
python3 replay_scope20.py > scope-reproduced.json
cmp replay_scope20.json scope-reproduced.json
```

## Alcance de los controles

- `original/disjoint-20-receipt.json`: 16.448 controles literales, separados en 9.486 muestras de omisión sobre dos cuadrados latinos y 6.962 reemplazos compatibles de un triple. El trazado verificó que las 16.448 geometrías con torso son distintas con las etiquetas fijadas, sin tomar cocientes de isomorfismo. Se muestrean 102 claves de firma de defecto y variante marcada, con 31 torsos etiquetados.
- `replay_scope20.py` y `replay_scope20.json`: 93 casos con W=(3,2) y cuatro privados compartidos. Se ejercitaron las dos vías para elegir un color fuera del núcleo: 76 casos con un ancla ya vista en el centro pequeño y 17 sin ella. El original usa búsqueda por fases para conseguir coloraciones; estos controles no sustituyen la prueba analítica ni constituyen un censo de espacios de 15 puntos.
- `independent20.py` y `independent20.json`: 20.274 controles de partición y coloración, con 2.128.770 dueños de par verificados. Incluyen 93 casos con W=(3,2) y cuatro compartidos y 124 dobles solapes (62 en cada lado). Se comprobaron aparte los 52.120 grafos A–B etiquetados de cinco aristas con grado máximo ≤3. Esta enumeración es de grafos residuales A–B, no de espacios de 15 puntos.

`SHA256SUMS` permite cotejar el contenido. Se preservan byte por byte los originales y los archivos de auditoría.
