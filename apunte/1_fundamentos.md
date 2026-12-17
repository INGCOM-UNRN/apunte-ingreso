---
title: Fundamentos de Programación en Python
short_title: Fundamentos
subtitle: Introducción a la programación, variables, tipos de datos y operadores.
---

(fundamentos)=
# Fundamentos de Programación en Python

:::{note} En este capítulo

**Vas a poder:**
- Escribir y ejecutar programas en hijitus, y leer sus mensajes de error.
- Guardar datos en variables y elegir su tipo: `int`, `float`, `str` o `bool`.
- Hacer cálculos y comparaciones con operadores.
- Pedir datos con `input()`, convertirlos y mostrar resultados con `print()`.

**Antes de empezar:** el {ref}`capítulo 0 <primeros-pasos-algoritmos>` y tener a
mano hijitus (ver el {ref}`Apéndice A <hijitus>`).

**Tiempo estimado:** 4 a 6 horas.

:::
<!-- {note} En este capítulo -->

::::{tip} Mapa del capítulo
:class: dropdown

:::{mermaid}

graph TD
    A[Introducción] --> B[Variables]
    B --> C[Tipos de Datos]
    C --> D[Operadores]
    D --> E[Entrada/Salida]
    E --> F[Conversión de Tipos]
    F --> G[Errores Comunes]
    G --> H[Ejercicios]

    style A fill:#e3f2fd
    style B fill:#e3f2fd
    style C fill:#e3f2fd
    style D fill:#e3f2fd
    style E fill:#e3f2fd
    style F fill:#e3f2fd
    style G fill:#fff3e0
    style H fill:#c8e6c9

:::
<!-- {mermaid} -->

::::
<!-- {tip} Mapa del capítulo -->

## Introducción y Motivación

### ¿Qué es programar? 

Imaginate que tenés un robot muy obediente, pero que solo entiende instrucciones
muy precisas. No podés decirle "hacé la tarea", sino que tenés que explicarle
paso por paso: "tomá el lápiz", "abrí el cuaderno en la página 5", "escribí tu
nombre", etc. **Programar es exactamente eso: dar instrucciones muy detalladas y
precisas a una computadora para que resuelva problemas.**

La computadora es como ese robot: increíblemente rápida y precisa, pero necesita
que le expliques **exactamente** qué hacer. A través de este capítulo, vas a
aprender el "lenguaje" para comunicarte con ella.

### ¿Por qué Python?

Python es como el español de los lenguajes de programación: es claro, fácil de
leer y lo entiende mucha gente (o mejor dicho, muchas computadoras). Compará
estos dos ejemplos:

:::::{grid} 1 1 2 2

::::{grid-item-card} Otros lenguajes (más complicados)

``` java
public class HelloWorld {
    public static void main(String[] args) {
        System.out.println("¡Hola Mundo!");
    }
}
```
<!-- java -->

::::
<!-- {grid-item-card} Otros lenguajes (más complicados) -->

::::{grid-item-card} Python (¡simple!)

% chequeo: omitir
``` python
print("¡Hola Mundo!")
```
<!-- python -->

::::
<!-- {grid-item-card} Python (¡simple!) -->

:::::
<!-- {grid} 1 1 2 2 -->

¿Ves la diferencia? Python te permite concentrarte en **qué** querés hacer, no
en detalles técnicos complicados.

::::{important} ¿Por qué estos conceptos son importantes?

Los fundamentos que vas a aprender en este capítulo son **universales** en
programación. Son como aprender a sumar, restar y multiplicar: una vez que los
sabés, podés aplicarlos en cualquier contexto. Lo mismo pasa con variables,
{term}`tipos de datos <Tipo de dato>` y operadores: los vas a usar en
**cualquier** lenguaje de programación que aprendas en el futuro.

:::{mermaid}

graph LR
    A[Fundamentos<br/>Python] --> B[JavaScript]
    A --> C[Java]
    A --> D[C++]
    A --> E[Cualquier<br/>lenguaje]

    style A fill:#e3f2fd,stroke:#1976d2,stroke-width:3px
    style B fill:#fff3e0,stroke:#f57c00
    style C fill:#fff3e0,stroke:#f57c00
    style D fill:#fff3e0,stroke:#f57c00
    style E fill:#fff3e0,stroke:#f57c00

:::
<!-- {mermaid} -->

::::
<!-- {important} ¿Por qué estos conceptos son importantes? -->

---

(primer-programa)=
## Tu Primer Programa

(donde-escribir)=
### Dónde se escribe y se ejecuta el código

