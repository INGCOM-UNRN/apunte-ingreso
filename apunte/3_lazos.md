---
title: Lazos
short_title: Lazos
subtitle: Repetir instrucciones con while y for.
---

(lazos-capitulo)=
# Lazos

:::{note} En este capítulo

**Vas a poder:**
- Repetir instrucciones con `while` mientras se cumpla una condición.
- Recorrer cadenas y rangos con `for`.
- Escribir en Python los patrones del capítulo 0: acumulador, contador, máximo,
  bandera y validación.
- Controlar lazos con banderas, `break` y `continue`, y anidarlos.

**Antes de empezar:** el {ref}`capítulo 2 <control-flujo>` y los {ref}`patrones del capítulo 0 <patron-acumulador>`.

**Tiempo estimado:** 4 a 5 horas.

:::
<!-- {note} En este capítulo -->

::::{tip} Mapa del capítulo
:class: dropdown

:::{mermaid}

graph TD
    A[Lazo while] --> B[Patrones]
    B[Patrones] --> C[Cadenas como secuencias]
    C[Cadenas como secuencias] --> D[Banderas]
    D[Banderas] --> E[Lazo for]
    E[Lazo for] --> F[while vs for]
    F[while vs for] --> G[break y continue]
    G[break y continue] --> H[Lazos anidados]

:::
<!-- {mermaid} -->

::::
<!-- {tip} Mapa del capítulo -->

## Introducción: ¿Por qué Repetir?

En el capítulo 2 el programa elegía un camino y lo recorría una vez. Muchos
problemas piden otra cosa: hacer lo mismo varias veces. Sumar las notas de un
curso, pedir una contraseña hasta que sea correcta o mostrar una tabla de
multiplicar son tareas repetitivas.

Sin lazos, la única salida es copiar las instrucciones:

``` python
print(1)
print(2)
print(3)
print(4)
print(5)
```
<!-- python -->

Sirve para cinco números, pero no para mil, y no sirve si la cantidad depende de
lo que ingrese el usuario. Un **{term}`lazo`** resuelve esto: escribís el bloque
una vez y le decís cuándo repetirlo.

Python tiene dos lazos:

- `while` repite **mientras** una condición sea verdadera. Sirve cuando no sabés
  de antemano cuántas vueltas hacen falta.
- `for` repite **para cada** elemento de una secuencia. Sirve cuando sabés qué
  vas a recorrer.

Son las versiones en Python de `MIENTRAS` y `PARA`, que ya usaste en el
pseudocódigo del {ref}`capítulo 0 <primeros-pasos-algoritmos>`.

---

(while-lazos)=
## Lazos indefinidos - `while`: Mientras que…

El lazo `while` continúa ejecutándose mientras una condición sea verdadera.

### Sintaxis Básica

% hijitus: no
:::{code-cell} ipython3

while condicion:
    # Bloque de código que se repite
    # mientras la condición sea True

:::
<!-- {code-cell} ipython3 -->

### Ejemplo Simple

:::{code-cell} ipython3

contador = 1

while contador <= 5:
    print(f"Contador: {contador}")
    contador = contador + 1

print("Fin del lazo")

:::
<!-- {code-cell} ipython3 -->

**Salida:**
```
Contador: 1
Contador: 2
Contador: 3
Contador: 4
Contador: 5
Fin del lazo
```

**Diagrama de flujo:**

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}

type: flowchart
steps:
  - "contador = 1"
  - while: "contador <= 5"
    do:
      - {io: "print(contador)"}
      - "contador = contador + 1"

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}

type: flowchart
steps:
  - "contador = 1"
  - while: "contador <= 5"
    do:
      - {io: "print(contador)"}
      - "contador = contador + 1"
style: blockly

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

::::::{danger} ¡Cuidado con los Lazos Infinitos!

Si la condición **nunca** se vuelve `False`, el lazo se ejecutará **para
siempre**:

:::::{grid} 1 1 2 2

::::{grid-item-card} Lazo Infinito (¡Ooops!)

% hijitus: no
``` python
contador = 1
while contador <= 5:
    print(contador)
    # ¡Olvidamos incrementar!
```
<!-- python -->

**Problema:** `contador` siempre vale 1  
**Resultado:** Imprime "1" infinitamente
**Solución:** Cortá la ejecución con **Terminar** (`Shift+F5`) en hijitus.

::::
<!-- {grid-item-card} Lazo Infinito (¡Ooops!) -->

::::{grid-item-card} ✓ Lazo Correcto

``` python
contador = 1
while contador <= 5:
    print(contador)
    contador = contador + 1 # ✓ Incrementa
```
<!-- python -->

**Funciona:** `contador` cambia  
**Resultado:** Imprime 1, 2, 3, 4, 5 y termina ✓

::::
<!-- {grid-item-card} ✓ Lazo Correcto -->

:::::
<!-- {grid} 1 1 2 2 -->

**Checklist anti-lazos-infinitos:**
- [ ] ¿La condición puede volverse `False`?
- [ ] ¿Modifico las variables de la condición dentro del lazo?
- [ ] ¿Hay una forma de salir del lazo?

**Tip:** Si tu programa "se colgó", probablemente tenés un lazo infinito.
Presioná **Ctrl+C** para detenerlo.

::::::
<!-- {danger} ¡Cuidado con los Lazos Infinitos! -->

### Patrones de lazos `while`

Los patrones son fragmentos de código con estructuras comunes. Son los mismos
cinco que viste en pseudocódigo en el {ref}`capítulo 0 <patron-acumulador>`, con
los mismos nombres: acumulador, contador, máximo, bandera y validación de
entrada. Acá están escritos en Python. También se aplican a lazos `for`.

:::{important} Patrones universales

Estos patrones son **independientes del tipo de lazo**. Lo que importa es la
lógica del patrón, no si usás `while` o `for`. Aprendé a reconocer el patrón y
luego elegí el lazo más apropiado para tu problema.

:::
<!-- {important} Patrones universales -->

(while-acumulador)=
#### Patrón Acumulador

En pseudocódigo: {ref}`patron-acumulador`.

Este patrón se utiliza cuando necesitás **acumular** un resultado a través de
múltiples iteraciones. La clave es tener una variable externa que guarda el
“total” hasta el momento.

Por ejemplo, si querés calcular la suma total de una serie de números, necesitás
una variable (el acumulador) que empiece en cero y vaya sumando cada nuevo
número que procesás.

**Cómo funciona:**
1.  **Inicialización:** Creás una variable acumuladora con un valor neutro (`0`
    para suma, `1` para multiplicación, `""` para cadenas).
2.  **Proceso:** En cada vuelta del lazo, actualizás el acumulador agregándole
    el valor actual.
3.  **Resultado:** Al finalizar el lazo, la variable contiene el resultado
    total.

:::{code-cell} ipython3

# Calcular la suma de los primeros 10 números
suma = 0  # Acumulador (empieza en 0)
contador = 1

while contador <= 10:
    suma = suma + contador  # Acumula el valor
    contador = contador + 1

print(f"La suma de 1 a 10 es: {suma}")

:::
<!-- {code-cell} ipython3 -->

:::{tip} Patrón Acumulador

**Estructura:**
1. Inicializar {term}`acumulador` en 0.
2. En cada vuelta, sumar al {term}`acumulador`.
3. Al final, el {term}`acumulador` tiene el total.

**Usos:** Sumar números, contar elementos, promedios.

:::
<!-- {tip} Patrón Acumulador -->


(while-contador)=
Cuando el lazo termina con un **centinela** (un valor que marca el fin de la
entrada), el acumulador suma mientras el número leído no sea `0`. La siguiente
figura muestra, paso a paso, cómo cambian `numero` y `suma` con la entrada `4` y
después `0`:

