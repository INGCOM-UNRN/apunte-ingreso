---
title: Resolver un Problema de Punta a Punta
short_title: Resolver problemas
subtitle: El método de Pólya aplicado, con todo lo que ya sabés de Python.
---

(como-pensar)=
# Resolver un Problema de Punta a Punta

:::{note} En este capítulo

**Vas a poder:**
- Recorrer las cuatro etapas de Pólya con un problema completo, del enunciado al
  programa probado.
- Reconocer qué patrones combina un problema.
- Encontrar errores con los casos especiales y la prueba de escritorio.
- Destrabarte cuando no aparece el plan.

**Antes de empezar:** los {ref}`capítulos 0 a 5 <funciones>`.

**Tiempo estimado:** 3 a 4 horas.

:::
<!-- {note} En este capítulo -->

## Introducción

En el {ref}`capítulo 0 <metodo-polya>` viste el método de Pólya: cuatro etapas
para encarar un problema sin saltar directo a escribir. En ese momento sólo
tenías papel, diagramas de flujo y pseudocódigo. Ahora sabés Python: variables,
condicionales, lazos, listas y funciones.

Este capítulo no agrega herramientas nuevas. Muestra cómo se **usan juntas**,
recorriendo dos problemas completos, etapa por etapa, con el mismo cuidado que
vas a necesitar en los trabajos prácticos y en los parciales.

| Etapa | Qué hacés | Con qué |
|:--|:--|:--|
| **1. Comprender** | Entender qué te piden, sin pensar todavía en el código | {ref}`Las 5 preguntas <las-cinco-preguntas>` y ejemplos concretos |
| **2. Planificar** | Decidir los pasos y reconocer los patrones | Pseudocódigo o diagrama de flujo |
| **3. Ejecutar** | Traducir el plan a Python | El plan, renglón por renglón |
| **4. Examinar** | Comprobar que funciona y buscar dónde falla | Prueba de escritorio y casos de prueba en hijitus |

---

## Problema 1: La planilla de notas

:::{note} Problema

Un docente quiere cargar las notas de un parcial, una por una, y terminar
ingresando `-1`. Al final, el programa tiene que mostrar el promedio, la nota
más alta y cuántos estudiantes aprobaron (nota mayor o igual a 4). Las notas
válidas van de 0 a 10.

:::
<!-- {note} Problema -->

(polya-comprender)=
### 1. Comprender el problema

La tentación es empezar a escribir `input(...)`. Todavía no: primero las {ref}`5 preguntas <las-cinco-preguntas>`.

1. **¿Qué datos entran?** Una serie de notas, de a una. No se sabe cuántas: la
   carga termina cuando aparece `-1`.
2. **¿Qué resultado sale?** Tres cosas: el promedio, la nota más alta y la
   cantidad de aprobados.
3. **¿Qué pasos hay en el medio?** Por cada nota: contarla, sumarla, ver si es
   la más alta hasta ahora y ver si aprueba.
4. **¿Qué casos especiales hay?**
   - Que el docente ingrese `-1` de entrada, sin ninguna nota. No hay promedio
     posible.
   - Que ingrese una nota fuera de rango, como `11` o `-5`. No hay que contarla.
5. **¿Hay algo que se repite?** Sí: leer una nota y procesarla, hasta el `-1`.

Las respuestas se vuelven concretas con **ejemplos de entrada y salida**,
calculados a mano antes de escribir una sola línea:

| Entrada | Salida esperada |
|:--|:--|
| `7`, `2`, `9`, `-1` | promedio 6.0, máxima 9, 2 aprobados |
| `4`, `-1` | promedio 4.0, máxima 4, 1 aprobado |
| `-1` | «No se cargaron notas» |
| `8`, `15`, `6`, `-1` | «Nota inválida» para el 15; promedio 7.0, máxima 8, 2 aprobados |

:::{tip} Esta tabla vale oro

Estos ejemplos se vuelven a usar en la etapa 4, para comprobar el programa. Si
no podés completar la tabla a mano, todavía no entendiste el problema, y el
código no lo va a arreglar.

:::
<!-- {tip} Esta tabla vale oro -->

(polya-planificar)=
### 2. Concebir un plan