Un programa en Python es un texto. Para que haga algo, hacen falta dos cosas: un
lugar donde escribirlo y un **intérprete**, el programa que lee ese texto y
ejecuta las instrucciones. En el curso, las dos cosas las da
[hijitus](https://ingcom-unrn.github.io/hijitus/), un entorno que funciona en el
navegador y no necesita instalar nada.

Al abrirlo vas a ver dos zonas:

- **El editor**, donde escribís el programa. Lo que escribís ahí no se ejecuta
  hasta que lo pedís.
- **La terminal**, donde aparece lo que el programa muestra y donde escribís lo
  que el programa te pide.

Para ejecutar, usá el botón **Ejecutar** o la tecla `F5`. La guía completa, con
la vista de bloques, la ejecución paso a paso y los atajos de teclado, está en
el {ref}`Apéndice A <hijitus>`.

### El legendario "Hola Mundo"

Desde 1972, **todos** los programadores del mundo empiezan con el mismo
programa: mostrar "Hola Mundo" en la pantalla. Es una tradición que conecta a
millones de personas que aprenden a programar. ¡Ahora te toca a vos!

:::{code-cell} ipython3

print("¡Hola Mundo!")

:::
<!-- {code-cell} ipython3 -->

:::{tip} ¡Felicitaciones!

Si ejecutaste ese código y viste `"¡Hola Mundo!"` en la pantalla, **ya sos un
programador**. No importa si no entendés todo todavía: acabás de darle una
instrucción a la computadora, que ejecutó, y eso, es programar.

:::
<!-- {tip} ¡Felicitaciones! -->

### Anatomía de tu primer programa 

Diseccionemos ese programa línea por línea:

:::::{grid} 1 1 2 2

::::{grid-item}

``` python
print("¡Hola Mundo!")
```
<!-- python -->

::::
<!-- {grid-item} -->

::::{grid-item}

:::{mermaid}

graph LR
    A["print("] --> B["'¡Hola Mundo!'"]
    B --> C[")"]

    style A fill:#e3f2fd
    style B fill:#fff3e0
    style C fill:#c8e6c9

:::
<!-- {mermaid} -->

::::
<!-- {grid-item} -->

:::::
<!-- {grid} 1 1 2 2 -->

- **`print`** es una **función** (un comando que hace algo).
- **`(...)`** los paréntesis indican que es una función.
- **`"¡Hola Mundo!"`** es el texto (string) que queremos mostrar.

:::{note} Nota sobre las comillas

El texto **siempre** va entre comillas (`"..."` o `'...'`). Sin comillas, Python
pensaría que es el nombre de una {term}`variable`.

% hijitus: no
``` python
print("Hola")  # ✓ Correcto: muestra "Hola"
print(Hola)    # ✗ Error: busca una variable llamada "Hola"
```
<!-- python -->

:::
<!-- {note} Nota sobre las comillas -->

La función {term}`print()` muestra texto en la pantalla. El texto entre comillas
se llama **cadena de texto** o **string**.

**¡Probalo vos mismo!** Escribí el saludo en el editor de hijitus, ejecutalo con
`F5` y mirá el resultado en la terminal. Después cambiá el mensaje y volvé a
ejecutarlo.

(ejecucion-secuencial)=
### Qué pasa al ejecutar: una línea por vez

Un programa puede tener muchas líneas. Python las ejecuta **en orden, de arriba
hacia abajo, una por vez**: no empieza una instrucción hasta terminar la
anterior.

:::{code-cell} ipython3

print("Uno")
print("Dos")
print("Tres")

:::
<!-- {code-cell} ipython3 -->

Si cambiás el orden de las líneas, cambia el orden de lo que aparece en la
terminal. Parece obvio, pero es la idea que sostiene todo lo demás: para saber
qué hace un programa, hay que recorrerlo línea por línea, igual que en la
{ref}`prueba de escritorio <pruebas-escritorio>` del capítulo 0.

:::{tip} Verlo en cámara lenta

hijitus puede ejecutar un programa **paso a paso**: con `F10` avanza una línea
por vez y resalta la que está por ejecutar. Es la misma prueba de escritorio,
pero hecha por la computadora. Probalo con el programa de arriba.

:::
<!-- {tip} Verlo en cámara lenta -->

(leer-errores)=
### Cuando algo sale mal: leer un mensaje de error

Tarde o temprano, Python no va a entender algo de lo que escribiste. En lugar de
adivinar, se detiene y muestra un **mensaje de error**. Asusta un poco al
principio, pero es la mejor ayuda que vas a tener: dice **qué** salió mal y
**dónde**.

Probá este programa, que tiene un error en la tercera línea:

% hijitus: no
``` python
print("Uno")
print("Dos")
print(Tres)
print("Cuatro")
```
<!-- python -->

```{code-block} text
:linenos:
Uno
Dos
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(Tres)
          ^^^^
NameError: name 'Tres' is not defined

```
<!-- {code-block} text -->

Un mensaje de error se lee **de abajo hacia arriba**:

1. **La última línea es la más importante.** Tiene el **tipo** de error
   (`NameError`) y una explicación (`name 'Tres' is not defined`: «el nombre
   `Tres` no está definido»).
2. **Arriba está el lugar:** el archivo y el número de línea (`line 3`), la
   línea en cuestión y, con `^^^^`, la parte exacta que falló. El nombre del
   archivo depende del entorno; lo que importa es el número de línea.
3. **`Traceback (most recent call last)`** es sólo el encabezado: avisa que lo
   que sigue es un error.

Fijate también en lo que **sí** apareció: `Uno` y `Dos`. Python ejecutó las
líneas 1 y 2, se detuvo en la 3 y nunca llegó a la 4. El error no borra lo que
ya pasó, pero corta todo lo que sigue.

:::{note} En hijitus

hijitus muestra primero una explicación en castellano y, debajo, el mensaje
original de Python. Conviene leer los dos: el original es el que vas a encontrar
en cualquier otro entorno y en las búsquedas en internet.

:::
<!-- {note} En hijitus -->

Estos son tres errores que casi todos cometen en la primera hora:

**1. Olvidar las comillas.**

% hijitus: no
``` python
print(Hola)
```
<!-- python -->

``` text
NameError: name 'Hola' is not defined
```
<!-- text -->

Sin comillas, `Hola` no es un texto sino un **nombre**, y Python busca algo
llamado así. Como no existe, se queja. Solución: `print("Hola")`.

**2. Escribir mal el nombre de la función.**

% hijitus: no
``` python
Print("Hola")
```
<!-- python -->

``` text
NameError: name 'Print' is not defined. Did you mean: 'print'?
```
<!-- text -->

Python distingue **mayúsculas de minúsculas**: `Print` y `print` son nombres
distintos. Muchas veces el mismo mensaje sugiere la corrección (`Did you mean:
'print'?`, «¿quisiste decir `print`?»).

**3. No cerrar un paréntesis o una comilla.**

% chequeo: omitir
% hijitus: no
``` python
print("Hola"
```
<!-- python -->

``` text
SyntaxError: '(' was never closed
```
<!-- text -->

Un `SyntaxError` es distinto de los anteriores: el texto ni siquiera es Python
válido, así que **no se ejecuta ninguna línea**, ni siquiera las que estaban
bien. Si olvidás la comilla de cierre (`print("Hola)`), el mensaje es
`SyntaxError: unterminated string literal`: «texto sin terminar».

:::{important} Para corregir un error

1. Leé la **última línea**: qué tipo de error es.
2. Buscá el **número de línea** y andá a esa línea.
3. Mirá la parte marcada con `^`. Si no ves nada raro, revisá también la línea
   anterior: un paréntesis sin cerrar suele delatarse una línea más abajo.
4. Corregí **un error por vez** y volvé a ejecutar.

:::
<!-- {important} Para corregir un error -->

Más adelante, en {ref}`Errores Comunes <errores-comunes>`, hay otros errores
típicos, ya con variables y operaciones.

### Para practicar

::::{exercise}
:label: ej-f-dos-errores

Sin ejecutarlos, decidí qué muestra cada programa. Después comprobalo en
hijitus.

**Programa A**

% hijitus: no
``` python
print("A")
print(B)
print("C")
```
<!-- python -->

**Programa B**

% chequeo: omitir
% hijitus: no
``` python
print("A")
print("B"
print("C")
```
<!-- python -->

::::
<!-- {exercise} -->

::::{solution} ej-f-dos-errores
:class: dropdown

**Programa A:** muestra `A` y después el error `NameError: name 'B' is not
defined` en la línea 2. La línea 1 se ejecutó; la 3, nunca.

**Programa B:** no muestra nada más que el error, `SyntaxError: '(' was never
closed`, en la línea 2. Con un `SyntaxError`, Python no ejecuta **ninguna**
línea, ni siquiera la primera, que estaba bien.

La diferencia está explicada en {ref}`leer-errores`.

::::
<!-- {solution} ej-f-dos-errores -->

::::{exercise}
:label: ej-f-tres-errores

Este programa tiene tres errores, uno por línea. Encontralos, corregilos y anotá
qué mensaje da Python para cada uno.

% chequeo: omitir
% hijitus: no
``` python
Print("Bienvenida")
print("Hola, mundo)
print(Chau)
```
<!-- python -->

::::
<!-- {exercise} -->

::::{solution} ej-f-tres-errores
:class: dropdown

``` python
print("Bienvenida")   # NameError: name 'Print' is not defined. Did you mean: 'print'?
print("Hola, mundo")  # SyntaxError: unterminated string literal
print("Chau")         # NameError: name 'Chau' is not defined
```
<!-- python -->

Python muestra un solo error por vez. Además, el `SyntaxError` de la línea 2
aparece **antes** que el de la línea 1, porque Python revisa que todo el texto
sea Python válido antes de ejecutar la primera línea. Corregí uno, ejecutá de
nuevo y seguí con el siguiente.

::::
<!-- {solution} ej-f-tres-errores -->

---

(variables)=
## Variables: Almacenando Información

### ¿Qué es una variable? 

Imaginate que tenés muchas cajas para guardar cosas. Cada caja tiene una
**etiqueta** con un nombre (como "juguetes", "libros", "ropa") y **adentro**
guardás algo específico. Una {term}`variable` en programación es exactamente
eso: una caja con un nombre donde guardás información.

:::{figure} ./1_fundamentos/variable_caja.svg
:label: fig-variable-caja
:alt: Variables como cajas
:align: center
:width: 90%

Variables como cajas.

:::
<!-- {figure} ./1_fundamentos/variable_caja.svg -->

::::{tip} Analogía del mundo real

Pensá en tu mochila escolar:
- **Variable**: `peso_mochila`
- **Valor**: `5` (kilogramos)

Cuando decís "mi mochila pesa 5 kilos", estás creando mentalmente una "variable"
llamada `peso_mochila` que almacena el valor `5`. En Python hacemos exactamente
lo mismo, pero escribiéndolo:

``` python
peso_mochila = 5
```
<!-- python -->

::::
<!-- {tip} Analogía del mundo real -->

La diferencia es que en la computadora podés tener un montón de estas "cajas"
({term}`variables <Variable>`) al mismo tiempo, y Python te ayuda a
organizarlas.

(creacion-variables)=
### Crear una Variable

En Python, crear una {term}`variable` es muy simple: elegís un nombre y le
asignás un valor usando el {term}`operador de asignación <Asignación>` `=`:

:::{code-cell} ipython3

edad = 18
nombre = "Ana"
altura = 1.65
es_estudiante = True

:::
<!-- {code-cell} ipython3 -->

**¡Probalo interactivamente!** Creá tus propias variables y mostrá sus valores:

:::{code-cell} ipython3

# Creamos variables
edad = 18
nombre = "Ana"
altura = 1.65
es_estudiante = True

# Mostramos los valores
print("Nombre:", nombre)
print("Edad:", edad)
print("Altura:", altura, "m")
print("¿Es estudiante?:", es_estudiante)

:::
<!-- {code-cell} ipython3 -->

:::{note} Nomenclatura de variables

Según la regla {ref}`0x0001h`, los nombres de variables deben ser descriptivos.
Cuando hay pocas cajas es relativamente fácil seguir qué hacen en el programa,
pero ser claro te ayudará a leer tu código de forma más directa. Además, en
Python se usa {term}`snake_case`: palabras en minúscula separadas por guiones
bajos.

**Nombres apropiados:**
- `edad_usuario`
- `precio_total`
- `cantidad_productos`

**Nombres inapropiados:**
- `x`, `a`, `dato` (poco descriptivos)
- `PrecioTotal` (no es snake_case)

:::
<!-- {note} Nomenclatura de variables -->

### Reglas para nombres de variables

1. Deben comenzar con una letra y pueden comenzar con guion bajo (`_`).
2. Pueden contener letras, números y guiones bajos.
3. No pueden contener espacios ni caracteres especiales.
4. Son sensibles a mayúsculas y minúsculas (`edad` ≠ `Edad`).
5. No pueden ser {term}`palabras reservadas <Palabra reservada>` de Python
   (`if`, `for`, `while`, etc.).

```{code-block} python
:linenos:
# Válido
nombre = "Carlos"
edad_2023 = 20
_valor_privado = 100

# Inválido
# 2nombre = "Error"      # No puede empezar con número
# mi-variable = 5        # No puede contener guiones
# for = 10               # No puede ser palabra reservada

```
<!-- {code-block} python -->

### Reasignación de Variables

Podés cambiar el valor de una {term}`variable` en cualquier momento:

:::{code-cell} ipython3

contador = 0
print(contador)  # Salida: 0

contador = 5
print(contador)  # Salida: 5

contador = contador + 1
print(contador)  # Salida: 6

:::
<!-- {code-cell} ipython3 -->

:::{dibu}
:label: fig-reasignacion-memoria
:caption: Al reasignar `contador`, el nombre pasa a apuntar al nuevo entero en memoria.
:align: center
type: object_heap
variant: python
zones: false
frames:
  - function: "<módulo>"
    vars:
      - {name: contador, ref: N3}
objects:
  - {id: N1, type: int, value: 0, label: "antes"}
  - {id: N2, type: int, value: 5, label: "luego"}
  - {id: N3, type: int, value: 6, label: "actual"}

:::
<!-- {dibu} -->

**Experimentá con reasignación:**

:::{code-cell} ipython3

# Inicializa el contador
contador = 0
print("Valor inicial:", contador)

# Cambio el valor
contador = 5
print("Después de asignar 5:", contador)

# Incremento en 1
contador = contador + 1
print("Después de incrementar:", contador)

# Experimento: duplicamos el valor
contador = contador * 2
print("Después de duplicar:", contador)

:::
<!-- {code-cell} ipython3 -->

:::{important} Inicialización de Variables

Según la regla {ref}`0x0003h`, siempre debés inicializar las {term}`variables <Variable>` antes de usarlas. Python te dará un error si intentás usar una
{term}`variable` que no existe:

% hijitus: no
``` python
# Incorrecto
print(resultado)  # NameError: name 'resultado' is not defined

# Correcto
resultado = 0
print(resultado)  # Salida: 0
```
<!-- python -->

:::
<!-- {important} Inicialización de Variables -->

### Para practicar

::::{exercise}
:label: ej-f-traza-variables

Completá la prueba de escritorio: después de cada línea, ¿cuánto valen `a` y
`b`? ¿Qué muestra el `print`?

``` python
a = 3
b = a
a = 10
b = b + a
print(a, b)
```
<!-- python -->

:::{dibu}

type: trace_table
variant: program
columns: [a, b]
rows:
  - {step: 'a = 3', values: [null, null]}
  - {step: 'b = a', values: [null, null]}
  - {step: 'a = 10', values: [null, null]}
  - {step: 'b = b + a', values: [null, null]}
  - {step: 'print(a, b)', values: [null, null], output: null}

:::
<!-- {dibu} -->

::::
<!-- {exercise} -->

::::{solution} ej-f-traza-variables
:class: dropdown

:::{dibu}

type: trace_table
variant: program
columns: [a, b]
rows:
  - {step: 'a = 3', values: [3, '—']}
  - {step: 'b = a', values: [3, 3]}
  - {step: 'a = 10', values: [10, 3]}
  - {step: 'b = b + a', values: [10, 13]}
  - {step: 'print(a, b)', values: [10, 13], output: '10 13'}

:::
<!-- {dibu} -->

La trampa está en la tercera línea: `b = a` copia el **valor** que tenía `a` en
ese momento (3). Cambiar `a` después no cambia `b`.

::::
<!-- {solution} ej-f-traza-variables -->

:::{exercise}
:label: ej-f-nombres

¿Cuáles de estos nombres de variable son válidos en Python? Para los inválidos,
decí qué regla rompen.

`nota_final`, `2do_parcial`, `nota-final`, `notaFinal`, `nota final`, `_nota`,
`while`

:::
<!-- {exercise} -->

::::{solution} ej-f-nombres
:class: dropdown

- **Válidos:** `nota_final`, `notaFinal` y `_nota`. Aunque `notaFinal` es
  válido, en Python se prefiere `nota_final` (ver {ref}`0x0001h`).
- **Inválidos:**
  - `2do_parcial` empieza con un número.
  - `nota-final` tiene un guion: Python lo lee como la resta `nota - final`.
  - `nota final` tiene un espacio.
  - `while` es una {term}`palabra reservada <Palabra reservada>`.

::::
<!-- {solution} ej-f-nombres -->

---

(tipos-datos)=
## Tipos de Datos Básicos

### ¿Por qué existen diferentes tipos? 

Así como en el mundo real usamos diferentes tipos de información (números para
contar, palabras para hablar, respuestas de sí/no para decidir), Python necesita
saber **qué tipo** de información estás guardando en cada variable. No es lo
mismo sumar números (`5 + 3 = 8`) que unir palabras (`"Hola" + "Mundo" =
"HolaMundo"`).

Python tiene cuatro tipos básicos que son los "bloques de construcción" de
cualquier programa:

:::{figure} ./1_fundamentos/tipos_datos.svg
:label: fig-tipos-datos
:alt: Tipos de datos en Python
:align: center
:width: 90%

Tipos de datos en Python.

:::
<!-- {figure} ./1_fundamentos/tipos_datos.svg -->

Veamos cada uno en detalle:

### Números Enteros (`int`) 

Los **enteros** son números sin decimales. Son los que usarías para contar
cosas: personas, días, años, etc.

::::{grid} 1 1 2 2

:::{grid-item}

**Ejemplos de la vida real:**
- Tu edad: 18 años
- Días de la semana: 7
- Temperatura bajo cero: -5°C
- Habitantes de una ciudad: 1.000.000

:::
<!-- {grid-item} -->

:::{grid-item}

**En Python:**
``` python
edad = 18
temperatura = -5
año = 2023
poblacion = 1000000
```
<!-- python -->

:::
<!-- {grid-item} -->

::::
<!-- {grid} 1 1 2 2 -->

:::{tip} ¿Cuándo usar `int`?

Usá enteros cuando:
- Contás cosas que no se pueden dividir (personas, autos, libros).
- Trabajás con años, días, edades.
- No necesitás precisión decimal.

:::
<!-- {tip} ¿Cuándo usar `int`? -->

:::{code-cell} ipython3

edad = 18
temperatura = -5
año = 2023
poblacion = 1000000

print("Edad:", edad)
print("Temperatura:", temperatura, "°C")
print("Año:", año)
print("Población:", poblacion, "habitantes")

:::
<!-- {code-cell} ipython3 -->

### Números de Punto Flotante (`float`) 

Los **flotantes** son números con decimales. Reciben el nombre de "punto
flotante" por la forma en la que se guardan las partes enteras y decimales en
memoria.

::::{grid} 1 1 2 2

:::{grid-item}

**Ejemplos de la vida real:**
- Tu altura: 1.75 metros
- El valor de π (pi): 3.14159
- Temperatura precisa: 36.5°C

:::
<!-- {grid-item} -->

:::{grid-item}

**En Python:**
``` python
altura = 1.75
pi = 3.14159
temperatura = 36.5
precio = 99.99
```
<!-- python -->

:::
<!-- {grid-item} -->

::::
<!-- {grid} 1 1 2 2 -->

:::{attention} Los decimales en Python

En Python (y en casi todos los lenguajes de programación), los decimales se
escriben con **punto** (`.`), no con coma (`,`). Esta distinción es muy
importante, porque utilizar la coma dará código válido pero con un significado
completamente diferente.

% chequeo: omitir
``` python
# ✓ Correcto
precio = 99.99

# ✗ Incorrecto
precio = 99,99  # ¡No es un número! Python lo toma como dos valores separados
```
<!-- python -->

:::
<!-- {attention} Los decimales en Python -->

:::{code-cell} ipython3

altura = 1.75
pi = 3.14159
temperatura = 36.5
precio = 99.99

print("Altura:", altura, "m")
print("Pi:", pi)
print("Temperatura:", temperatura, "°C")
print("Precio:", precio, "pesos")

:::
<!-- {code-cell} ipython3 -->

::::{warning} Precisión de flotantes

Los números de punto flotante pueden tener pequeños errores de redondeo:
:::{code-cell} ipython3

resultado = 0.1 + 0.2
print(resultado)  # Salida: 0.30000000000000004

:::
<!-- {code-cell} ipython3 -->
Para comparaciones de números decimales, no uses `==` directamente. Esto se verá
más adelante en la carrera.

::::
<!-- {warning} Precisión de flotantes -->

### Cadenas de Texto (`str`) 

Las **cadenas** (o *strings* en inglés) son simplemente **texto**: palabras,
frases, letras. Se llaman "cadenas" porque son como una cadena de caracteres
(letras) unidos uno tras otro.

::::{grid} 1 1 2 2

:::{grid-item}

**Ejemplos de la vida real:**
- Tu nombre: "María"
- Un mensaje: "¡Hola!"
- Una dirección: "Calle 123"
- Una pregunta: "¿Cómo estás?"

:::
<!-- {grid-item} -->

:::{grid-item}

**En Python:**
``` python
nombre = "María"
apellido = 'González'
mensaje = "¡Hola! ¿Cómo estás?"
direccion = 'Calle 123, Ciudad'
```
<!-- python -->

:::
<!-- {grid-item} -->

::::
<!-- {grid} 1 1 2 2 -->

:::{note} Comillas simples vs. dobles

En Python podés usar comillas simples `'...'` o dobles `"..."`, ¡son exactamente
lo mismo! Elegí la que más te guste, pero no olvides ser consistente:

``` python
nombre1 = "Ana"      # Con comillas dobles
nombre2 = 'Pedro'    # Con comillas simples
# Ambas son válidas y equivalentes
```
<!-- python -->

La única diferencia es cuando querés incluir comillas **dentro** del texto:
``` python
mensaje1 = "Ella dijo: 'Hola'"   # Simples dentro de dobles ✓
mensaje2 = 'El dijo: "Hola"'     # Dobles dentro de simples ✓
```
<!-- python -->

:::
<!-- {note} Comillas simples vs. dobles -->

:::{code-cell} ipython3

nombre = "María"
apellido = 'González'
mensaje = "¡Hola! ¿Cómo estás?"
direccion = 'Calle 123, Ciudad'

print(nombre)
print(apellido)
print(mensaje)
print(direccion)

:::
<!-- {code-cell} ipython3 -->

**Cadenas multilínea:**

:::{code-cell} ipython3

texto_largo = """Este es un texto
que ocupa múltiples
líneas."""

print(texto_largo)

:::
<!-- {code-cell} ipython3 -->

**Operaciones con strings:**

:::{code-cell} ipython3

# Concatenación (unir strings)
nombre = "Juan"
apellido = "Pérez"
nombre_completo = nombre + " " + apellido
print(nombre_completo)  # Salida: Juan Pérez

# Repetición
separador = "-" * 20
print(separador)  # Salida: --------------------

# Longitud
mensaje = "Hola Mundo"
largo = len(mensaje)
print(largo)  # Salida: 10

:::
<!-- {code-cell} ipython3 -->

### Booleanos (`bool`)

Los **booleanos** son el tipo más simple: solo pueden tener **dos valores
posibles**: `True` (verdadero) o `False` (falso). Es como un interruptor de luz:
está prendido o apagado, no hay término medio.

::::{grid} 1 1 2 2

:::{grid-item}

**Ejemplos de la vida real:**
- ¿Es mayor de edad? Sí/No
- ¿Está lloviendo? Verdadero/Falso
- ¿Tenés descuento? True/False
- ¿El usuario está logueado? ✓/✗

:::
<!-- {grid-item} -->

:::{grid-item}

**En Python:**
``` python
es_mayor_edad = True
tiene_descuento = False
esta_lloviendo = False
usuario_activo = True
```
<!-- python -->

:::
<!-- {grid-item} -->

::::
<!-- {grid} 1 1 2 2 -->

:::{important} ¿Para qué sirven?

Los booleanos son **fundamentales** para que tu programa tome decisiones. Por
ahora alcanza con guardarlos y mostrarlos:

``` python
es_mayor_edad = True
print("¿Puede votar?", es_mayor_edad)  # Salida: ¿Puede votar? True
```
<!-- python -->

En el {ref}`próximo capítulo <condicionales>` vas a ver cómo un programa hace
cosas diferentes según si un valor es `True` o `False`.

:::
<!-- {important} ¿Para qué sirven? -->

:::{caution} Primera letra en mayúscula

En Python, los valores booleanos se escriben con la **primera letra en
MAYÚSCULA**:

% hijitus: no
```{code-block} python
:linenos:
# ✓ Correcto
activo = True
inactivo = False

# ✗ Incorrecto
activo = true    # ¡Error! Python no reconoce "true"
activo = TRUE    # ¡Error! Tampoco "TRUE"

```
<!-- {code-block} python -->

:::
<!-- {caution} Primera letra en mayúscula -->

:::{code-cell} ipython3

es_mayor_edad = True
tiene_descuento = False
esta_lloviendo = False

print("¿Es mayor de edad?", es_mayor_edad)
print("¿Tiene descuento?", tiene_descuento)
print("¿Está lloviendo?", esta_lloviendo)

:::
<!-- {code-cell} ipython3 -->

### Verificar el Tipo de una Variable

Usá la función `type()` para conocer el tipo de una {term}`variable`:

:::{code-cell} ipython3

edad = 25
print(type(edad))  # Salida: <class 'int'>

altura = 1.75
print(type(altura))  # Salida: <class 'float'>

nombre = "Ana"
print(type(nombre))  # Salida: <class 'str'>

activo = True
print(type(activo))  # Salida: <class 'bool'>

:::
<!-- {code-cell} ipython3 -->

**Experimentá con {term}`tipos de datos <Tipo de dato>`:**

:::{code-cell} ipython3

# Diferentes tipos de datos
edad = 25
altura = 1.75
nombre = "Ana"
activo = True

# Verificamos los tipos
print("edad es de tipo:", type(edad))
print("altura es de tipo:", type(altura))
print("nombre es de tipo:", type(nombre))
print("activo es de tipo:", type(activo))

# Ejemplo: tipo de operaciones
resultado_suma = 5 + 3
resultado_division = 10 / 2
print("\n5 + 3 =", resultado_suma, "tipo:", type(resultado_suma))
print("10 / 2 =", resultado_division, "tipo:", type(resultado_division))

:::
<!-- {code-cell} ipython3 -->

### Tabla resumen de tipos básicos

| Tipo | Nombre | Ejemplo | Descripción |
|------|--------|---------|-------------|
| `int` | Entero | `42`, `-10`, `0` | Números enteros sin decimales |
| `float` | Flotante | `3.14`, `-0.5`, `2.0` | Números con decimales |
| `str` | Cadena | `"Hola"`, `'Python'` | Texto entre comillas |
| `bool` | Booleano | `True`, `False` | Valores de verdad |

### Para practicar

::::{exercise}
:label: ej-f-tipos

¿Qué muestra cada línea? Respondé antes de ejecutar.

```{code-block} python
:linenos:
print(type("5"))
print(type(5))
print(type(5.0))
print(type("True"))
print(type(True))
print(type(-3))

```
<!-- {code-block} python -->

::::
<!-- {exercise} -->

::::{solution} ej-f-tipos
:class: dropdown

```{code-block} text
:linenos:
<class 'str'>
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
<class 'int'>

```
<!-- {code-block} text -->

Las comillas mandan: `"5"` y `"True"` son textos aunque parezcan un número y un
booleano. Un número con punto decimal es `float` aunque la parte decimal sea
`0`.

::::
<!-- {solution} ej-f-tipos -->

---

(operadores-aritmeticos)=
## Operadores Aritméticos

### ¿Qué son los operadores? 

Los {term}`operadores <Operador>` son símbolos que le dicen a Python qué
operación matemática querés hacer. Es como los botones de una calculadora: cada
uno hace algo diferente (sumar, restar, multiplicar, etc.).

:::{figure} ./1_fundamentos/operadores_aritmeticos.svg
:label: fig-operadores-aritmeticos
:alt: Operadores Aritméticos en Python
:align: center
:width: 90%

Operadores aritméticos en Python.

:::
<!-- {figure} ./1_fundamentos/operadores_aritmeticos.svg -->

Python tiene los {term}`operadores <Operador>` que ya conocés de matemática, ¡y
algunos extras muy útiles!

### Operadores básicos

A continuación, veremos cómo realizar las cuatro operaciones básicas, además de
la potenciación y dos operaciones muy útiles en programación: la división entera
y el módulo (resto).

:::{code-cell} ipython3

# Suma
resultado = 5 + 3
print(resultado)  # Salida: 8

# Resta
resultado = 10 - 4
print(resultado)  # Salida: 6

# Multiplicación
resultado = 7 * 6
print(resultado)  # Salida: 42

# División (siempre retorna float)
resultado = 15 / 3
print(resultado)  # Salida: 5.0

# División entera (descarta decimales)
resultado = 17 // 5
print(resultado)  # Salida: 3

# Módulo (resto de la división)
resultado = 17 % 5
print(resultado)  # Salida: 2

# Potenciación
resultado = 2 ** 3
print(resultado)  # Salida: 8

:::
<!-- {code-cell} ipython3 -->

**¡Experimentá con operadores aritméticos!**

:::{code-cell} ipython3

# Operadores aritméticos básicos
print("=== OPERADORES ARITMÉTICOS ===")
print("5 + 3 =", 5 + 3)
print("10 - 4 =", 10 - 4)
print("7 * 6 =", 7 * 6)
print("15 / 3 =", 15 / 3)
print("17 // 5 =", 17 // 5, "(división entera)")
print("17 % 5 =", 17 % 5, "(módulo/resto)")
print("2 ** 3 =", 2 ** 3, "(potencia)")

# Ejemplo práctico: cálculo de área
base = 5
altura = 10
area = (base * altura) / 2
print("\nÁrea de triángulo con base", base, "y altura", altura, ":", area)

:::
<!-- {code-cell} ipython3 -->

:::{note} Espaciado en Operadores

Siguiendo la regla {ref}`0x0004h`, siempre debés colocar un espacio antes y
después de cada operador binario:

``` python
# Incorrecto
resultado=10+5*2

# Correcto
resultado = 10 + 5 * 2
```
<!-- python -->

:::
<!-- {note} Espaciado en Operadores -->

### Orden de Precedencia

Cuando tenés varias operaciones en una misma expresión, Python necesita saber
**en qué orden** hacerlas. Imaginá que tenés que resolver: `2 + 3 × 4`. ¿Hacés
primero la suma o la multiplicación?

Python sigue el orden matemático estándar que aprendiste en la escuela (PEMDAS):

:::{figure} ./1_fundamentos/precedencia_operadores.svg
:label: fig-precedencia-operadores
:alt: Orden de Precedencia
:align: center
:width: 90%

Orden de precedencia de los operadores.

:::
<!-- {figure} ./1_fundamentos/precedencia_operadores.svg -->

:::{important} La regla PEMDAS

1. **P**aréntesis → Primero lo que está entre `( )`.
2. **E**xponenciación → Después las potencias `**`.
3. **M**ultiplicación → `*`.
4. **D**ivisión → Luego `/`, `//`, `%` (de izquierda a derecha).
5. **AS** → Adición y Sustracción: Por último `+`, `-` (de izquierda a derecha).

:::
<!-- {important} La regla PEMDAS -->

:::{code-cell} ipython3

# Sin paréntesis
resultado = 2 + 3 * 4
print(resultado)  # Salida: 14 (primero 3*4, luego +2)

# Con paréntesis
resultado = (2 + 3) * 4
print(resultado)  # Salida: 20 (primero 2+3, luego *4)

:::
<!-- {code-cell} ipython3 -->

:::{dibu}
:label: fig-precedencia-eval
:caption: Evaluación paso a paso de `2 + 3 * 4` frente a `(2 + 3) * 4`.
:align: center
- type: expr_eval
  title: "Sin paréntesis"
  expr: "2 + 3 * 4"
  showTypes: true
  steps:
    - {sub: "3 * 4", result: "12", rule: "1. Multiplicación (*)"}
    - {sub: "2 + 12", result: "14", rule: "2. Suma (+)"}
- type: expr_eval
  title: "Con paréntesis"
  expr: "(2 + 3) * 4"
  showTypes: true
  steps:
    - {sub: "(2 + 3)", result: "5", rule: "1. Paréntesis"}
    - {sub: "5 * 4", result: "20", rule: "2. Multiplicación (*)"}

:::
<!-- {dibu} -->

::::{tip} Usar paréntesis para claridad

Aunque conozcas la precedencia de operadores, usar paréntesis hace el código
explícitamente claro:

% hijitus: no
:::{code-cell} ipython3

# Menos claro
total = precio * cantidad + descuento * 0.1

# Más claro
total = (precio * cantidad) + (descuento * 0.1)

:::
<!-- {code-cell} ipython3 -->

::::
<!-- {tip} Usar paréntesis para claridad -->

### Tabla Resumen de Operadores Aritméticos

::::{tab-set}

:::{tab-item} Operadores Básicos

| Operador | Operación | Ejemplo | Resultado | Tipo |
|----------|-----------|---------|-----------|------|
| `+` | Suma | `5 + 3` | `8` | `int` |
| `-` | Resta | `10 - 4` | `6` | `int` |
| `*` | Multiplicación | `7 * 6` | `42` | `int` |
| `/` | División | `15 / 3` | `5.0` | `float` |

:::
<!-- {tab-item} Operadores Básicos -->

:::{tab-item} Operadores Avanzados

| Operador | Operación | Ejemplo | Resultado | ¿Para qué sirve? |
|----------|-----------|---------|-----------|------------------|
| `//` | División entera | `17 // 5` | `3` | Descarta decimales |
| `%` | Módulo (resto) | `17 % 5` | `2` | Da el resto de la división |
| `**` | Potenciación | `2 ** 3` | `8` | Eleva a una potencia |

:::
<!-- {tab-item} Operadores Avanzados -->

:::{tab-item} Ejemplos Prácticos

```{code-block} python
:linenos:
# División normal vs. entera
print(17 / 5)   # 3.4 (resultado con decimales)
print(17 // 5)  # 3 (solo la parte entera)

# Módulo: útil para saber si un número es par
print(10 % 2)   # 0 (es par, resto 0)
print(11 % 2)   # 1 (es impar, resto 1)

# Potenciación: para áreas y volúmenes
radio = 5
area = 3.14159 * radio ** 2  # π × r²
print("Área del círculo:", area)

```
<!-- {code-block} python -->

:::
<!-- {tab-item} Ejemplos Prácticos -->

::::
<!-- {tab-set} -->

### Para practicar

::::{exercise}
:label: ej-f-aritmetica

Predecí el resultado de cada expresión. Cuidado con el tipo: `3` y `3.0` no son
lo mismo.

```{code-block} python
:linenos:
print(7 / 2)
print(7 // 2)
print(7 % 2)
print(2 ** 3)
print(2 + 3 * 4)
print((2 + 3) * 4)

```
<!-- {code-block} python -->

::::
<!-- {exercise} -->

::::{solution} ej-f-aritmetica
:class: dropdown

```{code-block} text
:linenos:
3.5
3
1
8
14
20

```
<!-- {code-block} text -->

`/` siempre da un `float`; `//` descarta la parte decimal y `%` da el resto. En
`2 + 3 * 4` la multiplicación va primero, como en matemática; los paréntesis
cambian ese orden.

::::
<!-- {solution} ej-f-aritmetica -->

::::{exercise}
:label: ej-f-promedio

Este programa debería mostrar el promedio de tres notas, que es `8.0`, pero
muestra `18.0`. ¿Por qué? Corregilo.

``` python
promedio = 7 + 8 + 9 / 3
print(promedio)
```
<!-- python -->

::::
<!-- {exercise} -->

::::{solution} ej-f-promedio
:class: dropdown

La división tiene precedencia sobre la suma, así que Python calcula `7 + 8 + (9
/ 3)`, que es `7 + 8 + 3.0 = 18.0`. Hay que agrupar la suma:

``` python
promedio = (7 + 8 + 9) / 3
print(promedio)  # 8.0
```
<!-- python -->

No hay mensaje de error: el programa es Python válido, sólo que no hace lo que
queríamos. Este tipo de error, de **lógica**, sólo se encuentra probando con un
caso cuyo resultado conocés.

::::
<!-- {solution} ej-f-promedio -->

---

(operadores-comparacion)=
## Operadores Relacionales

### Comparando valores 

Los **operadores de comparación** comparan dos valores y te dicen si algo es
verdadero o falso. Es como cuando comparás tu altura con la de un amigo: "¿Soy
más alto que Juan?" → la respuesta es Sí (`True`) o No (`False`).

Estos operadores **siempre** devuelven un valor booleano: `True` o `False`.

:::{figure} ./1_fundamentos/operadores_comparacion.svg
:label: fig-operadores-comparacion
:alt: Operadores Relacionales
:align: center
:width: 90%

Operadores relacionales.

:::
<!-- {figure} ./1_fundamentos/operadores_comparacion.svg -->

:::{tip} Pensalo así

Cada comparación es una **pregunta** que Python responde con verdadero o falso:
- `edad >= 18` → "¿La edad es mayor o igual a 18?"
- `nombre == "Ana"` → "¿El nombre es igual a 'Ana'?"
- `precio < 100` → "¿El precio es menor que 100?"

:::
<!-- {tip} Pensalo así -->

:::{dibu}
:label: fig-relacionales-recta
:caption: Valores de `x` que hacen verdadera cada comparación respecto de `5`. El círculo lleno incluye el `5`; el círculo vacío lo excluye.
:align: center
type: number_line
range: [0, 10]
step: 1
guides: true
lines:
  - label: "x == 5"
    points:
      - {value: 5, label: "5", color: blue}
  - label: "x > 5"
    intervals:
      - {from: 5, to: inf, leftOpen: true, color: green}
  - label: "x >= 5"
    intervals:
      - {from: 5, to: inf, color: green}
  - label: "x < 5"
    intervals:
      - {from: -inf, to: 5, rightOpen: true, color: orange}
  - label: "x <= 5"
    intervals:
      - {from: -inf, to: 5, color: orange}

:::
<!-- {dibu} -->

:::{code-cell} ipython3

# Igualdad
print(5 == 5)   # Salida: True
print(5 == 3)   # Salida: False

# Desigualdad
print(5 != 3)   # Salida: True
print(5 != 5)   # Salida: False

# Mayor que
print(8 > 5)    # Salida: True
print(3 > 10)   # Salida: False

# Menor que
print(3 < 10)   # Salida: True
print(8 < 5)    # Salida: False

# Mayor o igual que
print(5 >= 5)   # Salida: True
print(5 >= 3)   # Salida: True
print(3 >= 5)   # Salida: False

# Menor o igual que
print(3 <= 5)   # Salida: True
print(5 <= 5)   # Salida: True
print(8 <= 5)   # Salida: False

:::
<!-- {code-cell} ipython3 -->

**Probá operadores de comparación:**

:::{code-cell} ipython3

# Operadores de comparación
print("=== OPERADORES DE COMPARACIÓN ===")

edad = 18
print("edad =", edad)
print("edad == 18:", edad == 18)
print("edad != 16:", edad != 16)
print("edad > 16:", edad > 16)
print("edad >= 18:", edad >= 18)
print("edad < 21:", edad < 21)
print("edad <= 18:", edad <= 18)

# Ejemplo práctico
precio = 100
descuento_disponible = precio > 50
print("\nPrecio:", precio, "pesos")
print("¿Descuento disponible? (precio > 50):", descuento_disponible)

:::
<!-- {code-cell} ipython3 -->

::::{important} Comparación vs Asignación

No confundas el operador de comparación `==` con el de asignación `=`:

:::{code-cell} ipython3

# Asignación: guarda un valor en una variable
edad = 18

# Comparación: compara dos valores
es_mayor = edad == 18  # True

:::
<!-- {code-cell} ipython3 -->

::::
<!-- {important} Comparación vs Asignación -->

### Comparando Cadenas

Los strings se comparan lexicográficamente (orden del diccionario):

:::{code-cell} ipython3

print("a" < "b")        # Salida: True
print("manzana" < "pera")  # Salida: True
print("Ana" == "ana")   # Salida: False (sensible a mayúsculas)

:::
<!-- {code-cell} ipython3 -->

### Tabla de Operadores de Comparación

| Operador | Significado | Ejemplo | Resultado |
|----------|-------------|---------|-----------|
| `==` | Igual a | `5 == 5` | `True` |
| `!=` | Diferente de | `5 != 3` | `True` |
| `>` | Mayor que | `8 > 5` | `True` |
| `<` | Menor que | `3 < 10` | `True` |
| `>=` | Mayor o igual que | `5 >= 5` | `True` |
| `<=` | Menor o igual que | `3 <= 5` | `True` |

### Para practicar

::::{exercise}
:label: ej-f-comparaciones

¿`True` o `False`?

``` python
print(5 > 3)
print(5 == 5.0)
print("a" < "b")
print(10 != 10)
print("Hola" == "hola")
```
<!-- python -->

::::
<!-- {exercise} -->

::::{solution} ej-f-comparaciones
:class: dropdown

`True`, `True`, `True`, `False` y `False`. Un `int` y un `float` con el mismo
valor son iguales. Las cadenas se comparan letra por letra, y una mayúscula es
distinta de su minúscula.

::::
<!-- {solution} ej-f-comparaciones -->

---

(operadores-logicos)=
## Operadores Lógicos

### Combinando condiciones 

A veces necesitás verificar **múltiples** cosas al mismo tiempo. Por ejemplo:
"¿Puedo conducir?" → Necesitás tener 18 años **Y** tener licencia. Acá es donde
entran los **operadores lógicos**: te permiten combinar varias condiciones
(varios `True`/`False`) en una sola respuesta.

:::{figure} ./1_fundamentos/operadores_logicos.svg
:label: fig-operadores-logicos
:alt: Operadores Lógicos
:align: center
:width: 90%

Operadores lógicos.

:::
<!-- {figure} ./1_fundamentos/operadores_logicos.svg -->

:::{dibu}
:label: fig-tablas-verdad-python
:caption: Tablas de verdad de `and` y `or` en Python con evaluación en cortocircuito.
:align: center
- type: truth_table
  title: "A and B"
  variant: python
  shortCircuit: true
  vars: [A, B]
  expr: "A and B"
- type: truth_table
  title: "A or B"
  variant: python
  shortCircuit: true
  vars: [A, B]
  expr: "A or B"

:::
<!-- {dibu} -->

Son solo tres, pero muy poderosos:

:::::{grid} 1 1 3 3

::::{grid-item-card} `and` (Y)

**Ambas** condiciones deben ser verdaderas

% hijitus: no
``` python
edad >= 18 and tiene_licencia
```
<!-- python -->

Solo es `True` si **las dos** son `True`.

::::
<!-- {grid-item-card} `and` (Y) -->

::::{grid-item-card} `or` (O)

**Al menos una** debe ser verdadera

% hijitus: no
``` python
es_finde or es_feriado
```
<!-- python -->

Es `True` si **alguna** (o ambas) es `True`.

::::
<!-- {grid-item-card} `or` (O) -->

::::{grid-item-card} `not` (NO)

Invierte el valor

% hijitus: no
``` python
not esta_lloviendo
```
<!-- python -->

Convierte `True` en `False` y viceversa.

::::
<!-- {grid-item-card} `not` (NO) -->

:::::
<!-- {grid} 1 1 3 3 -->

### Operador `and` (Y lógico)

Retorna `True` solo si **ambas** condiciones son verdaderas.

:::{code-cell} ipython3

edad = 20
tiene_licencia = True

puede_conducir = edad >= 18 and tiene_licencia
print(puede_conducir)  # Salida: True

# Tabla de verdad de and
print(True and True)    # Salida: True
print(True and False)   # Salida: False
print(False and True)   # Salida: False
print(False and False)  # Salida: False

:::
<!-- {code-cell} ipython3 -->

### Operador `or` (O lógico)

Retorna `True` si **al menos una** condición es verdadera.

:::{code-cell} ipython3

es_fin_semana = True
es_feriado = False

puede_descansar = es_fin_semana or es_feriado
print(puede_descansar)  # Salida: True

# Tabla de verdad de or
print(True or True)     # Salida: True
print(True or False)    # Salida: True
print(False or True)    # Salida: True
print(False or False)   # Salida: False

:::
<!-- {code-cell} ipython3 -->

### Operador `not` (Negación)

Invierte el valor booleano.

:::{code-cell} ipython3

esta_lloviendo = False
hace_buen_tiempo = not esta_lloviendo
print(hace_buen_tiempo)  # Salida: True

# Tabla de verdad de not
print(not True)   # Salida: False
print(not False)  # Salida: True

:::
<!-- {code-cell} ipython3 -->

**Experimentá con operadores lógicos:**

:::{code-cell} ipython3

# Operadores lógicos
print("=== OPERADORES LÓGICOS ===")

edad = 20
tiene_licencia = True
tiene_seguro = False

# AND: ambas deben ser verdaderas
puede_conducir = edad >= 18 and tiene_licencia
print("Edad:", edad, "Tiene licencia:", tiene_licencia)
print("¿Puede conducir? (edad >= 18 AND tiene_licencia):", puede_conducir)

# OR: al menos una debe ser verdadera
es_fin_semana = True
es_feriado = False
puede_descansar = es_fin_semana or es_feriado
print("\n¿Fin de semana?:", es_fin_semana, "¿Feriado?:", es_feriado)
print("¿Puede descansar? (fin_semana OR feriado):", puede_descansar)

# NOT: invierte el valor
esta_lloviendo = False
buen_tiempo = not esta_lloviendo
print("\n¿Está lloviendo?:", esta_lloviendo)
print("¿Hace buen tiempo? (NOT lloviendo):", buen_tiempo)

# Combinación compleja
print("\n¿Puede conducir legalmente?")
puede_conducir_legal = edad >= 18 and tiene_licencia and tiene_seguro
print("(edad >= 18 AND licencia AND seguro):", puede_conducir_legal)

:::
<!-- {code-cell} ipython3 -->

### Combinando Operadores Lógicos

Podés combinar múltiples operadores lógicos en una sola expresión para evaluar
condiciones más complejas. Python evaluará la expresión completa y determinará
si el resultado final es verdadero o falso.

:::{code-cell} ipython3

edad = 25
tiene_experiencia = True
tiene_titulo = False

# Múltiples condiciones
puede_aplicar = edad >= 21 and (tiene_experiencia or tiene_titulo)
print(puede_aplicar)  # Salida: True

:::
<!-- {code-cell} ipython3 -->

:::{tip} Claridad en Condiciones Complejas

Según la regla {ref}`0x000Dh`, las condiciones complejas deben simplificarse:

% hijitus: no
```{code-block} python
:linenos:
# Menos claro: todo en una sola expresión
puede_votar = edad >= 18 and tiene_dni and (es_argentino or tiene_residencia) and not esta_inhabilitado

# Más claro: cada parte con un nombre que dice qué significa
cumple_edad = edad >= 18
es_residente = es_argentino or tiene_residencia
puede_votar = cumple_edad and tiene_dni and es_residente and not esta_inhabilitado
print("¿Puede votar?", puede_votar)

```
<!-- {code-block} python -->

:::
<!-- {tip} Claridad en Condiciones Complejas -->

### Tabla de Operadores Lógicos

| Operador | Significado | Ejemplo | Resultado |
|----------|-------------|---------|-----------|
| `and` | Y lógico | `True and False` | `False` |
| `or` | O lógico | `True or False` | `True` |
| `not` | Negación | `not True` | `False` |

### Para practicar

::::{exercise}
:label: ej-f-logicos

Con `x = -5`, ¿qué muestra cada línea?

% hijitus: no
``` python
print(True and not False)
print(x > 0 or x < -10)
print(not (x > 0))
```
<!-- python -->

Después escribí una expresión que sea `True` cuando `edad` está entre 18 y 65,
ambos incluidos.

::::
<!-- {exercise} -->

::::{solution} ej-f-logicos
:class: dropdown

`True`, `False` y `True`. En la segunda, `-5` no es mayor que 0 ni menor que
-10: las dos partes del `or` son falsas.

% hijitus: no
``` python
edad >= 18 and edad <= 65
```
<!-- python -->

Las dos condiciones tienen que cumplirse a la vez, por eso es un `and`.

::::
<!-- {solution} ej-f-logicos -->

---

(entrada-salida)=
## Entrada y Salida Básica

### Hablando con el usuario 

Hasta ahora tu programa ha estado "hablando solo". Pero los programas útiles
necesitan **interactuar**: pedirle información al usuario y mostrarle
resultados. Es como una conversación:

:::{mermaid}

sequenceDiagram
    participant Usuario
    participant Programa
    
    Programa->>Usuario: "¿Cuál es tu nombre?"
    Usuario->>Programa: "Ana"
    Programa->>Usuario: "¡Hola Ana!"
    
    Note over Usuario,Programa: Entrada y Salida

:::
<!-- {mermaid} -->

Para esto usamos dos funciones fundamentales: `input()` (entrada) y `print()`
(salida).

### Salida: `print()`

La función `print()` muestra información en la pantalla.

:::{code-cell} ipython3

# Imprimir texto
print("Hola Mundo")

# Imprimir variables
nombre = "Ana"
print(nombre)

# Imprimir múltiples valores
edad = 20
print("Nombre:", nombre, "Edad:", edad)

:::
<!-- {code-cell} ipython3 -->

#### Construyendo cadenas con F-strings

Los f-strings son la forma recomendada para construir mensajes y cadenas de
texto. Son simples y poderosos. Tanto que tienen su propio apunte: el
{ref}`Apéndice B <fstrings>`.

:::{code-cell} ipython3

nombre = "Carlos"
edad = 25

# F-string: coloca f antes de las comillas
print(f"Mi nombre es {nombre} y tengo {edad} años")
# Salida: Mi nombre es Carlos y tengo 25 años

:::
<!-- {code-cell} ipython3 -->

Hasta ahora mostrábamos varios valores separándolos con comas, como en
`print("Edad:", edad)`. Con un f-string, el mensaje se escribe de corrido y cada
valor va entre llaves `{}` en el lugar donde tiene que aparecer. Desde acá, el
apunte usa f-strings para los mensajes.

Los f-strings también permiten elegir cuántos decimales mostrar o alinear
columnas. No lo necesitás por ahora; está en el {ref}`Apéndice B <fstrings>`.

**Experimentá con `print()` y f-strings:**

:::{code-cell} ipython3

# Salida con print()
print("=== SALIDA CON PRINT ===")

nombre = "Carlos"
edad = 25
altura = 1.75
precio = 99.99

# Diferentes formas de imprimir
print("Hola Mundo")
print("Nombre:", nombre)
print("Edad:", edad, "años")

# F-strings (preferidos)
print(f"\n=== F-STRINGS ===")
print(f"Mi nombre es {nombre} y tengo {edad} años")
print(f"Mido {altura}m de altura")

print(f"El precio es {precio} pesos")

# Expresiones dentro de f-strings
print(f"\nEl próximo año tendré {edad + 1} años")
print(f"Mi nombre tiene {len(nombre)} letras")

:::
<!-- {code-cell} ipython3 -->

:::{tip} Usá f-strings antes que las alternativas

Los f-strings, disponibles a partir de Python 3.6, son la forma más simple y
legible de construir cadenas. Preferilos sobre concatenaciones, `%` o
`.format()`.

:::
<!-- {tip} Usá f-strings antes que las alternativas -->

### Entrada: `input()`

La función {term}`input()` lee texto desde el teclado. **Siempre retorna un
string**.

% hijitus: entrada Ana
:::{code-cell} ipython3

# Leer texto
nombre = input("Ingrese su nombre: ")
print(f"Hola, {nombre}!")

:::
<!-- {code-cell} ipython3 -->

**Conversión de tipos:**

Como `input()` siempre retorna un string, debés convertir explícitamente a otros
tipos. Esta operación se llama **conversión de tipos** (o {term}`cast`).

% hijitus: entrada 20 20 1.70
:::{code-cell} ipython3

# Leer un número entero
edad_str = input("Ingrese su edad: ")
edad = int(edad_str)  # Convertir string a int

# O en una línea
edad = int(input("Ingrese su edad: "))

# Leer un número flotante
altura = float(input("Ingrese su altura en metros: "))

print(f"Tiene {edad} años y mide {altura}m")

:::
<!-- {code-cell} ipython3 -->

:::{warning} Validación de Entrada

En este capítulo asumimos que el usuario ingresa datos válidos. En capítulos
posteriores aprenderás a validar y manejar errores de entrada.

% hijitus: entrada 20
``` python
# Esto dará error si el usuario no ingresa un número
edad = int(input("Edad: "))  # Si escribe "veinte" → ValueError
```
<!-- python -->

:::
<!-- {warning} Validación de Entrada -->

### Ejemplo Completo: Tu Primer Programa Interactivo

Ahora que conocés entrada, salida y procesamiento, veamos cómo se juntan en un
programa completo:

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}

type: flowchart
steps:
  - {io: 'base = float(input("Base: "))'}
  - {io: 'altura = float(input("Altura: "))'}
  - "area = base * altura"
  - "perimetro = 2 * (base + altura)"
  - {io: 'print("Área:", area)'}
  - {io: 'print("Perímetro:", perimetro)'}

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}