:::{dibu}
:label: fig-traza-centinela
:caption: Traza de un lazo con centinela. Con la entrada 4 se suma y se lee 0; la condición es falsa y se imprime la suma 4.
:align: center
type: trace_table
variant: program
condition: 'numero != 0'
columns: [numero, suma]
rows:
  - {stage: initial, step: 'Primera lectura', input: 4, values: [4, 0]}
  - {stage: iteration, step: 'Evaluar la condición', check: true, values: [4,
    0]}
  - {stage: iteration, step: 'Sumar', values: [4, 4]}
  - {stage: iteration, step: 'Leer de nuevo', input: 0, values: [0, 4]}
  - {stage: iteration, step: 'Evaluar la condición', check: false, values: [0,
    4]}
  - {stage: output, step: 'Imprimir', values: [0, 4], output: 4}

:::
<!-- {dibu} -->
<!-- {dibu} fig-traza-centinela -->

(py-patron-contador)=
#### Patrón Contador

En pseudocódigo: {ref}`patron-contador`.

A veces no querés sumar los valores en sí, sino simplemente saber **cuántas
veces** ocurre algo o en qué paso estás. Para esto sirve el patrón contador.

Este patrón utiliza una variable de control que se incrementa (o decrementa) en
cada iteración. Es fundamental para controlar lazos `while` que deben ejecutarse
un número específico de veces.

**Tipos:**
*   **Ascendente:** Empieza en un valor bajo y sube hasta un límite. Útil para
    recorrer índices o contar pasos.
*   **Descendente:** Empieza en un valor alto y baja hasta cero. Útil para
    cuentas regresivas o cuando necesitás procesar algo en orden inverso.

:::{code-cell} ipython3

print("Contador ascendente:")
TOPE = 5
posicion = 1

while posicion < TOPE:
    faltantes = TOPE - posicion
    print(f" {posicion} / {faltantes}...")
    posicion = posicion + 1

print("Listo! ")

:::
<!-- {code-cell} ipython3 -->

:::{note} Sobre `TOPE`

Aunque no es estrictamente necesario usar una variable en mayúsculas para el
valor límite, su uso facilita la lectura al evitar los llamados {term}`números mágicos`.

Además, si tenemos que cambiar el límite, es mucho más fácil hacerlo en un solo
lugar.

:::
<!-- {note} Sobre `TOPE` -->


:::{code-cell} ipython3

print("Cuenta regresiva para despegue:")
numero = 10

while numero > 0:
    print(f"   {numero}...")
    numero = numero - 1

print("   ¡DESPEGUE! ")

:::
<!-- {code-cell} ipython3 -->

(py-patron-maximo)=
#### Patrón Máximo

En pseudocódigo: {ref}`patron-maximo`.

Para encontrar el valor más grande, se guarda el mejor visto hasta ahora y se lo
compara con cada valor nuevo. El primer valor leído es el candidato inicial. En
este ejemplo los números se leen hasta un `0`, que funciona como centinela:

% hijitus: entrada 5 12 3 0
```{code-block} python
:linenos:
numero = int(input("Número (0 para terminar): "))

if numero == 0:
    print("No se ingresaron números")
else:
    maximo = numero  # el primero es el mejor hasta ahora
    while numero != 0:
        if numero > maximo:
            maximo = numero  # apareció uno mejor
        numero = int(input("Número (0 para terminar): "))
    print(f"El mayor es {maximo}")

```
<!-- {code-block} python -->

El `if` de afuera cubre el caso en que el primer número ya es el centinela: no
hay ningún valor para comparar. Para el **mínimo** sólo cambia la comparación:
`numero < minimo`.

:::{tip} Patrón Máximo

**Estructura:**
1. El primer valor es el máximo provisional.
2. En cada vuelta, si el valor nuevo es mayor, lo reemplaza.
3. Al final, el máximo provisional es el definitivo.

:::
<!-- {tip} Patrón Máximo -->

(while-compuesto)=
#### Patrón Validación de Entrada

En pseudocódigo: {ref}`patron-validacion`.

Este es uno de los usos más potentes del `while`: **garantizar que un dato sea
válido**.

A diferencia de un `if` que solo chequea una vez, el `while` chequea
**mientras** el dato sea incorrecto. Esto obliga al programa a detenerse y pedir
el dato nuevamente hasta que el usuario ingrese algo válido o se cumpla una
condición de salida (como agotar intentos).

**Lógica:** “Mientras el dato sea inválido, volvé a pedirlo”.

% hijitus: entrada python123
:::{code-cell} ipython3

# Pedir contraseña hasta que sea correcta
PASSWORD_CORRECTA = "python123"

# Inicializamos con un valor incorrecto para entrar al lazo
contraseña = input("Ingrese la contraseña: ")

# Este lazo se lee: "Mientras la contraseña sea incorrecta..."
while contraseña != PASSWORD_CORRECTA:
    print(f"✗ Contraseña incorrecta.")
    contraseña = input("Ingrese la contraseña: ")

print("✓ ¡Acceso concedido!")

:::
<!-- {code-cell} ipython3 -->

Para evitar quedarnos atrapados en un lazo infinito si el usuario no sabe la
contraseña, podemos combinar condiciones lógicas (usando `and`). Así, el lazo
continúa solo si la contraseña es incorrecta **Y** todavía quedan intentos
disponibles.

% hijitus: entrada python123
:::{code-cell} ipython3

# Pedir contraseña hasta que sea correcta O se acaben los intentos
PASSWORD_CORRECTA = "python123"
intentos = 0
MAX_INTENTOS = 3

contraseña = input("Ingrese la contraseña: ")
intentos = intentos + 1

