# Dos quintetos Q=6,z=1: toda la banda v31, T=0..9

Candidato privado para auditoría. Exactamente dos quintetos, seis cuádruples, T ternas, z=1, orden quince; no líneas mayores. Este paquete trata T=0..8 en ambas orientaciones. T=9, fila 039/01/9.6.2…, ya está en el paquete separado con prueba analítica para u=4 y u=5/soporte privado, más verificación de u=5/soporte x y u=6. No se añade T=9 otra vez ni se extrapola a T≥10, otro z u otro perfil. En v31 las nuevas filas son:

```
041/01/8.6.2.0.0.0.0.0.0.0.0.0.0
043/01/7.6.2.0.0.0.0.0.0.0.0.0.0
045/01/6.6.2.0.0.0.0.0.0.0.0.0.0
047/01/5.6.2.0.0.0.0.0.0.0.0.0.0
049/01/4.6.2.0.0.0.0.0.0.0.0.0.0
051/01/3.6.2.0.0.0.0.0.0.0.0.0.0
053/01/2.6.2.0.0.0.0.0.0.0.0.0.0
055/01/1.6.2.0.0.0.0.0.0.0.0.0.0
057/01/0.6.2.0.0.0.0.0.0.0.0.0.0
```

## Cobertura secante

Identifique por A,B los cuatro puntos privados de cada quinteto, por x su cruce, y por U los cinco exteriores aparte de y que no está en largas. Toda cuádruple es AB+2U, un triángulo U levantado en A,B,x, o cuatro U puros. Si hay u cuádruples AB, u+3(6−u)≤10, luego u=4..6; una cuádruple de cuatro U no cabe en ninguno de dichos casos. La reducción, como en los paquetes vecinos, toma una proyección mínima sobre U bajo 120 permutaciones. Asigna etiquetas privadas en primera aparición y descarta sólo colisiones de pares. Hay 24 proyecciones (6/12/6 por u=4/5/6) y 188 asignaciones base (14/80/94). Para cada una se examinan todos los conjuntos de T ternas compatibles por pares, sin y. Se separan las ternas transversales de las demás; cada no transversal gasta al menos un par U libre, único corte de cardinalidad previo a listar sus subconjuntos.

Cada testigo se construye con clases de a lo sumo dos largas, luego la estrella por y, luego los pares genuinos restantes por menor lista. No hubo retroceso en la fase final en ningún testigo. La prueba es verificable sin confiar en esa observación: el verificador independiente enumera las firmas con rutinas distintas y exige igualdad exacta de conjuntos en bytes, comprueba la cobertura de los 105 pares por cada colorido y no permite que dos líneas de un mismo color compartan punto.

## Cobertura disjunta

Con dos quintetos disjuntos, hay cuatro U aparte de y y las seis cuádruples AB usan todos los seis pares U. Sólo son posibles ternas transversales. Etiquete por primera aparición los dos privados de cada uno de los seis pares U, comprobando disjunción de trazas U si se repite etiqueta y que no se repite una celda AB. El comprobador disjunto enumera sin cociente en U las doce asignaciones resultantes, prueba todos los conjuntos compatibles de T transversales y valida los coloridos producidos para las dos anclas, seis cuádruples, T ternas y todos los genuinos. La imposibilidad para T≥9 en esta orientación se deduce directamente de los ocho contactos U libres por lado privado.

## Replays

Se adjuntan los dos certificados pequeños (T=0,1), manifiesto de los nueve, dos programas secantes y comprobador disjunto. Los certificados más grandes son deterministas y no hace falta transferirlos. En un directorio nuevo, con Python 3 estándar y sin -O:

```sh
for t in 0 1 2 3 4 5 6 7 8; do
    python3 build-q6-z1-neighbours.py 6 "q6-t${t}-secant.gz" 0 6 "$t"
    python3 verify-q6-z1-neighbours.py 6 "q6-t${t}-secant.gz" "$t"
done
sha256sum -c q6-z1-t0-8-certs.sha256
python3 check-disjoint-q6-z1-neighbours.py
```

Si variase la versión de zlib, se compara semánticamente con el verificador antes de atribuir una diferencia de gzip a una diferencia de prueba. El generador usa fecha gzip cero, nombre interno vacío y nivel uno. El tiempo es por valor de T; conviene lanzar T=4,5,6 en llamadas separadas.

| T | Secantes, firmas con testigo | Disjuntas, firmas con testigo |
|---:|---:|---:|
| 0 | 188 | 12 |
| 1 | 3684 | 168 |
| 2 | 28104 | 948 |
| 3 | 109928 | 2736 |
| 4 | 242376 | 4278 |
| 5 | 308964 | 3600 |
| 6 | 223230 | 1572 |
| 7 | 86168 | 312 |
| 8 | 16160 | 18 |
| Total | 1018802 | 13644 |

Los recuentos no son clases de isomorfismo completas; en particular no se eliminan posteriores duplicados de estabilizador. Se puede tolerar verificar candidatos con y y además otro punto sin largas, ya que el supuesto original z=1 está contenido en la búsqueda.
