# Apéndice. Un corte de siete y ocho puntos con pocas ternas AAW

Sea \(\mathcal P\) una familia de 13 ternas distintas sobre un conjunto \(V\) de 15 puntos. Suponemos que ningún par de puntos pertenece a dos ternas, o, de forma equivalente, que dos ternas distintas se cortan en a lo sumo un punto. Para \(A\subseteq V\) de tamaño siete, ponemos \(W=V\setminus A\) y escribimos

\[
N(A)=\#\{T\in\mathcal P: |T\cap A|=2\}.
\]

Una de esas ternas es de tipo AAW. Denotamos por \(z\) el número de puntos de grado cero y por \(d\) el grado máximo en \(\mathcal P\). El enunciado universal es que existe \(A\) con \(N(A)\le 2\). Los argumentos analíticos de este apéndice dan esa cota en todas las bandas salvo \((z,d)=(0,3)\), tratada por el certificado exhaustivo separado. Asimismo, los argumentos de aquí dan \(N(A)\le 1\) siempre que \(z\ge2\).

Esto es un resultado de existencia de un corte. No exige que dos ternas AAW sean disjuntas, no afirma que el corte satisfaga un perfil suficiente para colorear y no afirma una coloración. Tampoco se sustituye \(N(A)\le 1\) por \(N(A)=0\) cuando el promedio solo es estrictamente menor que dos.

## 1. El lápiz y las plantillas de promedio

Elige un punto \(v\) de grado máximo \(d\). Las ternas que contienen a \(v\) forman un lápiz: fuera de \(v\) consisten en \(d\) pares disjuntos, llamados pétalos. Llamamos *libres* a los puntos de grado positivo que no son \(v\) ni pertenecen a un pétalo. Hay \(f=14-z-2d\) libres. Las \(13-d\) ternas restantes se llaman residuales. Ninguna contiene a \(v\), ni contiene a dos puntos de un mismo pétalo, pues ese par ya pertenece a la terna del lápiz. Por tanto, una residual con \(j\) libres toca \(3-j\) pétalos distintos.

Escribimos \((a,b,c,e)\) para los números de residuales con \(0,1,2,3\) libres. Usaremos

\[
a+b+c+e=13-d,\qquad c+3e\le\binom f2,\qquad b+2c+3e\le df.
\]

La segunda desigualdad cuenta pares de libres, que no se repiten. La tercera cuenta incidencias de ternas con libres, todos de grado a lo sumo \(d\). Si \(f>0\), al menos una residual tiene algún libre. Ningún tipo que requiera más de \(f\) libres aparece.

Una plantilla \((i,p,l)\) pone en \(A\) el centro \(v\), \(i\) aislados, \(p\) pétalos completos y \(l\) libres, donde \(1+i+2p+l=7\). Se eligen uniformemente y de forma independiente los subconjuntos de pétalos y de libres. La identidad de los aislados seleccionados no afecta a \(N(A)\). Ninguna terna del lápiz es AAW: tiene el centro y o bien sus dos puntos de pétalo, o bien ninguno. El coeficiente en la media de una residual con \(j\) libres es

\[
q_j(i,p,l)=
\frac{\displaystyle\sum_{h=0}^{2}
\binom{3-j}{h}\binom{d-(3-j)}{p-h}
\binom j{2-h}\binom{f-j}{l-(2-h)}}
{\binom dp\binom fl}.
\]

Aquí \(h\) es el número de pétalos tocados que se seleccionan; hacen falta exactamente \(2-h\) libres de la terna. Un binomial con índice fuera de rango vale cero. Cuando el tipo no existe, su coeficiente se lee como cero. La media es \(q_0a+q_1b+q_2c+q_3e\). Como \(N(A)\) es entero, una media estrictamente menor que \(k+1\) garantiza una elección con \(N(A)\le k\).

## 2. Dos aislados: las bandas de grado 4, 5 y 6

En esta sección todas las plantillas incluyen los dos aislados y el centro.

### Grado 4: cuatro libres y nueve residuales

Usamos las tres plantillas siguientes.