# Este lazo se lee:
# "Mientras la contraseña sea incorrecta Y queden intentos..."
while contraseña != PASSWORD_CORRECTA and intentos < MAX_INTENTOS:
    print(f"✗ Contraseña incorrecta. Te quedan {MAX_INTENTOS - intentos}
    intentos.")
    contraseña = input("Ingrese la contraseña: ")
    intentos = intentos + 1

if contraseña == PASSWORD_CORRECTA:
    print("✓ ¡Acceso concedido!")
else:
    print("Cuenta bloqueada por seguridad")

:::
<!-- {code-cell} ipython3 -->

:::{note} Patrón Validación

Este patrón es **muy común** en programación:
- Sistemas de login.
- Validación de datos.
- Menús interactivos.
- Juegos (seguir jugando mientras…). 

:::
<!-- {note} Patrón Validación -->

### Para practicar

::::{exercise}
:label: ej-c-traza-while

Completá la prueba de escritorio. Cada fila es una vuelta del lazo: la condición
se evalúa al comienzo y los valores son los del final de la vuelta. ¿Qué muestra
el programa?

```{code-block} python
:linenos:
n = 20
pasos = 0
while n > 1:
    n = n // 2
    pasos = pasos + 1
print(pasos)

```
<!-- {code-block} python -->

:::{dibu}

type: trace_table
variant: program
condition: 'n > 1'
columns: [n, pasos]
rows:
  - {stage: initial, step: 'Valores iniciales', values: [20, 0]}
  - {stage: iteration, step: 'Vuelta 1', check: null, values: [null, null]}
  - {stage: iteration, step: 'Vuelta 2', check: null, values: [null, null]}
  - {stage: iteration, step: 'Vuelta 3', check: null, values: [null, null]}
  - {stage: iteration, step: 'Vuelta 4', check: null, values: [null, null]}
  - {stage: iteration, step: 'Evaluar', check: null, values: [null, null]}
  - {stage: output, step: 'Mostrar', values: [null, null], output: null}

:::
<!-- {dibu} -->

::::
<!-- {exercise} -->

::::{solution} ej-c-traza-while
:class: dropdown

:::{dibu}

type: trace_table
variant: program
condition: 'n > 1'
columns: [n, pasos]
rows:
  - {stage: initial, step: 'Valores iniciales', values: [20, 0]}
  - {stage: iteration, step: 'Vuelta 1', check: true, values: [10, 1]}
  - {stage: iteration, step: 'Vuelta 2', check: true, values: [5, 2]}
  - {stage: iteration, step: 'Vuelta 3', check: true, values: [2, 3]}
  - {stage: iteration, step: 'Vuelta 4', check: true, values: [1, 4]}
  - {stage: iteration, step: 'Evaluar', check: false, values: [1, 4]}
  - {stage: output, step: 'Mostrar', values: [1, 4], output: 4}

:::
<!-- {dibu} -->

Muestra `4`: la cantidad de veces que se puede dividir 20 por 2, sin decimales,
hasta llegar a 1. Fijate que `5 // 2` es `2`, no `2.5`.

::::
<!-- {solution} ej-c-traza-while -->

::::{exercise}
:label: ej-c-infinito

Este programa debería mostrar los números del 1 al 5, pero no termina nunca.
¿Por qué? Corregilo.

% hijitus: no
``` python
contador = 1
while contador <= 5:
    print(contador)
print("Listo")
```
<!-- python -->

::::
<!-- {exercise} -->

::::{solution} ej-c-infinito
:class: dropdown

`contador` vale siempre 1, porque nada lo cambia dentro del lazo: la condición
nunca se vuelve falsa. Falta la actualización, **con sangría**, para que quede
dentro del lazo:

``` python
contador = 1
while contador <= 5:
    print(contador)
    contador = contador + 1
print("Listo")
```
<!-- python -->

En hijitus, un lazo infinito se corta con `Shift+F5`.

::::
<!-- {solution} ej-c-infinito -->

::::{exercise}
:label: ej-c-bloques-a-flujo

Estos bloques suman números hasta que se ingresa un 0. Dibujá el diagrama de
flujo equivalente y decí qué patrón es.

:::{dibu}

type: flowchart
style: blockly
steps:
  - "suma = 0"
  - "numero = int(input(\"Número: \"))"
  - while: "numero != 0"
    do:
      - "suma = suma + numero"
      - "numero = int(input(\"Número: \"))"
  - {io: "print(suma)"}

:::
<!-- {dibu} -->

::::
<!-- {exercise} -->

::::{solution} ej-c-bloques-a-flujo
:class: dropdown

Es el patrón {ref}`acumulador <patron-acumulador>`, con un lazo con centinela
(el 0). El bloque `while` se convierte en un rombo con una flecha que vuelve;
los bloques de adentro son el camino del «Sí».

:::{dibu}

type: flowchart
start: INICIO
end: FIN
steps:
  - "suma ⟸ 0"
  - {io: "LEER numero"}
  - while: "numero != 0"
    do:
      - "suma ⟸ suma + numero"
      - {io: "LEER numero"}
  - {io: "MOSTRAR suma"}

:::
<!-- {dibu} -->

::::
<!-- {solution} ej-c-bloques-a-flujo -->

:::{exercise}
:label: ej-c-negativos

Escribí un programa que lea números hasta que se ingrese un 0 y muestre cuántos
de ellos fueron negativos. ¿Qué patrón usás?

:::
<!-- {exercise} -->

::::{solution} ej-c-negativos
:class: dropdown

Es el patrón {ref}`contador <patron-contador>`: empieza en 0 y suma 1 sólo
cuando se cumple la condición.

% hijitus: entrada -2 5 -1 0
```{code-block} python
:linenos:
negativos = 0
numero = int(input("Número (0 para terminar): "))
while numero != 0:
    if numero < 0:
        negativos = negativos + 1
    numero = int(input("Número (0 para terminar): "))
print("Negativos:", negativos)

```
<!-- {code-block} python -->

::::
<!-- {solution} ej-c-negativos -->

---

## Cadenas como secuencias de caracteres

Hasta ahora hemos usado cadenas de texto ({term}`Cadena`) simplemente como
“bloques” de información para mostrar mensajes. Sin embargo, en Python, una
cadena es en realidad una **secuencia ordenada de caracteres**.

Esto significa que:
1. Cada caracter tiene una posición única.
2. Podemos acceder a cada caracter individualmente.
3. Podemos recorrer la cadena caracter por caracter.

### Acceso por índice

Al igual que un edificio tiene pisos numerados, una cadena tiene caracteres
numerados llamados **índices**.

:::{danger} Importante

En programación, **siempre** empezamos a contar desde el **0**.
- El primer caracter está en la posición 0.
- El segundo caracter está en la posición 1.
- Y así sucesivamente…

:::
<!-- {danger} Importante -->

``` python
palabra = "Python"

print(palabra[0])  # Imprime 'P'
print(palabra[2])  # Imprime 't'
```
<!-- python -->

:::{dibu}
:label: fig-indices-cadena
:caption: La cadena palabra tiene seis caracteres. P está en el índice 0 y t en el índice 2.
:align: center
type: array
variant: python_sequence
kind: str
name: palabra
values: Python

:::
<!-- {dibu} -->
<!-- {dibu} fig-indices-cadena -->

Podemos usar esto dentro de un lazo `while` para recorrer una cadena:

:::{code-cell} ipython3

mensaje = "Hola"
indice = 0
largo = len(mensaje)  # len() nos dice cuántos caracteres tiene

while indice < largo:
    letra = mensaje[indice]
    print(f"En la posición {indice} está la letra: {letra}")
    indice = indice + 1

:::
<!-- {code-cell} ipython3 -->

Aunque esto funciona, Python nos ofrece una herramienta mucho más elegante y
directa para hacer esto: el lazo `for`.

(banderas-control)=
## Banderas de Control

En pseudocódigo: {ref}`patron-bandera`.

A veces, la condición para detener un lazo no es simple (como llegar a un
número) sino que depende de que ocurra un evento específico (encontrar un dato,
que el usuario cancele, que ocurra un error).

El patrón de **bandera** (flag) utiliza una variable booleana (True/False) para
señalar si ese evento ha ocurrido. El lazo continúa ejecutándose mientras la
bandera esté en un estado (ej: `no_encontrado`) y se detiene cuando cambia.

Según la regla de estilo {ref}`0x0006h`, en lugar de usar `break` y `continue`
para salir abruptamente de lazos complejos, es preferible usar **banderas**.
Esto hace que la lógica de salida sea explícita en la condición del `while`,
facilitando la lectura.

### Patrón Bandera

En este ejemplo, usamos la bandera `encontrado` para controlar el lazo.
Inicialmente es `False`. Si encontramos el objetivo, la cambiamos a `True`, lo
que hará que el `while` termine limpiamente en la próxima evaluación.

:::{code-cell} ipython3

"""Búsqueda con bandera de control."""

texto = "Hola Mundo"
objetivo = "M"
encontrado = False
i = 0

while i < len(texto) and not encontrado:
    if texto[i] == objetivo:
        encontrado = True
        print(f"Encontrado en posición {i}")
    i = i + 1

if not encontrado:
    print("No se encontró el caracter")

:::
<!-- {code-cell} ipython3 -->

### Bandera con varias condiciones de salida

Las banderas brillan cuando tenés múltiples razones para detenerte. En lugar de
tener `break` esparcidos por todo el código, combinás las condiciones en el
encabezado del `while`.

Aquí el lazo continúa solo si: la entrada NO es válida **Y** los intentos son
menores al máximo.

% hijitus: entrada 25
```{code-block} python
:linenos:
"""Validación de entrada con múltiples condiciones."""

entrada_valida = False
intentos = 0
MAX_INTENTOS = 3

while not entrada_valida and intentos < MAX_INTENTOS:
    edad = int(input("Ingrese su edad (18-100): "))
    intentos = intentos + 1
    
    if edad >= 18 and edad <= 100:
        entrada_valida = True
        print("Edad válida registrada")
    else:
        print(f"Edad inválida. Intentos restantes: {MAX_INTENTOS - intentos}")

if not entrada_valida:
    print("Demasiados intentos inválidos")

```
<!-- {code-block} python -->

### Ventajas de las Banderas

1. **Claridad:** El código es más fácil de entender.
2. **Mantenibilidad:** Es fácil agregar condiciones adicionales.
3. **Debugging:** Podés inspeccionar el estado de las banderas.
4. **Testeo:** Las banderas facilitan las pruebas unitarias.


### Para practicar

::::{exercise}
:label: ej-c-bandera

¿Qué muestra este programa? ¿Y si `palabra` fuera `"zapato"`?

```{code-block} python
:linenos:
palabra = "programa"
tiene_z = False
i = 0
while i < len(palabra) and not tiene_z:
    if palabra[i] == "z":
        tiene_z = True
    i = i + 1
print(tiene_z, i)

```
<!-- {code-block} python -->

::::
<!-- {exercise} -->

::::{solution} ej-c-bandera
:class: dropdown

Con `"programa"` muestra `False 8`: recorre las 8 letras sin encontrar una `z` y
el lazo termina porque `i` llega a `len(palabra)`.

Con `"zapato"` muestra `True 1`: la `z` está en la posición 0. En esa vuelta la
bandera pasa a `True`, `i` pasa a `1` y la condición `not tiene_z` corta el lazo
sin mirar el resto.

::::
<!-- {solution} ej-c-bandera -->

---

(for-lazos)=
## Lazos definidos - `for`: Para Cada Elemento…

El lazo `for` se usa cuando querés hacer algo **con cada elemento** de una
secuencia (como un texto o un rango de números). Es como decir: ”**Para cada**
cosa en este grupo, hacé esto”.

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}