Antes de inventar algo, conviene preguntarse: **¿ya resolví algo parecido?**
Este problema es una combinación de los patrones del {ref}`capítulo 0 <patron-acumulador>`:

- **Lazo con centinela:** leer hasta que aparezca `-1` (el centinela).
- **Contador:** `cantidad` de notas válidas y `aprobados`.
- **Acumulador:** `suma` de las notas, para el promedio.
- **Máximo:** la nota más alta hasta ahora.

Con los patrones identificados, el plan en pseudocódigo se arma casi solo:

```{code-block} text
:linenos:
INICIO PlanillaDeNotas
    cantidad ⟸ 0
    aprobados ⟸ 0
    suma ⟸ 0
    maxima ⟸ -1
    LEER nota
    MIENTRAS nota != -1 HACER
        SI nota < 0 O nota > 10 ENTONCES
            MOSTRAR "Nota inválida"
        SINO
            cantidad ⟸ cantidad + 1
            suma ⟸ suma + nota
            SI nota >= 4 ENTONCES
                aprobados ⟸ aprobados + 1
            FIN_SI
            SI nota > maxima ENTONCES
                maxima ⟸ nota
            FIN_SI
        FIN_SI
        LEER nota
    FIN_MIENTRAS
    SI cantidad = 0 ENTONCES
        MOSTRAR "No se cargaron notas"
    SINO
        MOSTRAR suma / cantidad, maxima, aprobados
    FIN_SI
FIN

```
<!-- {code-block} text -->

Dos decisiones del plan merecen una explicación:

- **`maxima` empieza en `-1`.** El patrón del máximo dice «empezar con el primer
  valor», pero acá hay un atajo: como toda nota válida es mayor o igual a 0,
  cualquier valor menor que 0 sirve de punto de partida, porque la primera nota
  válida lo va a reemplazar.
- **Se lee dos veces.** Una lectura antes del lazo, para tener algo que comparar
  con `-1`, y otra al final de cada vuelta. Es la forma del lazo con centinela
  del {ref}`capítulo 3 <while-contador>`.

El mismo plan, como diagrama de flujo y como bloques:

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}

- type: flowchart
  start: INICIO
  end: FIN
  steps:
    - "cantidad, aprobados, suma ⟸ 0"
    - "maxima ⟸ -1"
    - {io: "LEER nota"}
    - while: "nota != -1"
      do:
        - if: "nota < 0 O nota > 10"
          then:
            - {io: "MOSTRAR \"Nota inválida\""}
          else:
            - "cantidad ⟸ cantidad + 1"
            - "suma ⟸ suma + nota"
            - if: "nota >= 4"
              then:
                - "aprobados ⟸ aprobados + 1"
            - if: "nota > maxima"
              then:
                - "maxima ⟸ nota"
        - {io: "LEER nota"}
    - if: "cantidad = 0"
      then:
        - {io: "MOSTRAR \"No se cargaron notas\""}
      else:
        - {io: "MOSTRAR suma / cantidad, maxima, aprobados"}
- type: number_line
  range: [-3, 13]
  step: 1
  guides: true
  lines:
    - label: "nota == -1"
      points:
        - {value: -1, label: "Fin (centinela)", color: amber}
    - label: "nota < 0 o nota > 10"
      intervals:
        - {from: -inf, to: -1, rightOpen: true, color: red}
        - {from: -1, to: 0, leftOpen: true, rightOpen: true, color: red}
        - {from: 10, to: inf, leftOpen: true, label: "Inválida", color: red}
    - label: "0 <= nota < 4"
      intervals:
        - {from: 0, to: 4, rightOpen: true, label: "Desaprobada", color: blue}
    - label: "4 <= nota <= 10"
      intervals:
        - {from: 4, to: 10, label: "Aprobada", color: green}

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}

- type: flowchart
  style: blockly
  steps:
    - "cantidad = 0"
    - "aprobados = 0"
    - "suma = 0"
    - "maxima = -1"
    - "nota = int(input(\"Nota: \"))"
    - while: "nota != -1"
      do:
        - if: "nota < 0 or nota > 10"
          then:
            - {io: "print(\"Nota inválida\")"}
          else:
            - "cantidad = cantidad + 1"
            - "suma = suma + nota"
            - if: "nota >= 4"
              then:
                - "aprobados = aprobados + 1"
            - if: "nota > maxima"
              then:
                - "maxima = nota"
        - "nota = int(input(\"Nota: \"))"
    - if: "cantidad == 0"
      then:
        - {io: "print(\"No se cargaron notas\")"}
      else:
        - {io: "print(suma / cantidad, maxima, aprobados)"}
