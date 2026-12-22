# Erdős #19: corte disjunto de 21 transversales

## Veredicto editorial

**Aceptado para este predicado exacto:** espacio lineal de 15 puntos, tamaño máximo 5, exactamente dos quintetos disjuntos A y B; si W es el complemento, exactamente 21 triples A–B–W y ninguna otra línea de tamaño ≥3 fuera de los quintetos y de W. El torso W es arbitrario. Los centros pueden repetirse. La prueba da una coloración con a lo sumo 15 colores sin suponer que los triples se completen a un cuadrado latino. No se reclama un censo, el cierre de F2, ni cobertura de V6.

El manuscrito original está en `original/addendum-disjoint21.md`; la primera capa del corte denso anterior se puede cotejar en `original/addendum-disjoint-dense.md`. La auditoría comprobó el patrón de dos centros de defecto 2 con un privado compartido: tras fijar su color, las otras tres listas no pueden colapsar a una misma pareja porque contienen ambos lados y las anclas o sus solapes distinguen las listas. Con cuatro compartidos, si el primer sistema de representantes deja la terna común S en el segundo centro, cambiarlo hace que alguna lista retenga su anterior color extra, que está fuera de la intersección original S. Con un privado de defecto 4, reservar en un vecino W el color del ancla opuesta mantiene la coloración del torso; repetirlo en la arista hacia ese vecino refuerza las cuatro listas de la estrella final A–B.

## Reproducción local

Reproducción efectuada con Python 3.10.12, sin paquetes externos y sin ejecutar Python en modo optimizado (se usan `assert`). Los cinco auxiliares en `original/` se importan por sus nombres originales. No hacen falta los JSON de otros cortes, pues no se ejecutan los programas principales de esos auxiliares.

Desde la carpeta en que se descomprimió el ZIP:

```sh
sha256sum -c SHA256SUMS
python3 original/check_disjoint21.py > receipt-reproduced.json
cmp original/disjoint-21-receipt.json receipt-reproduced.json
python3 independent.py > independent-reproduced.json
cmp independent.json independent-reproduced.json
python3 replay_scope.py > scope-reproduced.json
cmp replay_scope.json scope-reproduced.json
```

## Alcance de los controles

- `original/disjoint-21-receipt.json`: 16.616 ejecuciones literales, 10.168 muestras cíclicas (41 firmas, en 31 torsos etiquetados), 6.200 reemplazos compatibles de un triple y 248 órdenes de entrada alternativos para una geometría de cuatro compartidos por torso. El trazado encontró 16.399 geometrías etiquetadas distintas, sin cocientar por isomorfismo.
- `replay_scope.py` y `replay_scope.json`: trazado del guion original, sin cambios en sus bytes. Cuenta 624 casos con un compartido, 248 con cuatro compartidos y 496 reservas del ancla opuesta. En los 248, el SDR inicial siempre sirvió. Tampoco apareció un color a evitar en los controles de uno a tres compartidos. Los controles no prueban esas contingencias.
- `independent.py` y `independent.json`: comprobador aparte, sin importar el código original. Hace 23.994 controles completos y valida 2.519.370 dueños de par. Tres pruebas de listas separadas fuerzan el cambio de SDR por sustitución y por permuta, y un color a evitar con un compartido. Las tres son pruebas de listas, no ejemplos de espacios de 15 puntos.

La prueba analítica y las ejecuciones de control son afirmaciones distintas. El ZIP conserva los bytes originales de nota, guion, recibo, dependencias y nota densa. `SHA256SUMS` permite verificar cada archivo.