type: flowchart
steps:
  - "secuencia = 'Hola'"
  - while: "¿Hay más elementos?"
    do:
      - "caracter = siguiente elemento"
      - {io: "print(caracter)"}

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}

type: flowchart
steps:
  - "secuencia = 'Hola'"
  - while: "¿Hay más elementos?"
    do:
      - "caracter = siguiente elemento"
      - {io: "print(caracter)"}
style: blockly

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

En la pestaña de bloques, el lazo aparece como un `while` con la pregunta del
rombo. En Python, este recorrido se escribe directamente con `for caracter in
secuencia:`.

::::{tip} Analogía: Deletrear una Palabra

Imaginate que tenés que deletrear una palabra letra por letra:

``` python
palabra = "Hola"

for letra in palabra:
    print(f"Letra: {letra}")
```
<!-- python -->

**Salida:**
```
Letra: H
Letra: o
Letra: l
Letra: a
```

Python **automáticamente** toma cada caracter del texto, uno por uno, y ejecuta
el código para cada uno. ¡No necesitás {term}`contador` ni incremento manual!

::::
<!-- {tip} Analogía: Deletrear una Palabra -->

:::{note} Cláusula `else` en lazos `for`

Al igual que con los lazos `while`, los lazos `for` también pueden tener una
cláusula `else` que se ejecuta cuando el lazo termina normalmente (sin ser
interrumpido por un `break`).

:::
<!-- {note} Cláusula `else` en lazos `for` -->

---

### Diferencia: `while` vs `for`

La elección entre `while` y `for` depende de si conocés de antemano cuántas
veces necesitás repetir el código. El lazo `while` es ideal cuando la cantidad
de iteraciones depende de una condición dinámica, mientras que `for` es perfecto
para secuencias conocidas o rangos definidos.

:::::{grid} 1 1 2 2

::::{grid-item-card} {term}`while` (Mientras…)

% hijitus: no
``` python
# Usar cuando NO sabés
# cuántas veces repetir

contraseña = ""
while contraseña != "abc123":
    contraseña = input("Contraseña: ")
```
<!-- python -->

**Cuándo usarlo:**
- Login (hasta que acierte).
- Menús (hasta que salga).
- Validaciones.

::::
<!-- {grid-item-card} {term}`while` (Mientras…) -->

::::{grid-item-card} {term}`for` (Para cada…)

``` python
# Usar cuando SÍ sabés
# cuántas veces repetir

palabra = "Python"
for letra in palabra:
    print(letra)
```
<!-- python -->

**Cuándo usarlo:**
- Recorrer textos.
- Repetir N veces (con range).
- Procesar secuencias de datos.

::::
<!-- {grid-item-card} {term}`for` (Para cada…) -->

:::::
<!-- {grid} 1 1 2 2 -->

---

### Iterando sobre un Rango

La función {term}`range()` genera una secuencia de números que podemos usar en
lazos `for`. Es útil para repetir una acción un número específico de veces.

:::{code-cell} ipython3

# Contar del 0 al 4
for i in range(5):
    print(f"Número: {i}")

:::
<!-- {code-cell} ipython3 -->

**La función {term}`range()`** acepta tres argumentos: inicio (opcional), fin
(obligatorio, **exclusivo**) y paso (opcional).

:::{code-cell} ipython3

# range(stop) - desde 0 hasta stop-1
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# range(start, stop) - desde start hasta stop-1 (el 'stop' NO se incluye)
for i in range(2, 6):
    print(i)  # 2, 3, 4, 5

# range(start, stop, step) - con incremento personalizado
for i in range(0, 10, 2):
    print(i)  # 0, 2, 4, 6, 8

# Contando hacia atrás
for i in range(5, 0, -1):
    print(i)  # 5, 4, 3, 2, 1

:::
<!-- {code-cell} ipython3 -->

:::{dibu}
:label: fig-range-saltos
:caption: `range(start, stop, step)` genera valores discretos dando saltos de tamaño `step` sin incluir `stop`.
:align: center
- type: number_line
  variant: range
  start: 0
  stop: 10
  step: 2
  title: "range(0, 10, 2)"
- type: number_line
  variant: range
  start: 5
  stop: 0
  step: -1
  title: "range(5, 0, -1)"

:::
<!-- {dibu} -->

### Iterando sobre Strings

Las cadenas de texto también son secuencias y son el ejemplo perfecto para
empezar a iterar:

:::{code-cell} ipython3

mensaje = "Python es genial"

for letra in mensaje:
    print(letra, end="-")
# P-y-t-h-o-n- -e-s- -g-e-n-i-a-l-

:::
<!-- {code-cell} ipython3 -->

Por omisión, cada `print()` termina con un salto de línea. Con `end="-"` se le
indica que termine con un guion, así las letras quedan en el mismo renglón. Lo
mismo vale para cualquier otro texto: `end=""` no agrega nada y `end=" "` agrega
un espacio.

::::{important} Estilo Pythonic

Según la regla {ref}`0x0007h`, en Python es preferible iterar directamente sobre
elementos en lugar de usar índices:

:::{code-cell} ipython3

palabra = "Programar"

# ✗ Menos Pythonico (estilo C/Java antiguo)
for i in range(len(palabra)):
    print(palabra[i])

# ✓ Pythonico (elegante y directo)
for letra in palabra:
    print(letra)

:::
<!-- {code-cell} ipython3 -->

::::
<!-- {important} Estilo Pythonic -->

::::{note} Para profundizar: `enumerate()`, cuando necesitás los índices
:class: dropdown


A veces necesitamos tanto el elemento como su posición. `enumerate()` nos da
ambos, evitando contadores manuales.

:::{code-cell} ipython3

palabra = "Hola"

for indice, letra in enumerate(palabra):
    print(f"Posición {indice}: {letra}")

# Salida:
# Posición 0: H
# Posición 1: o
# Posición 2: l
# Posición 3: a

:::
<!-- {code-cell} ipython3 -->

**Empezar desde un número diferente (por ejemplo, para mostrarle al usuario una
numeración desde 1):** `enumerate()` acepta un segundo valor, que indica desde
qué número contar.

:::{code-cell} ipython3

palabra = "Python"

for indice, letra in enumerate(palabra, 1):
    print(f"Letra {indice}: {letra}")

:::
<!-- {code-cell} ipython3 -->