| Plantilla | Pétalos completos | Libres | Media |
|---|---:|---:|---:|
| \(X\) | 2 | 0 | \((3a+b)/6\) |
| \(Y\) | 1 | 2 | \((6b+7c+12e)/24\) |
| \(Z\) | 0 | 4 | \(c\) |

En \(X\), una residual del tipo \(a\) cuenta en tres de las seis elecciones, pues se eligen dos de sus tres pétalos. Una del tipo \(b\) cuenta en una, pues deben elegirse sus dos pétalos. Los demás tipos no cuentan. Para \(Y\) hay \(4\cdot6=24\) elecciones. El tipo \(a\) nunca cuenta; el tipo \(b\) cuenta en \(2\cdot3=6\). Para el tipo \(c\), se puede elegir su pétalo y exactamente uno de sus dos libres (cuatro pares), o elegir otro pétalo y ambos libres (tres posibilidades), lo que da siete. En el tipo \(e\), cualquiera de los cuatro pétalos sirve y se eligen dos de los tres libres de la terna, lo que da doce. En \(Z\) cuentan exactamente las residuales de tipo \(c\).

Si \(c\le1\), sirve \(Z\). En otro caso \(c\ge2\) y \(c+3e\le6\) fuerza \(e\le1\). Si \(3a+b<12\), sirve \(X\). Si no, al sustituir \(a=9-b-c-e\) obtenemos \(2b+3c+3e\le15\). Entonces

\[
6b+7c+12e\le45-2c+3e\le44<48.
\]

Así \(Y\) tiene media a lo sumo \(11/6<2\). Esto incluye el borde \(c=2,e=1\), y si \(c\ge3\) o \(e=0\) la misma cota es menor. En todos los casos alguna elección da \(N(A)\le1\).

### Grado 5: dos libres y ocho residuales

Aquí \(e=0\), \(a+b+c=8\) y \(c\le1\), porque solo hay un par de libres.

| Plantilla | Pétalos completos | Libres | Media |
|---|---:|---:|---:|
| \(X\) | 2 | 0 | \((3a+b)/10\) |
| \(Y\) | 1 | 2 | \((2b+4c)/5\) |

En \(X\), el tipo \(a\) cuenta en tres de las diez elecciones y el tipo \(b\) en una. El tipo \(c\) no cuenta. En \(Y\), el tipo \(a\) tampoco cuenta; el tipo \(b\) cuenta cuando se escoge uno de sus dos pétalos, y el tipo \(c\) cuando se evita su único pétalo. Si \(Y\) no tiene media menor que dos, entonces \(b+2c\ge5\) y

\[
3a+b=24-2b-3c\le14+c\le15.
\]

Así \(X\) tiene media a lo sumo \(3/2<2\). La rama incluye el borde \(c=1\); con \(c=0\) la cota baja a \(14/10\). Si la premisa falla, \(Y\) ya tiene media menor que dos. Concluimos \(N(A)\le1\).

### Grado 6: ningún libre y siete residuales

Elegimos dos pétalos completos. Cada residual toca tres pétalos distintos y contribuye en exactamente las tres elecciones que escogen dos de ellos, de las \(\binom62=15\) posibles. La media es \(7\cdot3/15=7/5<2\), y por tanto existe un corte con \(N(A)\le1\). Esta media no prueba la existencia de un corte con cero AAW.

## 3. Dos aislados: la banda de grado 3

Aquí hay 13 puntos de grado positivo y \(39\) incidencias en total. Como todos esos grados son a lo sumo tres, son exactamente tres. Hay seis libres; ninguna de sus incidencias está en el lápiz. Por ello

\[
a+b+c+e=10,\qquad b+2c+3e=18.
\]

En las plantillas \(X=(2,2,0)\), \(Y=(2,1,2)\) y \(Z=(0,0,6)\), las medias son, respectivamente,

\[
(3a+b)/3,\qquad 2(b+c)/9+e/5,\qquad c.
\]

