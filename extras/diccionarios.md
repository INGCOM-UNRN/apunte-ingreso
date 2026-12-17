---
title: Diccionarios
short_title: Diccionarios
subtitle: Guardar datos con nombre propio.
---

(diccionarios)=
# Diccionarios

Las listas guardan datos **en orden** y se consultan por posición: el primero,
el segundo, el último. Muchas veces, sin embargo, lo natural es buscar un dato
por **un nombre**: la nota de Bruno, el precio del pan, cuántas veces aparece la
letra `a`. Para eso Python tiene los **diccionarios**.

:::{note} Antes de empezar

Este apéndice supone que ya leíste los capítulos {ref}`2 <control-flujo>` y
{ref}`3 <lazos-capitulo>` (`if`, `for`, `in`) y el {ref}`capítulo 4 <estructuras-datos>` (listas). Las funciones del {ref}`capítulo 5 <funciones>`
aparecen recién en la sección {ref}`dict-funciones`.

La lista completa de métodos de los diccionarios, para consultar, está en el
{ref}`Apéndice F <referencia-dict>`.

:::
<!-- {note} Antes de empezar -->

## ¿Por qué otra estructura?

Supongamos que hay que guardar las notas de un parcial. Con lo que ya sabés, una
opción es usar dos listas, donde la posición une cada nombre con su nota:

``` python
nombres = ["Ana", "Bruno", "Carla"]
notas = [9, 7, 8]

# ¿Qué nota sacó Bruno?
posicion = nombres.index("Bruno")
print(notas[posicion])  # 7
```
<!-- python -->

Funciona, pero tiene problemas:

- Para consultar una nota hay que buscar primero la posición del nombre.
- Si se agrega o se borra un nombre en una lista y no en la otra, los datos
  quedan desparejos sin ningún aviso.
- El código no dice que `nombres[0]` y `notas[0]` van juntos: hay que saberlo.

Con un diccionario, cada nota queda pegada a su nombre:

``` python
notas = {"Ana": 9, "Bruno": 7, "Carla": 8}

print(notas["Bruno"])  # 7
```
<!-- python -->

(dict-crear)=
## Crear un diccionario

Un diccionario es una colección de pares **clave: valor**, entre llaves y
separados por comas:

``` python
notas = {"Ana": 9, "Bruno": 7, "Carla": 8}
#        ^^^^^  ^
#        clave  valor
```
<!-- python -->

- La **clave** es el nombre con el que se busca. En este apunte casi siempre va
  a ser un texto.
- El **valor** es el dato asociado. Puede ser de cualquier tipo: un número, un
  texto, un booleano o incluso una lista.
- Las claves son **únicas**: no puede haber dos `"Ana"` en el mismo diccionario.

Igual que con las listas, la variable no contiene el diccionario sino una
referencia a él:

:::{dibu}
:label: fig-dict-notas
:caption: La variable notas refiere a un diccionario con tres pares. Cada clave tiene su valor al lado.
:align: center
type: object_heap
variant: python
zones: false
frames:
  - function: "<módulo>"
    vars:
      - {name: notas, ref: D}
objects:
  - id: D
    type: dict
    fields:
      - {name: "'Ana'", value: 9}
      - {name: "'Bruno'", value: 7}
      - {name: "'Carla'", value: 8}

:::
<!-- {dibu} -->

Para escribir un diccionario largo, conviene un par por renglón:

``` python
precios = {
    "pan": 1200,
    "leche": 950,
    "yerba": 3400,
}
```
<!-- python -->

Un diccionario vacío se escribe con las llaves solas:

``` python
inventario = {}
print(len(inventario))  # 0
```
<!-- python -->

:::{warning} `{}` es un diccionario, no un set

Los sets del {ref}`capítulo 4 <estructuras-datos>` también usan llaves, pero
`{}` vacío es siempre un diccionario. Un set vacío se crea con `set()`.

:::
<!-- {warning} `{}` es un diccionario, no un set -->

(dict-consultar)=
## Consultar un valor

Se escribe la clave entre corchetes, como un índice de lista pero con el nombre
en lugar de la posición:

``` python
precios = {"pan": 1200, "leche": 950, "yerba": 3400}

print(precios["pan"])    # 1200
print(precios["yerba"])  # 3400
```
<!-- python -->

Si la clave no existe, el programa se detiene con un error:

% hijitus: no
``` python
print(precios["café"])  # ✗ KeyError: 'café'
```
<!-- python -->

El mensaje `KeyError` dice cuál es la clave que no se encontró. Hay dos formas
de evitarlo.

**1. Preguntar antes con `in`.** Con un diccionario, `in` pregunta si existe una
**clave**:

% hijitus: no
``` python
producto = input("¿Qué producto buscás? ")

if producto in precios:
    print(f"El {producto} cuesta {precios[producto]}")
else:
    print(f"No tenemos {producto}")
```
<!-- python -->

**2. Usar `get()`.** El método `get()` devuelve el valor si la clave existe y,
si no, el valor que se le indica como segundo dato:

% hijitus: no
``` python
print(precios.get("pan", 0))   # 1200
print(precios.get("café", 0))  # 0: no existe, devuelve el valor indicado
```
<!-- python -->

:::{important} `in` busca entre las claves

`"pan" in precios` es `True`, pero `1200 in precios` es `False`: el `1200` es un
valor, no una clave.

:::
<!-- {important} `in` busca entre las claves -->

(dict-modificar)=
## Agregar, modificar y borrar

La misma instrucción sirve para agregar un par nuevo o para cambiar el valor de
uno que ya existe:

``` python
precios = {"pan": 1200, "leche": 950}

precios["yerba"] = 3400   # "yerba" no existía: se agrega
precios["pan"] = 1300     # "pan" ya existía: se reemplaza su valor

print(precios)  # {'pan': 1300, 'leche': 950, 'yerba': 3400}
```
<!-- python -->

Como las claves son únicas, asignar a una clave existente **reemplaza** el valor
anterior: nunca quedan dos `"pan"`.

Para borrar un par se usa `del`:

% hijitus: no
``` python
del precios["leche"]
print(precios)  # {'pan': 1300, 'yerba': 3400}
```
<!-- python -->

`del` con una clave que no existe también produce un `KeyError`, así que vale el
mismo cuidado que al consultar.

(dict-recorrer)=
## Recorrer un diccionario

Un `for` sobre un diccionario recorre sus **claves**, en el orden en que se
agregaron:

``` python
notas = {"Ana": 9, "Bruno": 7, "Carla": 8}

for nombre in notas:
    print(nombre, "sacó", notas[nombre])
```
<!-- python -->

Cuando se necesitan la clave y el valor a la vez, el método `items()` entrega
los dos juntos, en dos variables, como `enumerate()` en el {ref}`capítulo 3 <for-lazos>`:

% hijitus: no
``` python
for nombre, nota in notas.items():
    print(nombre, "sacó", nota)
```
<!-- python -->

`len()` dice cuántos pares tiene el diccionario:

% hijitus: no
``` python
print(len(notas))  # 3
```
<!-- python -->

## Patrones con diccionarios

Los patrones del {ref}`capítulo 3 <while-acumulador>` (acumulador, contador,
máximo) se aplican igual, pero ahora con **un acumulador o un contador por
clave**.

### Contar cuántas veces aparece cada cosa

Para contar cada letra de una frase, la clave es la letra y el valor es cuántas
veces apareció:

```{code-block} python
:linenos:
frase = "la casa amarilla"
cuenta = {}

for letra in frase:
    if letra != " ":
        if letra in cuenta:
            cuenta[letra] = cuenta[letra] + 1   # ya la vimos: sumamos 1
        else:
            cuenta[letra] = 1                   # primera vez: empieza en 1

print(cuenta)  # {'l': 3, 'a': 6, 'c': 1, 's': 1, 'm': 1, 'r': 1, 'i': 1}

```
<!-- {code-block} python -->

El `if` es necesario porque la primera vez que aparece una letra todavía no hay
un contador para ella. Con `get()` se escribe más corto, porque devuelve `0` si
la letra todavía no está:

% hijitus: no
``` python
for letra in frase:
    if letra != " ":
        cuenta[letra] = cuenta.get(letra, 0) + 1
```
<!-- python -->