::::
<!-- {note} Para profundizar: `enumerate()`, cuando necesitás los índices -->

### Ejemplo: Tabla de Multiplicar

Este programa toma un número ingresado por el usuario y utiliza un lazo `for`
junto con `range()` para generar su tabla de multiplicar del 1 al 10. Es un
ejemplo clásico de cómo iterar una cantidad definida de veces para realizar
cálculos repetitivos.

% hijitus: entrada 7
```{code-block} python
:linenos:
"""Genera la tabla de multiplicar de un número."""

numero = int(input("Ingrese un número: "))

print(f"\nTabla de multiplicar del {numero}:")
print("-" * 30)

for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")

```
<!-- {code-block} python -->

### Ejemplo: Contar Vocales

Aquí vemos cómo recorrer una cadena de texto caracter por caracter. Usamos un
lazo `for` para examinar cada letra y un condicional `if` para verificar si es
una vocal, incrementando un contador si la condición se cumple.

Para saber si una letra es vocal usamos el operador `in`, que pregunta si un
texto aparece dentro de otro: `"e" in "aeiou"` vale `True` y `"x" in "aeiou"`
vale `False`.

:::{code-cell} ipython3

"""Cuenta las vocales en una frase."""

frase = "Aprender a programar es divertido"
vocales = "aeiouAEIOU"
contador_vocales = 0

for letra in frase:
    if letra in vocales:
        contador_vocales += 1

print(f"La frase tiene {contador_vocales} vocales.")

:::
<!-- {code-cell} ipython3 -->

### Para practicar

::::{exercise}
:label: ej-c-range

¿Qué números muestra cada lazo?

```{code-block} python
:linenos:
for i in range(4):
    print(i, end=" ")
print()
for i in range(2, 5):
    print(i, end=" ")
print()
for i in range(10, 0, -3):
    print(i, end=" ")
print()
for i in range(5, 5):
    print(i, end=" ")
print()

```
<!-- {code-block} python -->

::::
<!-- {exercise} -->

::::{solution} ej-c-range
:class: dropdown

``` text
0 1 2 3
2 3 4
10 7 4 1
```
<!-- text -->

El último renglón queda vacío: `range(5, 5)` no tiene ningún número, porque el
final no se incluye y el inicio ya es el final. El fin de un `range` nunca forma
parte de la secuencia.

::::
<!-- {solution} ej-c-range -->

::::{exercise}
:label: ej-c-while-a-for

Reescribí este lazo con `for`. ¿Por qué es mejor?

``` python
i = 1
while i <= 10:
    print(i * i)
    i = i + 1
```
<!-- python -->

::::
<!-- {exercise} -->

::::{solution} ej-c-while-a-for
:class: dropdown

``` python
for i in range(1, 11):
    print(i * i)
```
<!-- python -->

Se sabe de antemano cuántas vueltas hay (10), así que es un lazo definido. Con
`for` no hay que inicializar ni actualizar `i` a mano: no hay forma de olvidarse
la actualización y caer en un lazo infinito.

::::
<!-- {solution} ej-c-while-a-for -->

::::{exercise}
:label: ej-c-ordenar

Estas líneas cuentan cuántas `a` tiene una palabra, pero están desordenadas y
sin sangría. Ordenalas y agregá la sangría que haga falta. ¿Qué muestra el
programa?

```{code-block} text
:linenos:
print(cantidad)
cantidad = cantidad + 1
for letra in frase:
cantidad = 0
if letra == "a":
frase = "banana"

```
<!-- {code-block} text -->

::::
<!-- {exercise} -->

::::{solution} ej-c-ordenar
:class: dropdown

```{code-block} python
:linenos:
frase = "banana"
cantidad = 0
for letra in frase:
    if letra == "a":
        cantidad = cantidad + 1
print(cantidad)

```
<!-- {code-block} python -->

Muestra `3`. El `print` va **fuera** del lazo, sin sangría: si estuviera
adentro, mostraría el conteo parcial en cada vuelta.

::::
<!-- {solution} ej-c-ordenar -->

---

(while-vs-for)=
## `while` vs `for`: ¿Cuándo usar cada uno?

La decisión entre `while` y `for` es fundamental para escribir código claro.

### Usar `while` cuando:

1. **No conocés de antemano cuántas iteraciones necesitás.**
   
   Ejemplo: [patrón de validación de entrada](#while-compuesto), donde seguimos
   pidiendo datos hasta que el usuario ingrese algo válido.

2. **La condición de parada es compleja.**
   
   Cuando múltiples condiciones determinan si continuar.

3. **El lazo puede no ejecutarse ninguna vez.**
   
   Si la condición inicial es falsa, el bloque `while` se salta por completo.

### Usar `for` cuando:

1. **Iterás sobre una secuencia conocida.**
   Como una cadena de texto o un rango de números. Es la forma *pythonic*.

2. **Conocés exactamente cuántas iteraciones necesitás.**
   Usando `range()`.

3. **Necesitás procesar cada elemento de una colección.**

### Tabla Comparativa

| Aspecto | `while` | `for` |
|---------|---------|-------|
| **Iteraciones**| Número desconocido | Número conocido o secuencia |
| **Condición**| Puede ser compleja | Implícita (hasta terminar secuencia) |
| **Uso típico**| Validaciones, menús | Procesar textos, rangos |
| **Riesgo**| Lazo infinito si no hay cuidado | Menor riesgo |

---

(manipulacion-lazos)=
## Manipulación de lazos

Python proporciona instrucciones para alterar el flujo dentro de los lazos:
`break` y `continue`.

### La instrucción `break`

`break` **termina inmediatamente** el lazo, saltando a la primera instrucción
después del mismo.

:::{code-cell} ipython3

"""Búsqueda de un caracter usando break."""

texto = "Hola Mundo"
objetivo = "M"

for i in range(len(texto)):
    if texto[i] == objetivo:
        print(f"Encontrado en posición {i}")
        break  # Termina el lazo inmediatamente
    print(f"Revisando posición {i}: {texto[i]}")

:::
<!-- {code-cell} ipython3 -->

::::{note} Para profundizar: el `else` de los lazos
:class: dropdown

Un lazo `for` o `while` puede tener un `else`, que se ejecuta sólo si el lazo
**termina normalmente**, es decir, sin pasar por un `break`. Sirve, por ejemplo,
para avisar que una búsqueda no encontró nada:

% hijitus: no
```{code-block} python
:linenos:
for i in range(len(texto)):
    if texto[i] == objetivo:
        print(f"Encontrado en posición {i}")
        break
else:
    # Este bloque se ejecuta solo si NO se usó break
    print("No se encontró el caracter")

```
<!-- {code-block} python -->

Es poco común y confunde a quien no lo conoce. Lo mismo se puede hacer con una
{ref}`bandera <banderas-control>`.

::::
<!-- {note} Para profundizar: el `else` de los lazos -->

### La instrucción `continue`

`continue` **salta el resto de la iteración actual** y pasa a la siguiente
vuelta del lazo.

:::{code-cell} ipython3

"""Imprimir solo consonantes usando continue."""

frase = "Hola Mundo"
vocales = "aeiouAEIOU "  # Incluimos espacio para saltarlo también

print("Consonantes:", end=" ")
for letra in frase:
    if letra in vocales:
        continue  # Salta vocales y espacios
    
    # Solo procesa consonantes
    print(letra, end="")
# Salida: HlMnd

:::
<!-- {code-cell} ipython3 -->

### Comparación: `break` vs `continue`

:::{code-cell} ipython3

"""Demostración de break vs continue."""

print("Ejemplo con break (para en 3):")
for i in range(5):
    if i == 3:
        break  # Termina el lazo completamente
    print(f"Valor: {i}")

print("\nEjemplo con continue (salta el 3):")
for i in range(5):
    if i == 3:
        continue  # Salta solo esta iteración
    print(f"Valor: {i}")

:::
<!-- {code-cell} ipython3 -->

### `break` y `continue` en lazos anidados

:::{important}

Tanto `break` como `continue` **solo afectan al lazo más interno** donde se
encuentran. Para controlar lazos externos, necesitamos usar {ref}`banderas de control <banderas-control>`.

:::
<!-- {important} -->

#### `continue` en lazos anidados

`continue` salta únicamente la iteración actual del lazo más interno (`j`) y
pasa al siguiente valor de `j`, sin afectar al lazo externo (`i`).

:::{code-cell} ipython3

"""continue solo salta la iteración actual del lazo de j."""

for i in range(2):
    for j in range(3):
        if j == 0:
            continue
        print(i, j)
    print("Fin de fila")

:::
<!-- {code-cell} ipython3 -->

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}
:label: fig-continue-lazos-anidados
:caption: Con `j == 0`, `continue` pasa al siguiente valor de `j` sin ejecutar `print(i, j)`. El lazo interno sigue con `j = 1` y `j = 2`.
:alt: La flecha de continue vuelve a la toma del próximo j dentro del lazo interno.
:align: center
type: flowchart
steps:
  - for: 'i in range(2)'
    do:
      - for: 'j in range(3)'
        do:
          - if: 'j == 0'
            then:
              - continue: true
          - io: 'print(i, j)'
      - io: 'print("Fin de fila")'

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}