type: flowchart
steps:
  - {io: 'base = float(input("Base: "))'}
  - {io: 'altura = float(input("Altura: "))'}
  - "area = base * altura"
  - "perimetro = 2 * (base + altura)"
  - {io: 'print("Área:", area)'}
  - {io: 'print("Perímetro:", perimetro)'}
style: blockly

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

Todo programa sigue tres pasos simples:
1. **Entrada**: Recibir información.
2. **Procesamiento**: Hacer cálculos/operaciones.
3. **Salida**: Mostrar resultados.

% hijitus: entrada 4 3
:::{code-cell} ipython3

# Programa que calcula el área de un rectángulo

# 1. ENTRADA: Pedimos datos al usuario
print("=== Calculadora de Área de Rectángulo ===")
base = float(input("Ingrese la base en metros: "))
altura = float(input("Ingrese la altura en metros: "))

# 2. PROCESAMIENTO: Hacemos el cálculo
area = base * altura
perimetro = 2 * (base + altura)

# 3. SALIDA: Mostramos los resultados
print(f"\nResultados:")
print(f"   Área: {area} m²")
print(f"   Perímetro: {perimetro} m")

:::
<!-- {code-cell} ipython3 -->

### Para practicar

::::{exercise}
:label: ej-f-ordenar

Estas líneas calculan el área de un rectángulo, pero están desordenadas.
Ordenalas para que el programa funcione. Probalo en hijitus.