- type: number_line
  range: [-3, 13]
  step: 1
  guides: true
  lines:
    - label: "nota == -1"
      points:
        - {value: -1, label: "Fin (centinela)", color: amber}
    - label: "nota < 0 o nota > 10"
      intervals:
        - {from: -inf, to: -1, rightOpen: true, color: red}
        - {from: -1, to: 0, leftOpen: true, rightOpen: true, color: red}
        - {from: 10, to: inf, leftOpen: true, label: "Inválida", color: red}
    - label: "0 <= nota < 4"
      intervals:
        - {from: 0, to: 4, rightOpen: true, label: "Desaprobada", color: blue}
    - label: "4 <= nota <= 10"
      intervals:
        - {from: 4, to: 10, label: "Aprobada", color: green}

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

(polya-ejecutar)=
### 3. Ejecutar el plan

Con un buen plan, escribir el programa es **traducir**, renglón por renglón. Las
únicas decisiones nuevas son de Python: `LEER` se vuelve `int(input(...))`, `O`
se vuelve `or`, `=` en una comparación se vuelve `==` y el `FIN_...` de cada
bloque se vuelve el fin de la {term}`indentación`.

% hijitus: entrada 8 6 9 -1
```{code-block} python
:linenos:
cantidad = 0
aprobados = 0
suma = 0
maxima = -1

nota = int(input("Nota (-1 para terminar): "))
while nota != -1:
    if nota < 0 or nota > 10:
        print("Nota inválida")
    else:
        cantidad = cantidad + 1
        suma = suma + nota
        if nota >= 4:
            aprobados = aprobados + 1
        if nota > maxima:
            maxima = nota
    nota = int(input("Nota (-1 para terminar): "))

if cantidad == 0:
    print("No se cargaron notas")
else:
    print(f"Promedio: {suma / cantidad}")
    print(f"Nota más alta: {maxima}")
    print(f"Aprobados: {aprobados}")

```
<!-- {code-block} python -->

:::{tip} Estilo

El código usa nombres que dicen qué guardan (`cantidad`, `aprobados`, `maxima`),
como pide la regla {ref}`0x0001h`. Compará con una versión con `c`, `a` y `m`:
el algoritmo sería el mismo, pero para entenderlo habría que volver al plan.

:::
<!-- {tip} Estilo -->

#### Ordenar con funciones

Con lo del {ref}`capítulo 5 <funciones>`, una parte del programa puede tener su
propio nombre. La validación de la nota es una pregunta con respuesta sí o no,
así que es un buen candidato:

```{code-block} python
:linenos:
NOTA_MINIMA = 0
NOTA_MAXIMA = 10
NOTA_APROBACION = 4


def es_nota_valida(nota):
    """Devuelve True si nota está entre NOTA_MINIMA y NOTA_MAXIMA."""
    return nota >= NOTA_MINIMA and nota <= NOTA_MAXIMA


def promedio(suma, cantidad):
    """Devuelve suma / cantidad. cantidad tiene que ser mayor que 0."""
    return suma / cantidad

```
<!-- {code-block} python -->

Y el lazo queda más fácil de leer, porque dice **qué** pregunta en lugar de
**cómo**:

% hijitus: no
``` python
    if not es_nota_valida(nota):
        print("Nota inválida")
    else:
        ...
```
<!-- python -->

Las constantes en mayúsculas evitan los {term}`números mágicos`: si mañana la
escala es de 1 a 10, hay que cambiar un solo renglón.

(polya-revisar)=
### 4. Examinar la solución

Que el programa **corra** no quiere decir que esté **bien**. Esta etapa tiene
dos herramientas.

#### Prueba de escritorio

Seguí el programa a mano con la entrada `7`, `2`, `-1`, como en el
{ref}`capítulo 0 <pruebas-escritorio>`. Cada fila es un paso y muestra cómo
quedan las variables:

:::{dibu}
:label: fig-traza-planilla
:caption: Prueba de escritorio de la planilla con las notas 7, 2 y el centinela -1.
:align: center
type: trace_table
variant: program
condition: 'nota != -1'
columns: [nota, cantidad, suma, aprobados, maxima]
rows:
  - {stage: initial, step: 'Valores iniciales y primera lectura', input: 7,
    values: [7, 0, 0, 0, -1]}
  - {stage: iteration, step: 'Evaluar la condición', check: true, values: [7, 0,
    0, 0, -1]}
  - {stage: iteration, step: 'Válida: contar y sumar', values: [7, 1, 7, 0, -1]}
  - {stage: iteration, step: '7 >= 4: aprueba', values: [7, 1, 7, 1, -1]}
  - {stage: iteration, step: '7 > -1: nueva máxima', values: [7, 1, 7, 1, 7]}
  - {stage: iteration, step: 'Leer de nuevo', input: 2, values: [2, 1, 7, 1, 7]}
  - {stage: iteration, step: 'Evaluar la condición', check: true, values: [2, 1,
    7, 1, 7]}
  - {stage: iteration, step: 'Válida: contar y sumar', values: [2, 2, 9, 1, 7]}
  - {stage: iteration, step: 'Leer de nuevo', input: -1, values: [-1, 2, 9, 1,
    7]}
  - {stage: iteration, step: 'Evaluar la condición', check: false, values: [-1,
    2, 9, 1, 7]}
  - {stage: output, step: 'Mostrar', values: [-1, 2, 9, 1, 7], output: '4.5 / 7
    / 1'}

:::
<!-- {dibu} -->

El `2` no aprueba ni supera a `7`, así que en esa vuelta sólo cambian `cantidad`
y `suma`. El resultado coincide con lo que se espera a mano: promedio 4.5,
máxima 7, un aprobado.

En hijitus podés hacer la misma prueba sin papel: con `F10` el programa avanza
una línea por vez y el panel de variables muestra la tabla de arriba, fila por
fila.

#### Probar con los casos de la etapa 1

Ahora sí, a ejecutar. Cada fila de la tabla de ejemplos de la etapa 1 es un
**caso de prueba**: se ejecuta el programa, se ingresa la entrada y se compara
la salida con la esperada. Hay que probar **todos**, no sólo el que «seguro
anda».

Supongamos que, en el apuro, la versión en Python se hubiera escrito sin el `if
cantidad == 0` del final:

% hijitus: no
``` python
print(f"Promedio: {suma / cantidad}")
```
<!-- python -->

Con los dos primeros casos funciona perfecto. Con el tercero, que empieza con
`-1`:

``` text
Traceback (most recent call last):
  File "main.py", line 19, in <module>
    print(f"Promedio: {suma / cantidad}")
                       ~~~~~^~~~~~~~~~
ZeroDivisionError: division by zero
```
<!-- text -->

Como `cantidad` quedó en `0`, la división falla. El mensaje se lee como en el
{ref}`capítulo 1 <leer-errores>`: la última línea dice qué pasó (una división
por cero) y la de arriba, dónde. El caso especial que anotamos en la etapa 1 es
justo el que encuentra el error. Por eso se anotan.

#### Mirar hacia atrás

Con el programa andando, Pólya propone una última pregunta: **¿qué me llevo de
este problema?**

- **¿Se puede reutilizar algo?** `es_nota_valida` sirve para cualquier programa
  con notas.
- **¿Hay una forma más simple?** Si las notas estuvieran en una lista, `max()` y
  `sum()` del {ref}`capítulo 4 <estructuras-datos>` resolverían el máximo y la
  suma en una línea. Acá no conviene: habría que guardar todas las notas sólo
  para eso.
- **¿Qué patrón aparece?** El centinela con contador, acumulador y máximo va a
  volver una y otra vez: cuentas bancarias, temperaturas, ventas del día.

---

## Problema 2: Validar una contraseña

Este problema es más corto, así que las etapas van más rápido. Fijate que el
orden es el mismo.

:::{note} Problema

Escribir una función `es_contraseña_segura(contraseña)` que devuelva `True` si
la contraseña tiene al menos 8 caracteres, al menos una mayúscula, al menos una
minúscula y al menos un dígito, y `False` si no.

:::
<!-- {note} Problema -->

### Comprender

- **Entrada:** una {term}`cadena <Cadena>`. **Salida:** un {term}`booleano <Booleano>`.
- **Cuatro condiciones**, y tienen que cumplirse **todas**.
- **Casos de prueba**, uno por cada forma de fallar y uno que pasa:

| Contraseña | Resultado | Por qué |
|:--|:--|:--|
| `"Clave2024"` | `True` | Cumple todo |
| `"Cl4ve"` | `False` | Muy corta |
| `"clave2024"` | `False` | Sin mayúscula |
| `"CLAVE2024"` | `False` | Sin minúscula |
| `"ClaveSegura"` | `False` | Sin dígito |
| `""` | `False` | Vacía: muy corta |

### Planificar

«Al menos una mayúscula» es una pregunta del tipo **¿apareció algo?**: el patrón
{ref}`bandera <patron-bandera>`. Hacen falta tres banderas, una por tipo de
carácter, y un recorrido con `for` por la cadena.

¿Cómo se sabe si un carácter es mayúscula? Con lo que ya conocés: con `in`,
preguntando si está en una cadena que tiene todas las mayúsculas.

```{code-block} text
:linenos:
INICIO EsContraseñaSegura
    SI longitud(contraseña) < 8 ENTONCES
        DEVOLVER Falso
    FIN_SI
    hay_mayuscula ⟸ Falso
    hay_minuscula ⟸ Falso
    hay_digito ⟸ Falso
    PARA cada caracter de contraseña HACER
        SI caracter está en MAYUSCULAS ENTONCES
            hay_mayuscula ⟸ Verdadero
        FIN_SI
        SI caracter está en MINUSCULAS ENTONCES
            hay_minuscula ⟸ Verdadero
        FIN_SI
        SI caracter está en DIGITOS ENTONCES
            hay_digito ⟸ Verdadero
        FIN_SI
    FIN_PARA
    DEVOLVER hay_mayuscula Y hay_minuscula Y hay_digito
FIN

```
<!-- {code-block} text -->

### Ejecutar

```{code-block} python
:linenos:
LONGITUD_MINIMA = 8
MAYUSCULAS = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
MINUSCULAS = "abcdefghijklmnñopqrstuvwxyz"
DIGITOS = "0123456789"


def es_contraseña_segura(contraseña):
    """Devuelve True si contraseña tiene al menos LONGITUD_MINIMA caracteres,
    una mayúscula, una minúscula y un dígito."""
    if len(contraseña) < LONGITUD_MINIMA:
        return False

    hay_mayuscula = False
    hay_minuscula = False
    hay_digito = False
    for caracter in contraseña:
        if caracter in MAYUSCULAS:
            hay_mayuscula = True
        if caracter in MINUSCULAS:
            hay_minuscula = True
        if caracter in DIGITOS:
            hay_digito = True

    return hay_mayuscula and hay_minuscula and hay_digito

```
<!-- {code-block} python -->

Los tres `if` son independientes, y no un `if`/`elif`, porque cada carácter se
compara con las tres cadenas. Con `elif` funcionaría igual, porque un carácter
no puede ser mayúscula y dígito a la vez, pero hay que pensarlo para estar
seguro. Con tres `if` no hay nada que pensar.

### Examinar

Como es una función que **devuelve** un valor, los casos de prueba se pueden
escribir como código y ejecutar todos juntos:

% hijitus: no
```{code-block} python
:linenos:
print(es_contraseña_segura("Clave2024"))    # True
print(es_contraseña_segura("Cl4ve"))        # False
print(es_contraseña_segura("clave2024"))    # False
print(es_contraseña_segura("CLAVE2024"))    # False
print(es_contraseña_segura("ClaveSegura"))  # False
print(es_contraseña_segura(""))             # False

```
<!-- {code-block} python -->

Si una línea no muestra lo que dice su comentario, ya sabés qué caso mirar. Un
caso borde que conviene agregar: una contraseña de **exactamente** 8 caracteres,
como `"Clave202"`. Así se comprueba que la comparación es `< 8` y no `<= 8`.

:::{note} Más adelante

Python tiene formas más cortas de preguntar si un carácter es mayúscula (los
métodos de cadenas, en el {ref}`Apéndice F <referencia-str>`). La lógica es la
misma: el plan no cambia, sólo la traducción.

:::
<!-- {note} Más adelante -->

---

## Cuando no sale: estrategias de rescate

Las cuatro etapas ordenan el trabajo, pero a veces uno se queda trabado en la
segunda: no aparece el plan. Estas estrategias ayudan a destrabarse.

### Buscar un problema parecido

Casi ningún problema es del todo nuevo. Repasá los {ref}`patrones del capítulo 0 <patron-acumulador>` y preguntate cuál se parece: ¿hay que juntar valores
(acumulador), contar (contador), quedarse con el mejor (máximo) o saber si algo
pasó (bandera)?

### Resolver una versión más chica

Si el problema completo es demasiado, sacale partes y resolvé lo que queda. Para
la planilla de notas:

1. Sumar las notas hasta el `-1`, sin validar nada.
2. Agregar el contador y mostrar el promedio.
3. Agregar el caso de «ninguna nota».
4. Agregar la validación del rango.
5. Agregar el máximo y los aprobados.

Cada paso se prueba antes de pasar al siguiente. Cuando algo falla, el error
está en lo último que agregaste.

### Dividir en partes con nombre

Si una parte del problema se puede describir con una frase («validar la nota»,
«contar las vocales»), probablemente sea una función. Escribila y probala sola,
y después usala en el programa grande. Es lo que hicimos con `es_nota_valida` y
con `es_contraseña_segura`.

### Trabajar hacia atrás

Empezá por el resultado y preguntate qué necesitás justo antes. Para mostrar una
lista de cuadrados `[1, 4, 9, 16, 25]`:

- Necesito una lista con esos números, así que empiezo con una lista vacía y le
  voy agregando.
- Cada número es `n * n`, con `n` de 1 a 5.
- Para recorrer de 1 a 5, `range(1, 6)`.

``` python
cuadrados = []
for n in range(1, 6):
    cuadrados.append(n * n)
print(cuadrados)
```
<!-- python -->

### Hacerlo a mano primero

Si no sabés cómo lo haría la computadora, hacelo vos con lápiz y papel, con un
ejemplo chico, y prestá atención a **qué hacés**. «Miro el primer número, me lo
acuerdo; miro el segundo, si es más grande me olvido del primero...» Eso ya es
el patrón del máximo.

---

## Ejercicios

Resolvé cada uno pasando por las cuatro etapas. Antes de escribir código,
escribí la tabla de casos de prueba de la etapa 1.

:::{exercise}
:label: ejercicio-polya-1

Escribí una función `es_primo(n)` que devuelva `True` si el entero `n` es primo
y `False` si no. Un número es primo si es mayor que 1 y sólo es divisible por 1
y por sí mismo.

**Ejemplos:** `es_primo(2)` → `True`, `es_primo(17)` → `True`, `es_primo(15)` →
`False`, `es_primo(1)` → `False`.

:::
<!-- {exercise} -->

::::{solution} ejercicio-polya-1
:class: dropdown

**Comprender.** Hay que buscar un divisor entre 2 y `n - 1`. Si aparece alguno,
no es primo. Casos especiales: los números menores que 2 no son primos.

**Planificar.** Es una búsqueda con bandera: recorrer los posibles divisores
mientras no se haya encontrado ninguno.

**Ejecutar.**

```{code-block} python
:linenos:
def es_primo(n):
    """Devuelve True si n es primo."""
    if n < 2:
        return False

    hay_divisor = False
    divisor = 2
    while divisor < n and not hay_divisor:
        if n % divisor == 0:
            hay_divisor = True
        divisor = divisor + 1

    return not hay_divisor

```
<!-- {code-block} python -->

**Examinar.** Probá 2 (el lazo no da ninguna vuelta), 3, 17, 1, 4 y 15. Para
pensar: ¿hace falta probar divisores más grandes que la mitad de `n`?

::::
<!-- {solution} ejercicio-polya-1 -->

:::{exercise}
:label: ejercicio-polya-2

Escribí una función `elementos_comunes(lista1, lista2)` que devuelva una lista
nueva con los elementos que aparecen en las dos listas, sin repetidos.

**Ejemplo:** `elementos_comunes([1, 2, 3, 4, 4], [4, 3, 5, 4])` → `[3, 4]`.

:::
<!-- {exercise} -->

::::{solution} ejercicio-polya-2
:class: dropdown

**Comprender.** El orden del resultado sigue al de `lista1`. Casos especiales:
alguna lista vacía (el resultado es `[]`) y elementos repetidos.

**Planificar.** Recorrer `lista1` y agregar cada elemento al resultado si está
en `lista2` **y** todavía no está en el resultado.

**Ejecutar.**

```{code-block} python
:linenos:
def elementos_comunes(lista1, lista2):
    """Devuelve los elementos que están en lista1 y en lista2, sin repetidos."""
    comunes = []
    for elemento in lista1:
        if elemento in lista2 and elemento not in comunes:
            comunes.append(elemento)
    return comunes

```
<!-- {code-block} python -->

**Examinar.** Probá el ejemplo, dos listas sin elementos en común y una lista
vacía. Con los conjuntos del {ref}`capítulo 4 <estructuras-datos>` hay otra
solución: `set(lista1) & set(lista2)`. ¿Qué se pierde con ella?

::::
<!-- {solution} ejercicio-polya-2 -->

:::{exercise}
:label: ejercicio-polya-3

Escribí un programa que pida un entero `n` mayor o igual a 0, volviendo a
pedirlo mientras sea negativo, y muestre su factorial: `n! = n × (n - 1) × ... ×
2 × 1`, con `0! = 1`.

:::
<!-- {exercise} -->

::::{solution} ejercicio-polya-3
:class: dropdown

**Comprender.** Entrada: un entero que puede venir mal (negativo). Salida: un
entero. Casos especiales: `0! = 1` y `1! = 1`.

**Planificar.** Dos patrones: {ref}`validación de entrada <patron-validacion>`
para el dato, y un acumulador que **multiplica**, así que empieza en 1.

**Ejecutar.**

% hijitus: entrada 5
```{code-block} python
:linenos:
n = int(input("Ingresá un entero mayor o igual a 0: "))
while n < 0:
    print("Tiene que ser mayor o igual a 0")
    n = int(input("Ingresá un entero mayor o igual a 0: "))

factorial = 1
for i in range(2, n + 1):
    factorial = factorial * i

print(f"{n}! = {factorial}")

```
<!-- {code-block} python -->

**Examinar.** Con `n = 0` y `n = 1`, `range(2, 1)` y `range(2, 2)` están vacíos:
el lazo no da vueltas y el resultado es 1, que es lo correcto. Probá también 5
(120) y un negativo.

::::
<!-- {solution} ejercicio-polya-3 -->

---

## Resumen

El método de Pólya no es un trámite: es la diferencia entre programar y probar
cosas hasta que algo ande.

1. **Comprender** antes de escribir. Si no podés armar la tabla de ejemplos a
   mano, el código no te va a salvar.
2. **Planificar** con patrones conocidos. La mayoría de los problemas son
   combinaciones de unos pocos.
3. **Ejecutar** es traducir. Un buen plan se pasa a Python casi renglón por
   renglón.
4. **Examinar** con los casos especiales. Son los que encuentran los errores.

Las {ref}`reglas de estilo <0x0000h>` acompañan cada etapa: nombres claros
({ref}`0x0001h`), constantes en lugar de números mágicos y funciones que hacen
una sola cosa ({ref}`0x000Ch`).

### ¿Qué sigue?

Con esto terminás el recorrido principal del curso. Para seguir:

- Practicá con el [banco de
  enunciados](https://ingcom-unrn.github.io/enunciados-python/): cada ejercicio
  es una oportunidad de recorrer las cuatro etapas.
- Los apéndices de la parte «Para profundizar» agregan herramientas: f-strings
  ({ref}`Apéndice B <fstrings>`), diccionarios ({ref}`Apéndice C <diccionarios>`), excepciones ({ref}`Apéndice D <excepciones-capitulo>`) y
  descomposición de programas grandes ({ref}`Apéndice E <descomposicion-profundidad>`).

## Referencias

- Pólya, G. (1945). *How to Solve It: A New Aspect of Mathematical Method*.
  Princeton University Press. En castellano: *Cómo plantear y resolver
  problemas*, Trillas.
- Downey, A., Elkner, J. y Meyers, C. *How to Think Like a Computer Scientist:
  Learning with Python*. [Versión interactiva en Runestone
  Academy](https://runestone.academy/ns/books/published/thinkcspy/index.html).