type: flowchart
steps:
  - for: 'i in range(2)'
    do:
      - for: 'j in range(3)'
        do:
          - if: 'j == 0'
            then:
              - continue: true
          - io: 'print(i, j)'
      - io: 'print("Fin de fila")'
style: blockly

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

En los bloques no hay flecha para `continue`: salta a la siguiente iteración del
lazo que lo contiene más de cerca.
<!-- {dibu} fig-continue-lazos-anidados -->

#### `break` en lazos anidados

`break` termina únicamente el lazo más interno (`j`). La ejecución sigue en
`print("Fin de fila")` y el lazo externo (`i`) continúa con su siguiente
iteración.

:::{code-cell} ipython3

"""break solo termina el lazo de j; el lazo de i sigue."""

for i in range(2):
    for j in range(3):
        if j == 2:
            break
        print(i, j)
    print("Fin de fila")

:::
<!-- {code-cell} ipython3 -->

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}
:label: fig-break-lazos-anidados
:caption: Con `j == 2`, `break` corta el lazo de `j`, lleva a `print("Fin de fila")` y el lazo de `i` sigue.
:alt: La flecha de break sale del lazo interno y llega a print("Fin de fila"), manteniendo activo el lazo externo.
:align: center
type: flowchart
steps:
  - for: 'i in range(2)'
    do:
      - for: 'j in range(3)'
        do:
          - if: 'j == 2'
            then:
              - break: true
          - io: 'print(i, j)'
      - io: 'print("Fin de fila")'

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}

type: flowchart
steps:
  - for: 'i in range(2)'
    do:
      - for: 'j in range(3)'
        do:
          - if: 'j == 2'
            then:
              - break: true
          - io: 'print(i, j)'
      - io: 'print("Fin de fila")'
style: blockly

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

En los bloques no hay flecha para `break`: sale del lazo que lo contiene más de
cerca.
<!-- {dibu} fig-break-lazos-anidados -->

Para terminar ambos lazos, usamos una {term}`bandera`:

:::{code-cell} ipython3

"""Terminar lazos anidados con bandera."""

terminar = False

for i in range(3):
    print(f"Lazo externo: i = {i}")
    for j in range(3):
        if i == 1 and j == 1:
            terminar = True
            break  # Termina lazo interno
        print(f"  Lazo interno: j = {j}")
    
    if terminar:
        break  # Termina lazo externo

print("Terminado")

:::
<!-- {code-cell} ipython3 -->

### ¿Cuándo usar `break` y `continue`?

:::{tip} Preferencia por claridad

Según la regla {ref}`0x0006h`, es preferible usar {ref}`banderas de control <banderas-control>` en lugar de `break` y `continue` cuando el flujo es
complejo, porque hace el código más fácil de entender y mantener.

:::
<!-- {tip} Preferencia por claridad -->

**Casos apropiados para `break`:**
- Búsquedas simples donde querés terminar al encontrar algo.
- Validación de entrada donde querés salir tras validar.

**Casos apropiados para `continue`:**
- Filtrar elementos (“saltar basura”) sin anidar condiciones excesivamente.

**Preferir banderas cuando:**
- El lazo tiene múltiples condiciones de salida.
- Necesitás controlar lazos anidados.
- La lógica es compleja y requiere claridad.

### Para practicar

::::{exercise}
:label: ej-c-break-continue

¿Qué muestra este programa?

```{code-block} python
:linenos:
for i in range(1, 8):
    if i % 3 == 0:
        continue
    if i == 7:
        break
    print(i, end=" ")

```
<!-- {code-block} python -->

::::
<!-- {exercise} -->

::::{solution} ej-c-break-continue
:class: dropdown

``` text
1 2 4 5
```
<!-- text -->

El 3 y el 6 se saltean por el `continue`, que pasa a la vuelta siguiente sin
llegar al `print`. Con el 7, el `break` corta el lazo antes de mostrarlo.

::::
<!-- {solution} ej-c-break-continue -->

(lazos-anidados)=
## Lazos Anidados

Podés colocar lazos dentro de otros lazos. Cada {term}`iteración` del lazo
externo ejecuta completamente el lazo interno.

### Ejemplo: Tabla de Multiplicar Completa

Al anidar dos lazos `for`, podemos generar una tabla de multiplicar completa. El
lazo externo controla qué número estamos multiplicando (del 1 al 5), mientras
que el interno genera los multiplicadores (del 1 al 10) para cada uno de esos
números.

:::{code-cell} ipython3

"""Genera tablas de multiplicar del 1 al 5."""

for numero in range(1, 6):
    print(f"\nTabla del {numero}:")
    for multiplicador in range(1, 11):
        resultado = numero * multiplicador
        print(f"{numero} x {multiplicador} = {resultado}")

:::
<!-- {code-cell} ipython3 -->

### Ejemplo: Patrón de Asteriscos

Los lazos anidados son ideales para trabajar con coordenadas o estructuras
visuales 2D. En este caso, el lazo externo maneja las filas y el interno
controla cuántos asteriscos se imprimen en cada fila, creando un patrón
triangular.

:::{code-cell} ipython3

"""Imprime un triángulo de asteriscos."""

altura = 5

for fila in range(1, altura + 1):
    for columna in range(fila):
        print("*", end="")
    print()  # Nueva línea

:::
<!-- {code-cell} ipython3 -->

### Ejemplo: Validación de Múltiples Credenciales

Este ejemplo combina lazos anidados con banderas para un control de flujo
robusto.

% hijitus: no
:::{code-cell} ipython3

"""Verificar usuario y contraseña con múltiples intentos permitidos."""

# Credenciales correctas (simuladas)
usuario_valido = "admin"
password_valida = "python123"

# Configuración
max_intentos_usuario = 3
max_intentos_password = 3
acceso_concedido = False

print("=== SISTEMA DE ACCESO ===")

# Lazo externo: intentos de usuario
for intento_usuario in range(1, max_intentos_usuario + 1):
    print(f"\n[Intento de usuario {intento_usuario}/{max_intentos_usuario}]")
    usuario = input("Usuario: ")
    
    if usuario == usuario_valido:
        print("✓ Usuario correcto")
        
        # Lazo interno: intentos de contraseña
        for intento_password in range(1, max_intentos_password + 1):
            print(f"[Intento de contraseña
            {intento_password}/{max_intentos_password}]")
            password = input("Contraseña: ")
            
            if password == password_valida:
                print("\n✓ ACCESO CONCEDIDO")
                acceso_concedido = True
                break  # Salir del lazo de contraseñas
            else:
                print("✗ Contraseña incorrecta")
        
        # Si encontró la contraseña, salir del lazo de usuarios también
        if acceso_concedido:
            break
        else:
            print("\n✗ Contraseña bloqueada")
            break
    else:
        print("✗ Usuario incorrecto")