``` text
area = base * altura
print("Área:", area)
base = float(input("Base: "))
altura = float(input("Altura: "))
```
<!-- text -->

::::
<!-- {exercise} -->

::::{solution} ej-f-ordenar
:class: dropdown

% hijitus: entrada 4 3
``` python
base = float(input("Base: "))
altura = float(input("Altura: "))
area = base * altura
print("Área:", area)
```
<!-- python -->

Una variable tiene que existir antes de usarse: primero se leen los datos,
después se calcula y al final se muestra. Es el orden entrada, proceso y salida
del capítulo 0. Las dos primeras líneas pueden ir en cualquier orden entre sí.

::::
<!-- {solution} ej-f-ordenar -->

:::{exercise}
:label: ej-f-celsius

Escribí un programa que pida una temperatura en grados Celsius y muestre su
equivalente en Fahrenheit, con la fórmula $F = C \times 9 / 5 + 32$. Probalo con
0 (debería dar 32.0) y con 100 (212.0).

:::
<!-- {exercise} -->

::::{solution} ej-f-celsius
:class: dropdown

% hijitus: entrada 25
``` python
celsius = float(input("Temperatura en °C: "))
fahrenheit = celsius * 9 / 5 + 32
print(celsius, "°C son", fahrenheit, "°F")
```
<!-- python -->