En \(X\), las probabilidades por tipo son \(1,1/3,0,0\); en \(Y\) son \(0,2/9,2/9,1/5\); en \(Z\) se eligen los seis libres y cuentan exactamente las ternas del tipo \(c\). Si \(c\le1\), basta \(Z\). Si la media de \(Y\) es menor que dos, basta \(Y\). En la rama restante, \(c\ge2\) y \(10a+e\le10\), ya que la media de \(Y\) es \((100-10a-e)/45\). Al eliminar variables se obtiene \(c+2e=8+a\), \(b=2-2a+e\). Si \(a=1\), entonces \(e=0\) y \(b=0\), así que \(X\) tiene media uno. Si \(a=0\), la condición \(c\ge2\) da \(e\le3\), de modo que \(b\le5\) y \(X\) tiene media a lo sumo \(5/3\). No es posible \(a\ge2\). Esto da \(N(A)\le1\) también en esta banda.

## 4. Tres o más aislados

Los 39 pares contenidos en las 13 ternas son distintos; por lo tanto hay al menos diez puntos de grado positivo y \(z\le5\). Si \(z=5\), toma los cinco aislados y dos puntos del soporte. Toda AAW usa ese par, por lo que hay a lo sumo una. Si \(z=4\), toma los cuatro aislados y una terna \(T\). No hay AAW: otra terna no puede usar un par de \(T\), y \(T\) está entera en \(A\).

Supón \(z=3\). Buscamos una terna \(T\) y un punto del soporte \(x\notin T\) con a lo sumo un vecino en \(T\) en el grafo que une dos puntos cuando pertenecen juntos a una terna. Con esa elección, \(A\) consta de los tres aislados, \(T\) y \(x\). Una AAW no puede usar dos puntos de \(T\), pues su único dueño es \(T\), que está entera en \(A\). Las AAW restantes usan a \(x\) y un vecino en \(T\), por lo que hay a lo sumo una.

Hay 12 puntos de soporte y el grado ternario máximo allí es cinco: cada terna por un punto usa otros dos puntos distintos. Si algún \(x\) del soporte tiene grado \(r_x\le2\), tiene a lo sumo cuatro vecinos. Cada vecino \(y\) está en a lo sumo cuatro ternas que no contienen a \(x\), pues exactamente una terna contiene a ambos. Por tanto, las incidencias entre esos vecinos y las ternas que no contienen a \(x\) suman a lo sumo 16. Hay al menos once de esas ternas; si todas contuvieran al menos dos vecinos, habría al menos 22 incidencias. Alguna sirve como \(T\).

Si todos los grados del soporte son al menos tres, su suma es 39 y solo hay tres unidades de exceso sobre tres por punto. Como cada grado es a lo sumo cinco, la suma de cuadrados no excede \(5^2+4^2+10\cdot3^2=131\): maximiza el patrón de excesos \(2,1\) frente a \(1,1,1\). Por doble conteo,

\[
\sum_{T\in\mathcal P}\,\sum_{y\in T}r_y=\sum_{y\in V}r_y^2\le131,
\]

luego alguna terna \(T\) tiene \(\sum_{y\in T}r_y\le10\). Cada \(y\in T\) tiene exactamente \(2r_y\) vecinos, dos de ellos en \(T\). Hay entonces a lo sumo \(2\cdot10-6=14\) aristas del grafo que van de \(T\) a los nueve puntos de soporte fuera de \(T\). Si todos esos puntos tuvieran al menos dos vecinos en \(T\), habría al menos 18. Alguno sirve como \(x\). Esto completa la prueba con \(N(A)\le1\) para \(z\ge3\).

## 5. Las siete bandas del lápiz con cero o un aislado

En la tabla, la notación de las plantillas es la de la sección 1. Cada entrada de la columna de medias resulta de la fórmula de coeficientes de esa sección. Basta una media estrictamente menor que tres.

| Banda \((z,d)\) | \(f\) | Plantillas y sus medias |
|---|---:|---|
| \((0,4)\) | 6 | \((0,0,6)\): \(c\); \((0,1,4)\): \((10b+13c+18e)/30\); \((0,2,2)\): \((15a+10b+9c+6e)/30\); \((0,3,0)\): \((3a+2b)/4\). |
| \((0,5)\) | 4 | \((0,3,0)\): \((6a+3b)/10\); \((0,1,4)\): \((2b+4c)/5\). |
| \((0,6)\) | 2 | \((0,3,0)\): \((9a+4b)/20\). |
| \((1,3)\) | 7 | \((1,1,3)\): \((10b+10c+12e)/35\); \((1,2,1)\): \((21a+8b+4c)/21\). |
| \((1,4)\) | 5 | \((1,2,1)\): \((15a+8b+6c)/30\); \((1,1,3)\): \((12b+15c+24e)/40\). |
| \((1,5)\) | 3 | \((1,2,1)\): \(3a/10+4(b+c)/15\). |
| \((1,6)\) | 1 | \((0,3,0)\): \((9a+4b)/20\). |