### Acumular por categoría

Un acumulador por clave suma los gastos de cada categoría, leyendo hasta que se
ingrese `fin`:

% hijitus: entrada comida 1500 fin
```{code-block} python
:linenos:
gastos = {}

categoria = input("Categoría (o fin): ")
while categoria != "fin":
    monto = float(input("Monto: "))
    gastos[categoria] = gastos.get(categoria, 0) + monto
    categoria = input("Categoría (o fin): ")

for categoria, total in gastos.items():
    print(f"{categoria}: {total}")

```
<!-- {code-block} python -->

### Buscar la clave con el valor más alto

El patrón del máximo guarda, además del mejor valor, **de quién es**:

```{code-block} python
:linenos:
notas = {"Ana": 9, "Bruno": 7, "Carla": 10}

mejor_nombre = ""
mejor_nota = -1

for nombre, nota in notas.items():
    if nota > mejor_nota:
        mejor_nota = nota
        mejor_nombre = nombre

print(f"La mejor nota es de {mejor_nombre}: {mejor_nota}")

```
<!-- {code-block} python -->

### Una lista como valor

El valor puede ser una lista. Así se guardan todas las notas de cada estudiante:

```{code-block} python
:linenos:
notas = {
    "Ana": [9, 8, 10],
    "Bruno": [7, 6],
}

notas["Bruno"].append(9)  # agrega una nota a la lista de Bruno
print(notas["Bruno"])     # [7, 6, 9]

for nombre, lista in notas.items():
    print(nombre, "tiene", len(lista), "notas")

```
<!-- {code-block} python -->

:::{dibu}
:label: fig-dict-lista-valor
:caption: El diccionario `notas` asocia cada clave a una referencia a su propia lista en memoria.
:align: center
type: object_heap
variant: python
zones: false
frames:
  - function: "<módulo>"
    vars:
      - {name: notas, ref: D}
objects:
  - id: D
    type: dict
    fields:
      - {name: "'Ana'", ref: L1}
      - {name: "'Bruno'", ref: L2}
  - {id: L1, type: list, items: [9, 8, 10]}
  - {id: L2, type: list, items: [7, 6, 9]}

:::
<!-- {dibu} -->

(dict-funciones)=
## Diccionarios y funciones

Un diccionario se pasa a una función como cualquier otro valor. Como es mutable,
igual que una lista, si la función lo modifica el cambio se ve afuera (ver
{ref}`referencias y memoria <referencias-memoria>` en el capítulo 4).

```{code-block} python
:linenos:
def promedio_general(notas):
    """Devuelve el promedio de todas las notas del diccionario."""
    suma = 0
    for nota in notas.values():
        suma = suma + nota
    return suma / len(notas)


notas = {"Ana": 9, "Bruno": 7, "Carla": 8}
print(promedio_general(notas))  # 8.0

```
<!-- {code-block} python -->

`values()` recorre sólo los valores, sin las claves.

## Errores comunes

**1. Consultar una clave que no existe.** Produce `KeyError`. Preguntá antes con
`in` o usá `get()`.

**2. Buscar un valor con `in`.** `in` busca entre las claves. Para preguntar por
un valor: `9 in notas.values()`.

**3. Esperar que una clave repetida agregue otro par.** Asignar a una clave
existente reemplaza el valor:

``` python
notas = {"Ana": 9}
notas["Ana"] = 4
print(notas)  # {'Ana': 4}: la nota 9 se perdió
```
<!-- python -->

**4. Agregar o borrar claves mientras se recorre el diccionario.** Python lo
impide:

% hijitus: no
``` python
for nombre in notas:
    del notas[nombre]  # ✗ RuntimeError: dictionary changed size during iteration
```
<!-- python -->

Cambiar el **valor** de una clave durante el recorrido sí se puede; lo que no se
puede es cambiar cuántas claves hay.

**5. Usar una lista como clave.** Las claves tienen que ser valores que no
cambian, como textos o números:

% hijitus: no
``` python
datos = {[1, 2]: "a"}  # ✗ TypeError
```
<!-- python -->

El mensaje dice `unhashable type: 'list'`: una lista puede cambiar, y por eso no
sirve como clave.