::::
<!-- {solution} ej-f-celsius -->

---

(conversion-tipos)=
## Conversión de Tipos (Casting)

### Cambiando de un tipo a otro 

A veces tenés información en un tipo, pero necesitás usarla como otro. Por
ejemplo: el usuario ingresa su edad como texto (`"18"`), pero vos necesitás un
número (`18`) para hacer cálculos. Ahí es donde entra la **conversión de tipos**
(o {term}`cast`).

:::{figure} ./1_fundamentos/conversion_tipos.svg
:label: fig-conversion-tipos
:alt: Conversión de Tipos
:align: center
:width: 90%

Conversión de tipos.

:::
<!-- {figure} ./1_fundamentos/conversion_tipos.svg -->

:::{important} ¿Cuándo necesitás convertir?

El caso más común es con `input()`:

% hijitus: entrada 18 18
``` python
# input() SIEMPRE devuelve un string
edad = input("Tu edad: ")  # Si ingresás "18", edad = "18" (string)

# Para hacer matemática, necesitás convertir a int
edad = int(edad)  # Ahora edad = 18 (número)
edad_futuro = edad + 5  # Ahora sí podés sumar
```
<!-- python -->

Sin la conversión, `"18" + 5` daría error (¡no podés sumar texto con números!).

:::
<!-- {important} ¿Cuándo necesitás convertir? -->