**Banda \((0,4)\).** Si la primera, tercera y cuarta medias no son menores que tres, entonces \(c\ge3\), \(5b+6c+9e\le45\) y \(b+3c+3e\le15\), sustituyendo \(a=9-b-c-e\). En particular, \(c+e\le5\). Los seis pares posibles \((c,e)\) se comprueban con ambas cotas sobre \(b\):

| \((c,e)\) | Cota para \(b\) | Cota para \(10b+13c+18e\) |
|---|---:|---:|
| \((3,0)\) | 5 | 89 |
| \((3,1)\) | 3 | 87 |
| \((3,2)\) | 1 | 85 |
| \((4,0)\) | 3 | 82 |
| \((4,1)\) | 0 | 70 |
| \((5,0)\) | 0 | 65 |

Así la segunda media es a lo sumo \(89/30<3\).

**Banda \((0,5)\).** Si la primera media no es menor que tres, \(2a+b\ge10\). Como \(a+b+c+e=8\), obtenemos \(b+2c=16-2a-b-2e\le6\), así que la segunda media es a lo sumo \(12/5\).

**Bandas \((0,6)\) y \((1,6)\).** Hay algún libre en el soporte y, por ello, una residual con un libre o más. Así \(a\le6\) y \(b\le7-a\). La media de la tabla es a lo sumo \((5a+28)/20\le29/10<3\).

**Banda \((1,3)\).** Si la primera media no es menor que tres, entonces \(2e-10a\ge5\) porque \(a+b+c+e=10\). En particular \(e\ge5a+3\). Como \(3e\le\binom72=21\), resulta \(a=0\) y \(e\ge3\). Entonces la segunda media es a lo sumo \(8(10-e)/21\le56/21<3\).

**Banda \((1,4)\).** Si la primera media no es menor que tres, \(7b+9c+15e\le45\), sustituyendo \(a=9-b-c-e\). Por tanto
\[
12b+15c+24e\le (12/7)(7b+9c+15e)\le540/7<120,
\]
por lo que la segunda media es menor que tres.

**Banda \((1,5)\).** Los coeficientes de la única plantilla son a lo sumo \(3/10\), y hay ocho residuales. Su media es a lo sumo \(12/5<3\).

En las siete bandas se obtiene \(N(A)\le2\). Estas cuentas no pretenden fortalecer esa cota a \(N(A)\le1\).

## 6. Grado 7 y alcance de la conclusión universal

Siempre \(3\le d\le7\): hay 39 incidencias sobre a lo sumo 15 puntos, y las ternas que pasan por un punto utilizan pares disjuntos de los otros 14. Si \(d=7\), el lápiz agota los otros 14 puntos, así que \(z=0\). La plantilla \((0,3,0)\) elige el centro y tres pétalos completos. Cada una de las seis residuales toca tres pétalos distintos y cuenta exactamente cuando se escogen dos de esos tres y uno de los otros cuatro. Su probabilidad es \(12/35\). La media total es \(72/35<3\), de modo que hay un corte con \(N(A)\le2\). La cota más fuerte de un certificado separado, si se usa, no es una conclusión de esta media.

Las secciones 2–6 cubren todos los valores posibles de \((z,d)\) excepto \((0,3)\): para \(z\ge1\) no puede haber grado siete, para \(z\ge3\) se aplica la sección 4, y las restantes bandas están en las tablas o secciones indicadas. Al incorporar el certificado exhaustivo de \((0,3)\), que da \(N(A)\le1\) en ese dominio, queda el enunciado universal \(N(A)\le2\). La dependencia del certificado debe mantenerse explícita; los demás argumentos son analíticos y no enumeran geometrías.