if not acceso_concedido:
    print("\n✗ ACCESO DENEGADO - Cuenta bloqueada")

:::
<!-- {code-cell} ipython3 -->

:::{warning} Cuidado con la complejidad

Los lazos anidados multiplican las iteraciones:
- Lazo externo: 100 iteraciones
- Lazo interno: 100 iteraciones
- Total: 100 × 100 = 10,000 iteraciones

Usalos con precaución.

:::
<!-- {warning} Cuidado con la complejidad -->

### Para practicar

::::{exercise}
:label: ej-c-anidados

¿Qué dibuja este programa? Después modificalo para que el triángulo quede al
revés: primero 3 asteriscos, después 2 y después 1.

``` python
for fila in range(1, 4):
    for columna in range(fila):
        print("*", end="")
    print()
```
<!-- python -->

::::
<!-- {exercise} -->

::::{solution} ej-c-anidados
:class: dropdown

``` text
*
**
***
```
<!-- text -->

En cada fila, el lazo de adentro da `fila` vueltas, y el `print()` vacío termina
el renglón. Para invertirlo, alcanza con recorrer las filas al revés:

``` python
for fila in range(3, 0, -1):
    for columna in range(fila):
        print("*", end="")
    print()
```
<!-- python -->

::::
<!-- {solution} ej-c-anidados -->

---

(errores-comunes-lazos)=
## Errores Comunes

Cuando un error tiene mensaje, empezá por su última línea: dice qué tipo de
error es y por qué. Si no recordás cómo se lee, está en {ref}`leer-errores`. Los
errores de lógica no dan mensaje: se encuentran probando con casos cuyo
resultado conocés.

### 1. Lazo infinito

En los lazos `while`, es crucial asegurarse de que la condición eventualmente se
vuelva falsa. Si olvidás actualizar la variable que controla el lazo (como un
contador), el programa se quedará “colgado” ejecutando el mismo código
eternamente.

% hijitus: no
```{code-block} python
:linenos:
# ✗ Lazo infinito
contador = 0
while contador < 10:
    print(contador)
    # Olvidamos incrementar contador

# ✓ Correcto
contador = 0
while contador < 10:
    print(contador)
    contador = contador + 1

```
<!-- {code-block} python -->

### 2. Modificar la variable de control dentro del lazo `for`

Intentar cambiar manualmente el valor de la variable iteradora (la `i` en `for i
in...`) dentro del lazo suele ser mala idea en Python. El lazo `for` reasigna la
variable automáticamente en cada vuelta, por lo que tus cambios manuales se
perderán o crearán confusión.

% hijitus: no
:::{code-cell} ipython3

# ✗ Confuso y propenso a errores
for i in range(5):
    print(i)
    i = 10  # Esto NO afecta la siguiente iteración del for en Python como
    esperás
            # En la siguiente vuelta, i tomará el siguiente valor del range

# ✓ Correcto: Dejar que el for controle la variable o usar while si necesitás control manual
i = 0
while i < 5:
    print(i)
    if condicion_especial:
        i = 10  # Acá sí afectás el flujo
    i += 1

:::
<!-- {code-cell} ipython3 -->
### 3. Dejar afuera del lazo una instrucción que va adentro

La indentación decide qué instrucciones se repiten. Una línea sin sangría ya no
es parte del lazo: se ejecuta una sola vez, cuando el lazo termina. Si esa línea
era la que actualizaba la condición, el lazo no termina nunca.

% hijitus: no
```{code-block} python
:linenos:
# ✗ El incremento quedó afuera del lazo: lazo infinito
contador = 1
while contador <= 5:
    print(contador)
contador = contador + 1

# ✓ El incremento es parte del bloque que se repite
contador = 1
while contador <= 5:
    print(contador)
    contador = contador + 1

```
<!-- {code-block} python -->

---

(buenas-practicas-lazos)=
## Buenas Prácticas

### 1. Nombres Descriptivos para Banderas

Las variables booleanas (banderas) deben tener nombres que indiquen claramente
qué estado representan, usualmente como una afirmación (ej. `es_valido`,
`tiene_acceso`). Evitá nombres genéricos como `flag` o letras sueltas.

:::{code-cell} ipython3

# ✗ Poco claro
flag = True
x = False

# ✓ Descriptivo
usuario_autenticado = True
datos_validos = False

:::
<!-- {code-cell} ipython3 -->

### 2. Elegir el Lazo Adecuado

Usá `for` cuando sabés qué vas a recorrer (una cadena, un rango) y `while`
cuando la cantidad de vueltas depende de algo que ocurre adentro del lazo, como
lo que ingresa el usuario. La comparación completa está en {ref}`while-vs-for`.

---

## Ejercicios