Es como tener un traductor entre diferentes "idiomas" de datos.

:::{dibu}
:label: fig-casting-caja
:caption: `int("18")` recibe una cadena y devuelve el entero equivalente.
:align: center
type: func_box
name: "int(texto)"
inputs:
  - {name: texto, value: '"18" (str)'}
output: {value: "18 (int)"}

:::
<!-- {dibu} -->

### Funciones de Conversión

Python ofrece funciones integradas con el mismo nombre que los tipos de datos
(`int()`, `float()`, `str()`, `bool()`) para transformar valores de un tipo a
otro.

:::{code-cell} ipython3

# String a int
numero_str = "42"
numero_int = int(numero_str)
print(numero_int + 8)  # Salida: 50

# String a float
precio_str = "19.99"
precio_float = float(precio_str)
print(precio_float * 2)  # Salida: 39.98

# Int/float a string
edad = 25
edad_str = str(edad)
mensaje = "Tengo " + edad_str + " años"
print(mensaje)  # Salida: Tengo 25 años

# Float a int (descarta decimales)
altura = 1.85
altura_int = int(altura)
print(altura_int)  # Salida: 1

# Cualquier valor a bool
print(bool(1))      # Salida: True
print(bool(0))      # Salida: False
print(bool("hola")) # Salida: True
print(bool(""))     # Salida: False

:::
<!-- {code-cell} ipython3 -->

**¡Experimentá con conversiones de tipos!**

:::{code-cell} ipython3

# Conversión de tipos (casting)
print("=== CONVERSIÓN DE TIPOS ===\n")

# String a número
numero_str = "42"
numero_int = int(numero_str)
print(f"String '{numero_str}' convertido a int: {numero_int}")
print(f"Tipo: {type(numero_int)}")

precio_str = "19.99"
precio_float = float(precio_str)
print(f"\nString '{precio_str}' convertido a float: {precio_float}")
print(f"Tipo: {type(precio_float)}")

# Número a string
edad = 25
edad_str = str(edad)
print(f"\nInt {edad} convertido a string: '{edad_str}'")
print(f"Tipo: {type(edad_str)}")

# Float a int (trunca decimales)
altura = 1.85
altura_int = int(altura)
print(f"\nFloat {altura} convertido a int: {altura_int} (se truncan decimales)")