## ¿Lista o diccionario?

| Pregunta | Lista | Diccionario |
| :-- | :-- | :-- |
| ¿Cómo se busca un dato? | Por posición: `notas[0]` | Por clave: `notas["Ana"]` |
| ¿Importa el orden? | Sí, es lo que la define | Se conserva el orden de inserción, pero se busca por clave |
| ¿Puede haber repetidos? | Sí | Las claves no; los valores sí |
| ¿Cuándo conviene? | Una secuencia de datos del mismo tipo: temperaturas del día, números leídos | Datos con nombre: precios por producto, cantidad por letra, notas por estudiante |

Si te encontrás manteniendo dos listas «paralelas» unidas por la posición,
probablemente necesitás un diccionario.

## Ejercicios

:::{exercise}
:label: ej-dict-stock

Partí de `stock = {"lapiz": 10, "goma": 3, "regla": 0}`. Escribí un programa que
pida el nombre de un artículo y muestre cuántas unidades hay, o `No existe ese
artículo` si no está en el diccionario.

:::
<!-- {exercise} -->

::::{solution} ej-dict-stock
:class: dropdown

% hijitus: entrada pan
```{code-block} python
:linenos:
stock = {"lapiz": 10, "goma": 3, "regla": 0}

articulo = input("Artículo: ")
if articulo in stock:
    print(f"Hay {stock[articulo]} unidades")
else:
    print("No existe ese artículo")

```
<!-- {code-block} python -->

::::
<!-- {solution} ej-dict-stock -->

:::{exercise}
:label: ej-dict-sin-stock

Con el mismo diccionario, mostrá los nombres de los artículos que tienen `0`
unidades.

:::
<!-- {exercise} -->

::::{solution} ej-dict-sin-stock
:class: dropdown

% hijitus: no
``` python
for articulo, cantidad in stock.items():
    if cantidad == 0:
        print(articulo)
```
<!-- python -->

::::
<!-- {solution} ej-dict-sin-stock -->

:::{exercise}
:label: ej-dict-vocales

Escribí una función `contar_vocales(texto)` que devuelva un diccionario con
cuántas veces aparece cada vocal en `texto`. Las vocales que no aparecen tienen
que estar con `0`.

Por ejemplo, `contar_vocales("hola mundo")` devuelve `{'a': 1, 'e': 0, 'i': 0,
'o': 2, 'u': 1}`.

:::
<!-- {exercise} -->

::::{solution} ej-dict-vocales
:class: dropdown

Como todas las vocales tienen que estar, el diccionario se arma primero con las
cinco en `0`, y después se recorre el texto:

```{code-block} python
:linenos:
def contar_vocales(texto):
    """Devuelve cuántas veces aparece cada vocal en texto."""
    cuenta = {"a": 0, "e": 0, "i": 0, "o": 0, "u": 0}
    for letra in texto:
        if letra in cuenta:
            cuenta[letra] = cuenta[letra] + 1
    return cuenta

```
<!-- {code-block} python -->

`letra in cuenta` sirve, a la vez, para saber si la letra es una vocal: las
únicas claves son las vocales.

::::
<!-- {solution} ej-dict-vocales -->

Resolvelos en [hijitus](https://ingcom-unrn.github.io/hijitus/) y probá cada uno
con más de un caso, incluido el diccionario vacío.

% deckard export apunte: inicio (generado: no editar a mano)
:::{seealso} Ejercicios para practicar

-
  **[Diccionarios](https://ingcom-unrn.github.io/enunciados-python/consignas/diccionarios/tema-diccionarios.html)**:
  1 ejercicios en el banco de enunciados.
  - [Error en
    diccionario](https://ingcom-unrn.github.io/enunciados-python/consignas/diccionarios/depurar-error-en-diccionario.html)
    · B3 · ~10 min

Desde la página de cada ejercicio, «▶ Abrir en hijitus» lo abre en
[hijitus](https://ingcom-unrn.github.io/hijitus/), el entorno del curso:
ahí lo resolvés en texto o con bloques, y lo ejecutás y depurás paso a paso.

:::
<!-- {seealso} Ejercicios para practicar -->
% deckard export apunte: fin