Del [banco de enunciados](https://ingcom-unrn.github.io/enunciados-python/):

1. [Los ejercicios del capítulo
   3](https://ingcom-unrn.github.io/enunciados-python/guias/capitulo-3.html),
   para resolver en [hijitus](https://ingcom-unrn.github.io/hijitus/).
2. Las guías que acompañan todo el curso. Están ordenadas de menor a mayor: hacé
   las que usan lo visto hasta este capítulo.
   - [Pruebas de escritorio en
     Python](https://ingcom-unrn.github.io/enunciados-python/guias/escritorio-python.html):
     seguir un programa con una tabla, sin la computadora.
   - [Parsons en
     Python](https://ingcom-unrn.github.io/enunciados-python/guias/parsons-python.html):
     ordenar e indentar líneas mezcladas.
   -
     [Depuración](https://ingcom-unrn.github.io/enunciados-python/guias/depuracion.html):
     encontrar errores con el depurador de hijitus.

:::{tip} Con IA

Si usás IA para practicar, diseñá vos el algoritmo: qué se repite, cuándo
termina y qué se acumula son justamente lo que estás aprendiendo. En el
{ref}`Apéndice Z <uso-ia-control-flujo>` hay ejemplos de pedidos útiles para
este capítulo, y la guía [Uso responsable de la
IA](https://ingcom-unrn.github.io/enunciados-python/guias/uso-ia.html) tiene
ejercicios para practicarlo.

:::
<!-- {tip} Con IA -->

---

## Resumen

:::{mermaid}

mindmap
  root((Lazos))
    while
      Mientras la condición sea True
      Puede no ejecutarse nunca
      Para validaciones
    for
      Para cada elemento
      Sobre cadenas y range
      No necesita contador
    Control
      break
        Sale del lazo
      continue
        Salta esta vuelta
    Patrones
      Acumulador
      Contador
      Máximo
      Bandera
      Validación

:::
<!-- {mermaid} -->

:::::{grid} 1 1 2 2

::::{grid-item-card} Lazo `while`

Repite mientras una condición sea verdadera. Ideal cuando no sabés cuántas veces
repetir.
% hijitus: no
``` python
while contador < 10:
    contador += 1
```
<!-- python -->

::::
<!-- {grid-item-card} Lazo `while` -->

::::{grid-item-card} Lazo `for`

Repite para cada elemento de una secuencia o rango. Ideal cuando sabés cuántas
veces repetir.
``` python
for i in range(5):
    print(i)
```
<!-- python -->

::::
<!-- {grid-item-card} Lazo `for` -->

::::{grid-item-card} Control

Herramientas para modificar el flujo normal.
% hijitus: no
``` python
break     # Salir
continue  # Saltar
```
<!-- python -->

::::
<!-- {grid-item-card} Control -->

:::::
<!-- {grid} 1 1 2 2 -->

| Concepto | Cuándo usarlo | Ejemplo |
|:--|:--|:--|
| **while** | No sabés cuántas vueltas | Validar una entrada, un menú |
| **for** | Sabés qué recorrer | Cada letra de una cadena, `range(10)` |
| **{term}`break`** | Salir ya | Encontraste lo que buscabas |
| **{term}`continue`** | Saltar esta vuelta | Ignorar un elemento |

:::{tip} Checklist de lo aprendido

Marcá lo que ya dominás:

- [ ] Escribir lazos `while` para repeticiones indefinidas.
- [ ] Escribir lazos `for` para recorrer cadenas y rangos.
- [ ] Utilizar `range()` para generar secuencias numéricas.
- [ ] Controlar lazos con banderas, `break` y `continue`.
- [ ] Escribir los patrones acumulador, contador, máximo, bandera y validación.
- [ ] Evitar lazos infinitos.

:::
<!-- {tip} Checklist de lo aprendido -->

### ¿Qué sigue?

En el {ref}`capítulo 4 <estructuras-datos>` vas a guardar muchos datos en una
sola variable, con las **listas**, y a recorrerlos con los lazos de este
capítulo.

:::{mermaid}

graph LR
    A[Capítulo 3<br/>Lazos] --> B[Capítulo 4<br/>Listas]
    B --> C[Capítulo 5<br/>Funciones]
    C --> D[Capítulo 6<br/>Resolver problemas]

    style A fill:#c8e6c9,stroke:#2e7d32,stroke-width:3px
    style B fill:#fff9c4,stroke:#f57f17
    style C fill:#e1f5fe,stroke:#0277bd
    style D fill:#f3e5f5,stroke:#7b1fa2

:::
<!-- {mermaid} -->

:::{important} Practicá, practicá, practicá

**La programación NO se aprende leyendo, se aprende HACIENDO.**

No pases al siguiente capítulo hasta que puedas:
1. Resolver **todos** los ejercicios sin mirar las soluciones.
2. Explicarle a alguien más cómo funciona un lazo `while`.
3. Escribir un programa que valide lo que ingresa el usuario.

**Recordá:** Los mejores programadores del mundo no llegaron ahí por ser genios,
sino por **practicar constantemente**. Cada error que cometas hoy es una lección
que no olvidarás mañana.

¡Vamos Manaos!

:::
<!-- {important} Practicá, practicá, practicá -->

---

(glosario-lazos)=
## Glosario

:::{glossary}

Lazo
: Estructura que repite un bloque de código múltiples veces. Los dos tipos principales son **while** y **for**. También conocido como **loop** o **lazo**.

Bucle
: También llamado lazo o ciclo. Estructura que permite repetir un bloque de código múltiples veces.

while
: Tipo de {term}`lazo` que repite código mientras una condición sea `True`. Se evalúa la condición antes de cada iteración. Si la condición nunca se vuelve `False`, resulta en un {term}`lazo infinito`.

for
: Tipo de {term}`lazo` que itera sobre una secuencia (lista, string, {term}`range()`, etc.). Ejecuta el bloque una vez por cada elemento. No necesita contador manual como {term}`while`.

range()
: Función que genera una secuencia de números. Formas: `range(n)` (0 a n-1), `range(inicio, fin)` (inicio a fin-1), `range(inicio, fin, paso)` (con incremento personalizado).

Iteración
: Una ejecución del bloque de código dentro de un {term}`lazo`. "Primera iteración" es la primera vez, "segunda iteración" es la segunda, etc.

Iterador
: Objeto que permite recorrer una secuencia de elementos uno por uno.

Variable de control
: Variable que controla cuándo termina un {term}`lazo`. En `while`, se actualiza manualmente. En `for`, se actualiza automáticamente con cada elemento de la secuencia.

Lazo infinito
: {term}`Lazo<lazo>` que nunca termina porque su condición siempre es `True`. Error común al olvidar actualizar la {term}`variable de control` en un {term}`while`.

Acumulador
: Patrón donde una variable suma valores en cada {term}`iteración` de un lazo. Se inicializa en 0 antes del lazo: `suma = 0`, luego se actualiza: `suma = suma + valor`.

Contador
: Patrón donde una variable cuenta cuántas veces ocurre algo en un lazo. Se inicializa en 0: `contador = 0`, luego se incrementa: `contador = contador + 1` o `contador += 1`.

Bandera
: Variable booleana usada para controlar el flujo de un programa. Se inicializa (ej: `encontrado = False`) y se cambia cuando ocurre un evento (ej: `encontrado = True`). Se puede utilizar para substituir {term}`break` y {term}`continue`.

break
: Palabra clave que **sale inmediatamente** de un lazo, sin importar la condición. Útil para terminar un lazo cuando se encuentra lo que se busca.

continue
: Palabra clave que **salta** el resto de la iteración actual y pasa a la siguiente. No sale del lazo, solo ignora el código restante de esa iteración.

pass
: Palabra clave que no hace nada. Se usa como marcador de posición en bloques vacíos que serán completados después. Sintaxis válida que Python acepta sin error.

else en lazos
: Cláusula opcional en {term}`lazos<lazo>` que se ejecuta solo si el lazo termina **normalmente** (sin {term}`break`). Si se usa `break`, el `else` no se ejecuta.

Lazo anidado
: {term}`Lazo` dentro de otro lazo. El lazo interno se ejecuta completamente por cada iteración del lazo externo. Útil para procesar estructuras bidimensionales.

:::
<!-- {glossary} -->

% deckard export apunte: inicio (generado: no editar a mano)
:::{seealso} Ejercicios para practicar

- **[El lazo
  while](https://ingcom-unrn.github.io/enunciados-python/consignas/while/tema-while.html)**:
  15 ejercicios en el banco de enunciados.
  - [Error en bucle
    infinito](https://ingcom-unrn.github.io/enunciados-python/consignas/while/depurar-error-en-bucle-infinito.html)
    · B3 · ~10 min
  - [Contar del 1 al
    N](https://ingcom-unrn.github.io/enunciados-python/consignas/while/contar-hasta-n.html)
    · B3 · ~15 min
  -
    [Acumulador](https://ingcom-unrn.github.io/enunciados-python/consignas/while/escritorio-acumulador.html)
    · B3 · ~10 min
  - [Contar del 1 al
    5](https://ingcom-unrn.github.io/enunciados-python/consignas/while/parsons-contar-del-1-al-5.html)
    · B3 · ~10 min
  - [Contar
    dígitos](https://ingcom-unrn.github.io/enunciados-python/consignas/while/parsons-contar-digitos.html)
    · B3 · ~10 min
- **[El lazo
  for](https://ingcom-unrn.github.io/enunciados-python/consignas/for/tema-for.html)**:
  5 ejercicios en el banco de enunciados.
  - [Lazo for con
    range](https://ingcom-unrn.github.io/enunciados-python/consignas/for/escritorio-lazo-for-con-range.html)
    · B3 · ~10 min
  - [Contar pares hasta
    n](https://ingcom-unrn.github.io/enunciados-python/consignas/for/parsons-contar-pares-hasta-n.html)
    · B3 · ~10 min
  - [Encontrar el
    mayor](https://ingcom-unrn.github.io/enunciados-python/consignas/for/parsons-encontrar-el-mayor.html)
    · B3 · ~10 min
  - [Sumar pares e
    impares](https://ingcom-unrn.github.io/enunciados-python/consignas/for/parsons-sumar-pares-e-impares.html)
    · B3 · ~10 min
  - [Tabla de
    multiplicar](https://ingcom-unrn.github.io/enunciados-python/consignas/for/parsons-tabla-de-multiplicar.html)
    · B3 · ~10 min

Desde la página de cada ejercicio, «▶ Abrir en hijitus» lo abre en
[hijitus](https://ingcom-unrn.github.io/hijitus/), el entorno del curso:
ahí lo resolvés en texto o con bloques, y lo ejecutás y depurás paso a paso.

:::
<!-- {seealso} Ejercicios para practicar -->
% deckard export apunte: fin