# Conversiones a bool
print("\n=== CONVERSIÓN A BOOL ===")
print(f"bool(1) = {bool(1)}")
print(f"bool(0) = {bool(0)}")
print(f"bool('hola') = {bool('hola')}")
print(f"bool('') = {bool('')}")
print(f"bool(3.14) = {bool(3.14)}")
print(f"bool(0.0) = {bool(0.0)}")

:::
<!-- {code-cell} ipython3 -->

### Conversiones Implícitas

Python realiza algunas conversiones automáticamente:

:::{code-cell} ipython3

# int + float → float
resultado = 5 + 3.5
print(resultado)  # Salida: 8.5 (float)
print(type(resultado))  # <class 'float'>

# Operaciones con strings requieren conversión explícita
edad = 25
# print("Tengo " + edad + " años")  # ✗ TypeError
print("Tengo " + str(edad) + " años")  # ✓ Correcto

:::
<!-- {code-cell} ipython3 -->

### Tabla de Funciones de Conversión

| Función | Convierte a | Ejemplo |
|----------|-------------|---------|
| `int()` | Entero | `int("42")` → `42` |
| `float()` | Flotante | `float("3.14")` → `3.14` |
| `str()` | String | `str(42)` → `"42"` |
| `bool()` | Booleano | `bool(1)` → `True` |

### Para practicar

::::{exercise}
:label: ej-f-conversion-error

Este programa termina con un error. ¿Cuál? ¿Por qué? Corregilo.

% hijitus: no
``` python
edad = input("¿Cuántos años tenés? ")
print("El año que viene vas a tener", edad + 1)
```
<!-- python -->

::::
<!-- {exercise} -->

::::{solution} ej-f-conversion-error
:class: dropdown

``` text
TypeError: can only concatenate str (not "int") to str
```
<!-- text -->

`input()` siempre devuelve un texto, aunque se escriban números. `edad + 1`
intenta sumar un texto y un número, y Python no sabe hacerlo. Hay que convertir:

% hijitus: entrada 20
``` python
edad = int(input("¿Cuántos años tenés? "))
print("El año que viene vas a tener", edad + 1)
```
<!-- python -->

::::
<!-- {solution} ej-f-conversion-error -->

::::{exercise}
:label: ej-f-conversiones

Predecí el resultado:

``` python
print(int("42") + 1)
print("42" + "1")
print(int(3.9))
print(float("2.5") * 2)
print(str(10) + "0")
```
<!-- python -->

::::
<!-- {exercise} -->

::::{solution} ej-f-conversiones
:class: dropdown

``` text
43
421
3
5.0
100
```
<!-- text -->

Con dos textos, `+` los **pega**. `int(3.9)` da `3`: corta la parte decimal, no
redondea.

::::
<!-- {solution} ej-f-conversiones -->

---

(errores-comunes)=
## Errores Comunes

:::{tip} ¡No te asustes con los errores!

Los errores son **normales** y **buenos** (sí, leíste bien). Son la forma que
tiene Python de decirte: "Hey, acá hay algo que no entendí".

Incluso los programadores con años de experiencia cometen errores TODO el
tiempo. La diferencia es que saben leerlos y corregirlos rápido. ¡Vos también
vas a aprender! Si no recordás cómo se lee un mensaje de error, volvé a
{ref}`leer-errores`.

:::
<!-- {tip} ¡No te asustes con los errores! -->

### 1. Usar una variable sin inicializarla

:::::{grid} 1 1 2 2

::::{grid-item-card} ✗ Error común

% hijitus: no
``` python
print(total)  # NameError: name 'total' is not defined
```
<!-- python -->

**¿Por qué falla?**
Python no sabe qué es `total`. Es como si le preguntaras a alguien "¿cuánto vale
X?", sin haberle dicho antes qué es X. ({ref}`creacion-variables`)

:::{danger}

**Error que verás:**
```
NameError: name 'total' is not defined
```

:::
<!-- {danger} -->

::::
<!-- {grid-item-card} ✗ Error común -->

::::{grid-item-card} ✓ Solución

``` python
total = 0  # Primero la creamos
print(total)  # Ahora sí podemos usarla
```
<!-- python -->

**¿Por qué funciona?**
Primero le decimos a Python "existe una variable llamada `total` y vale 0",
**después** la usamos.

:::{tip}

**Regla de oro:** Siempre inicializá tus variables antes de usarlas.

:::
<!-- {tip} -->

::::
<!-- {grid-item-card} ✓ Solución -->

:::::
<!-- {grid} 1 1 2 2 -->

### 2. Confundir `=` con `==` 

:::::{grid} 1 1 2 2

::::{grid-item-card} ✗ Error común

``` python
edad = 20
edad = 18    # Quería preguntar si edad es 18...
print(edad)  # Muestra: 18 (¡la cambiamos!)
```
<!-- python -->

**¿Por qué falla?** ¡Nos faltó uno!
`=` es para **asignar** (guardar un valor)  
`==` es para **comparar** (verificar si son iguales)

::::
<!-- {grid-item-card} ✗ Error común -->

::::{grid-item-card} ✓ Solución

``` python
edad = 20
print(edad == 18)  # Pregunta: muestra False
print(edad)        # edad sigue valiendo 20
```
<!-- python -->

**Memotécnica:**
- `=` → un solo igual → **guardar** (asignar).
- `==` → doble igual → **preguntar** "¿son iguales?".

::::
<!-- {grid-item-card} ✓ Solución -->

:::::
<!-- {grid} 1 1 2 2 -->

### 3. Olvidar convertir `input()` a número 

:::::{grid} 1 1 2 2

::::{grid-item-card} ✗ Error común

% hijitus: entrada 5
``` python
numero = input("Ingrese un número: ")
# Usuario ingresa: 5
# numero = "5"  (¡es texto!)

resultado = numero * 2
print(resultado)  # Muestra: 55 (WTF)
```
<!-- python -->

**¿Por qué pasa esto?**
`input()` **siempre** devuelve texto (string).  
`"5" * 2` repite el texto 2 veces → `"55"`

::::
<!-- {grid-item-card} ✗ Error común -->

::::{grid-item-card} ✓ Solución

Hacer la {ref}`conversion-tipos`
% hijitus: entrada 5
``` python
numero = input("Ingrese un número: ")
numero = int(numero)  # Convertir a int
# Ahora numero = 5 (número)

resultado = numero * 2
print(resultado)  # Muestra: 10 ✓
```
<!-- python -->

**O todo junto:**
% hijitus: entrada 5
``` python
numero = int(input("Ingrese un número: "))
```
<!-- python -->

::::
<!-- {grid-item-card} ✓ Solución -->

:::::
<!-- {grid} 1 1 2 2 -->

### 4. División por cero

Matemáticamente, dividir por cero es indefinido. En programación, intentar
hacerlo provoca un error inmediato que detiene el programa
(`ZeroDivisionError`). Siempre debés asegurarte de que el divisor no sea cero
antes de dividir.

% hijitus: no
``` python
divisor = 0
resultado = 10 / divisor  # ✗ ZeroDivisionError: division by zero
```
<!-- python -->

En el {ref}`capítulo 2 <condicionales>` vas a ver cómo hacer que el programa
compruebe el divisor antes de dividir.

### 5. Espacios de más al comienzo de la línea

Python usa los espacios al comienzo de una línea (la {term}`indentación`) para
saber qué instrucciones van juntas. En este capítulo todas las instrucciones van
una debajo de la otra, **sin espacios delante**. Un espacio de más alcanza para
que el programa no se ejecute:

% hijitus: no
``` python
nombre = "Ana"
    print(nombre)  # ✗ IndentationError: unexpected indent
```
<!-- python -->

``` python
nombre = "Ana"
print(nombre)  # ✓ Correcto
```
<!-- python -->

En el {ref}`capítulo 2 <condicionales>` vas a ver cuándo sí hay que indentar:
para indicar qué instrucciones dependen de una decisión o se repiten en un
{term}`lazo`.

---

(buenas-practicas)=
## Buenas Prácticas

Las buenas prácticas son años de experiencia condensados. Aunque no las
evaluaremos explícitamente en el examen, seguirlas te ayudará mucho.

Están detalladas en [Cuestiones de estilo](../extras/G_estilo.md), pero acá
están las más importantes:

### 1. Nombres Descriptivos

Según la regla {ref}`0x0001h`, usá nombres que describan claramente el
propósito:

:::{code-cell} ipython3

# ✗ Poco descriptivo
x = 25
y = 1.75

# ✓ Descriptivo
edad = 25
altura_metros = 1.75

:::
<!-- {code-cell} ipython3 -->

El código debe ser evidente a simple vista con respecto a lo que tiene que
hacer. Históricamente, los nombres de las variables no podían tener más de ocho
caracteres, y uno tenía que ser muy creativo.

Pero ojo, sin tirar todo por la borda, que la variable
`variable_que_usamos_para_la_altura_en_metros` es igual de mal que usar `x`.

### 2. Inicializar Variables

Según la regla {ref}`0x0003h`, inicializá siempre las variables, no solo porque
necesitamos tener un valor conocido, sino porque es necesario para crearla.

:::{code-cell} ipython3

# ✓ Correcto
contador = 0
suma_total = 0
nombre = ""

:::
<!-- {code-cell} ipython3 -->

Esto en parte porque las variables se crean al ser inicializada y porque en
algunos casos, nos podemos encontrar con que las mismas contienen algo que no
esperamos.

### 3. Espaciado en Operadores

Según la regla {ref}`0x0004h`, usá espacios alrededor de operadores:

% hijitus: no
:::{code-cell} ipython3

# ✗ Difícil de leer
resultado=base*altura+10

# ✓ Fácil de leer
resultado = base * altura + 10

:::
<!-- {code-cell} ipython3 -->

Esto es simplemente para hacer de la lectura del código más fácil, en especial
cuando el profe tiene que revisar cientos de entregas una atrás de otra :-D.

### 4. Comentarios Útiles

Los comentarios deben explicar **por qué**, no **qué**:

:::{code-cell} ipython3

# Comentario obvio
edad = 18  # Asigna 18 a edad

# ✓ Comentario útil
edad = 16  # Edad mínima para votar en Argentina

:::
<!-- {code-cell} ipython3 -->

### 5. Usar variables para valores fijos

Los valores fijos en el medio de una operación compleja se llaman "números
mágicos" y dificultan la lectura. La convención es usar `MAYÚSCULAS`.

:::{code-cell} ipython3

# ✓ Constantes en MAYÚSCULAS
TASA_IVA = 0.21
MAX_INTENTOS = 3
PI = 3.14159

precio_sin_iva = 100
precio_con_iva = precio_sin_iva * (1 + TASA_IVA)

:::
<!-- {code-cell} ipython3 -->

---

## Ejercicios

Del [banco de enunciados](https://ingcom-unrn.github.io/enunciados-python/):

1. [Los ejercicios del capítulo
   1](https://ingcom-unrn.github.io/enunciados-python/guias/capitulo-1.html),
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


## Resumen
Antes de terminar, repasemos todo lo que aprendiste en este capítulo con un mapa
visual:

:::{mermaid}

mindmap
  root((Fundamentos<br/>Python))
    Variables
      Nombres descriptivos
      Inicialización
      Reasignación
    Tipos de Datos
      int números enteros
      float números decimales
      str texto
      bool True/False
    Operadores
      Aritméticos
        + - * /
        // % **
      Comparación
        == != > < >= <=
      Lógicos
        and or not
    Entrada/Salida
      input lectura
      print salida
      Conversión de tipos

:::
<!-- {mermaid} -->

:::::{grid} 1 1 2 2

::::{grid-item-card} Variables

Son "cajas" con nombres donde guardamos información.
``` python
edad = 18
nombre = "Ana"
```
<!-- python -->

::::
<!-- {grid-item-card} Variables -->

::::{grid-item-card} Tipos de Datos

Diferentes "sabores" de información.
``` python
int:   42
float: 3.14
str:   "Hola"
bool:  True
```
<!-- python -->

::::
<!-- {grid-item-card} Tipos de Datos -->

::::{grid-item-card} Operadores

Herramientas para hacer cálculos y comparaciones.
% hijitus: no
``` python
5 + 3       # → 8
edad >= 18  # → True
a and b     # → combina
```
<!-- python -->

::::
<!-- {grid-item-card} Operadores -->

::::{grid-item-card} E/S

Interactuamos con el usuario.
% hijitus: entrada Ana
``` python
nombre = input("Nombre: ")
print(f"Hola {nombre}")
```
<!-- python -->

::::
<!-- {grid-item-card} E/S -->

:::::
<!-- {grid} 1 1 2 2 -->

:::{tip} Checklist de lo aprendido:

Marcá lo que ya dominás:

- [ ] Crear y usar variables con nombres descriptivos
- [ ] Distinguir entre `int`, `float`, `str` y `bool`
- [ ] Usar operadores aritméticos (+, -, *, /, //, %, **)
- [ ] Comparar valores con ==, !=, >, <, >=, <=
- [ ] Combinar condiciones con and, or, not
- [ ] Leer entrada del usuario con `input()`
- [ ] Mostrar salida con `print()` y f-strings
- [ ] Convertir entre tipos con `int()`, `float()`, `str()`
- [ ] Identificar y corregir errores comunes

Si marcaste todo, ¡estás listo para el próximo capítulo! 

:::
<!-- {tip} Checklist de lo aprendido: -->

---

### ¿Qué sigue? 

Estos fundamentos son los ladrillos de una casa: **todo** lo que construyas se
apoya en ellos. En el próximo capítulo aprenderás **cómo hacer que tu programa
tome decisiones** usando `if`, `elif` y `else`.

:::{mermaid}

graph LR
    A[Capítulo 1<br/>Fundamentos] --> B[Capítulo 2<br/>Condicionales]
    B --> C[Capítulo 3<br/>Lazos]
    C --> D[Capítulo 4<br/>Listas]

    style A fill:#c8e6c9,stroke:#2e7d32,stroke-width:3px
    style B fill:#fff9c4,stroke:#f57f17
    style C fill:#e1f5fe,stroke:#0277bd
    style D fill:#f3e5f5,stroke:#7b1fa2

:::
<!-- {mermaid} -->

:::{important} Practica, practica, practica

**La programación NO se aprende leyendo, se aprende HACIENDO.**

No pases al siguiente capítulo hasta que puedas:
1. Resolver **todos** los ejercicios sin mirar las soluciones.
2. Explicarle a alguien más qué es una variable.
3. Escribir un programa simple de entrada → procesamiento → salida sin ayuda.

**Recordá:** Los mejores programadores del mundo no llegaron ahí por ser genios,
sino por **practicar constantemente**. Cada error que cometas hoy es una lección
que no olvidarás mañana.

¡Vamos Manaos!

:::
<!-- {important} Practica, practica, practica -->


---

(glosario-fundamentos)=
## Glosario

:::{glossary}

Variable
: Espacio en memoria con un nombre que almacena un valor. Ejemplo: `edad = 25`. Las variables pueden cambiar de valor durante la ejecución del programa.

Tipo de dato
: Categoría que define qué clase de información puede almacenar una {term}`variable` y qué operaciones se pueden hacer con ella. Los tipos básicos son {term}`int<Entero>`, {term}`float<Flotante>`, {term}`str<Cadena>` y {term}`bool<Booleano>`.

Entero
: El {term}`Tipo de dato` `int` se utiliza para números enteros (sin decimales). Ejemplos: `42`, `-17`, `0`.

Flotante
: El {term}`Tipo de dato` `float` se utiliza para números con decimales. Ejemplos: `3.14`, `-0.5`, `2.0`.

Cadena
: El {term}`Tipo de dato` `str` se utiliza para texto. Se escribe entre comillas simples o dobles. Ejemplos: `"Hola"`, `'Python'`.

Booleano
: El {term}`Tipo de dato` `bool` que representa valores de verdad: `True` (verdadero) o `False` (falso).

Operador
: Símbolo que realiza una operación sobre uno o más valores. Ejemplos: `+` (suma), `-` (resta), `==` (igual a), `and` (y lógico).

Expresión
: Combinación de valores, variables y {term}`operadores <operador>` que Python puede evaluar para producir un resultado. Ejemplos: `2 + 3`, `edad >= 18`.

Asignación
: Acción de guardar un valor en una {term}`variable` usando el operador `=`. Ejemplo: `x = 10`.

Literal
: Valor escrito directamente en el código. Ejemplos: `42`, `3.14`, `"texto"`, `True`.

Comentario
: Texto en el código que Python ignora, usado para explicar. Se escribe con `#`.

input()
: Función que pide datos al usuario. Siempre devuelve una {term}`Cadena`.

print()
: Función que muestra información en la pantalla. Puede mostrar múltiples valores separados por comas.

f-string
: {term}`Cadena` que permite insertar valores de variables usando `f"..."` y llaves `{}`. Ejemplo: `f"Hola {nombre}"`.

Cast
: Conversión explícita del {term}`tipo de dato` de una variable a otro. Funciones: `int()`, `float()`, `str()`, `bool()`.

Concatenación
: Unir dos o más {term}`cadenas <Cadena>` usando el operador `+`.

Precedencia
: Orden en que Python evalúa los {term}`operadores <Operador>` en una {term}`expresión`.

Palabra reservada
: Palabra especial del lenguaje que tiene un significado fijo y no puede usarse como nombre de {term}`variable` (ej. `if`, `for`).

Pythonic
: Estilo de programación que explota las características idiomáticas y la filosofía de diseño del lenguaje Python para producir código legible, conciso y eficiente.

snake_case
: Convención de nombres donde las palabras se separan con guiones bajos y todo va en minúsculas (ej. `nombre_completo`).

Sintaxis
: Reglas formales que definen la estructura válida del código. Un error de sintaxis impide la ejecución.

Semántica
: Significado y lógica de las instrucciones. Un error semántico permite que el programa corra pero haga algo incorrecto.

Inmutabilidad de strings
: Propiedad de los strings que impide modificarlos una vez creados; para cambiarlos hay que crear uno nuevo.

Truthy y Falsy
: Valores que Python evalúa como verdaderos o falsos en contextos booleanos (ej. `0` es Falsy, `1` es Truthy).

Tiempo de ejecución
: Momento en el que el programa está corriendo.

:::
<!-- {glossary} -->

% deckard export apunte: inicio (generado: no editar a mano)
:::{seealso} Ejercicios para practicar

- **[Variables y
  asignación](https://ingcom-unrn.github.io/enunciados-python/consignas/variables/tema-variables.html)**:
  2 ejercicios en el banco de enunciados.
  - [Variable no
    definida](https://ingcom-unrn.github.io/enunciados-python/consignas/variables/depurar-variable-no-definida.html)
    · B3 · ~10 min
  - [Intercambio de
    valores](https://ingcom-unrn.github.io/enunciados-python/consignas/variables/escritorio-intercambio-de-valores.html)
    · B3 · ~10 min
- **[Tipos de
  datos](https://ingcom-unrn.github.io/enunciados-python/consignas/tipos/tema-tipos.html)**:
  1 ejercicios en el banco de enunciados.
  - [Modificación de
    string](https://ingcom-unrn.github.io/enunciados-python/consignas/tipos/depurar-modificacion-de-string.html)
    · B3 · ~10 min
- **[Entrada y
  salida](https://ingcom-unrn.github.io/enunciados-python/consignas/entrada_salida/tema-entrada_salida.html)**:
  3 ejercicios en el banco de enunciados.
  - [Multiplicar dos
    números](https://ingcom-unrn.github.io/enunciados-python/consignas/entrada_salida/multiplicar-dos-numeros.html)
    · B3 · ~10 min
  - [Saludo
    simple](https://ingcom-unrn.github.io/enunciados-python/consignas/entrada_salida/parsons-saludo-simple.html)
    · B3 · ~10 min
  - [Suma de dos
    números](https://ingcom-unrn.github.io/enunciados-python/consignas/entrada_salida/suma-dos-numeros.html)
    · B3 · ~10 min
- **[Operadores y
  expresiones](https://ingcom-unrn.github.io/enunciados-python/consignas/operadores/tema-operadores.html)**:
  6 ejercicios en el banco de enunciados.
  - [Operaciones
    aritméticas](https://ingcom-unrn.github.io/enunciados-python/consignas/operadores/escritorio-operaciones-aritmeticas.html)
    · B3 · ~10 min
  - [Área de
    rectángulo](https://ingcom-unrn.github.io/enunciados-python/consignas/operadores/parsons-area-de-rectangulo.html)
    · B3 · ~10 min
  - [Calcular
    promedio](https://ingcom-unrn.github.io/enunciados-python/consignas/operadores/parsons-calcular-promedio.html)
    · B3 · ~10 min
  - [Sumar dos
    números](https://ingcom-unrn.github.io/enunciados-python/consignas/operadores/parsons-sumar-dos-numeros.html)
    · B3 · ~10 min
  - [Precio final con
    IVA](https://ingcom-unrn.github.io/enunciados-python/consignas/operadores/precio-con-iva.html)
    · B3 · ~10 min
- **[Conversiones de
  tipo](https://ingcom-unrn.github.io/enunciados-python/consignas/conversiones/tema-conversiones.html)**:
  2 ejercicios en el banco de enunciados.
  - [Error de
    tipo](https://ingcom-unrn.github.io/enunciados-python/consignas/conversiones/depurar-error-de-tipo.html)
    · B3 · ~10 min
  - [Concatenación de tipos
    incompatibles](https://ingcom-unrn.github.io/enunciados-python/consignas/conversiones/depurar-concatenacion-de-tipos-incompatibles.html)
    · B3 · ~10 min

Desde la página de cada ejercicio, «▶ Abrir en hijitus» lo abre en
[hijitus](https://ingcom-unrn.github.io/hijitus/), el entorno del curso:
ahí lo resolvés en texto o con bloques, y lo ejecutás y depurás paso a paso.

:::
<!-- {seealso} Ejercicios para practicar -->
% deckard export apunte: fin
