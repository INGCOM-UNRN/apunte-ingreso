--- 
title: Estructuras de Datos - Listas, Cadenas y Sets
short_title: 4 - Listas, Cadenas y Sets
subtitle: Colecciones fundamentales en Python - Listas, cadenas como secuencias y conjuntos únicos
---

(estructuras-datos)=
# Estructuras de Datos: Listas, Cadenas y Sets

:::{note} En este capítulo
**Vas a poder:**
- Guardar muchos datos en una lista, consultarlos por posición y modificarlos.
- Recorrer listas con `for` y aplicarles los patrones del capítulo 3.
- Entender qué pasa en la memoria al asignar o copiar una lista.
- Usar lo que sabés de listas con cadenas, y sus métodos más comunes.
- Usar sets para quedarte con elementos únicos.

**Antes de empezar:** el {ref}`capítulo 3 <lazos-capitulo>`, sobre todo los lazos `for`.

**Tiempo estimado:** 5 a 7 horas.

Los diccionarios tienen su propio {ref}`Apéndice C <diccionarios>`; las tuplas y la lista completa de métodos de cadenas están en el {ref}`Apéndice F <referencia-tipos>`.
:::

## Introducción: Del Dato Individual a las Colecciones 

### ¿Por qué Necesitamos Estructuras de Datos?

Hasta ahora trabajaste con **una cosa a la vez**: un número, un texto, un booleano. Pero en la vida real, los datos raramente vienen solos; vienen en grupos, listas o conjuntos. Imaginate tener que manejar la información de cientos de usuarios. Sin estructuras de datos, tendrías que crear cientos de variables individuales, lo cual sería inmanejable. Las estructuras de datos nos permiten organizar y manipular estos conjuntos de información de manera eficiente.

::::{tip} Problema Real

**Sin estructuras de datos:**
```python
estudiante1 = "Ana"
estudiante2 = "Bruno"
estudiante3 = "Carlos"
estudiante4 = "Diana"
# ... ¿y si tenés 1000 estudiantes?
```

**Con estructuras de datos:**
```python
estudiantes = ["Ana", "Bruno", "Carlos", "Diana"]  # ¡Y podés agregar más!
```

¿Ves la diferencia? En lugar de 1000 variables sueltas, tenés **1 lista** ordenada que las contiene a todas.
::::

---

### Mapa del Capítulo

Este diagrama mental muestra las dos estructuras fundamentales que aprenderás en este capítulo: **listas** y **sets (conjuntos)**. Ambas son colecciones mutables, pero con características muy diferentes que las hacen ideales para distintos casos de uso.

```{mermaid}
mindmap
  root((Estructuras<br/>de Datos))
    **Listas**
      Creación y acceso
      Slicing avanzado
      Métodos principales
      Listas anidadas
      Iteración
    **Sets (Conjuntos)**
      Unicidad de elementos
      Operaciones de conjuntos
      Métodos de sets
      Frozen sets
      Comparaciones
```

::::{grid} 1 1 2 2

:::{card} Objetivos de Aprendizaje

**Al finalizar este capítulo podrás:**

✓ Crear y manipular listas eficientemente
✓ Aplicar slicing y comprensiones de listas
✓ Usar sets para elementos únicos
✓ Realizar operaciones de conjuntos (unión, intersección, diferencia)
✓ Elegir entre lista o set según el problema
:::

:::{card} Comparación Rápida

| Estructura | Mutable | Ordenada | Indexable | Única |
|------------|---------|----------|-----------|-------|
| **Lista**  | ✓      | ✓       | ✓        | ✗    |
| **Set**    | ✓      | ✗       | ✗        | ✓    |

**Lista**: Secuencia ordenada que permite duplicados  
**Set**: Colección desordenada de elementos únicos
:::

::::



```{mermaid}
graph TD
    A[Estructuras<br/>de Datos] --> B[LISTAS]
    A --> E[SETS]
    
    B --> B1[Mutables<br/>Ordenadas<br/>Indexables]
    E --> E1[Únicos<br/>No ordenadas<br/>Rápidas]

    style A fill:#e3f2fd
    style B fill:#c8e6c9
    style E fill:#ffccbc
```

---

### Analogía del Mundo Real 

Para entender mejor cómo funcionan las estructuras de datos, pensemos en cómo organizamos objetos físicos. La diferencia entre tener datos sueltos y tenerlos estructurados es como la diferencia entre llevar objetos en la mano o usar una mochila organizada.

:::::{grid} 1 1 2 2

::::{grid-item-card} Sin Estructuras
**Guardar cosas sueltas:**

Imaginate que tenés que llevar 50 cosas a la escuela. Sin una mochila, llevás:
- 1 cosa en la mano derecha.
- 1 cosa en la mano izquierda.
- 1 cosa en el bolsillo.
- ¿Y las otras 47?

**Código:**
```python
item1 = "lapiz"
item2 = "cuaderno"
item3 = "goma"
# ... imposible de manejar
```
::::

::::{grid-item-card} Con Estructuras
**Guardar cosas organizadas:**

Con una mochila (estructura), llevás:
- 50 cosas en **un solo lugar**.
- Organizadas y fáciles de encontrar.
- Podés agregar o sacar cosas.

**Código:**
```python
mochila = ["lapiz", "cuaderno", "goma", ...]
# ¡Fácil de manejar!
```
::::

:::::

---

### Comparación Visual: ¿Cuál Elegir?

Elegir la estructura correcta es clave para escribir código eficiente. Esta regla simplificada te ayuda a decidir entre lista y set.

:::{tip} Regla de Oro
- **¿Necesitás orden?** → Lista
- **¿Solo únicos?** → Set
- **¿Vas a buscar con `in` frecuentemente?** → Set (mucho más rápido)
- **¿Necesitás acceso por índice?** → Lista
:::

---

### Ejemplos del Mundo Real

:::::{grid} 1 1 2 2

::::{grid-item-card} Lista
**Lista de reproducción de Spotify**
```python
canciones = [
    "Bohemian Rhapsody",
    "Imagine",
    "Stairway to Heaven"
]
# Orden importa, puede haber duplicados
```
::::

::::{grid-item-card} Set
**Etiquetas únicas de un blog**
% chequeo: omitir
```python
tags = {"python", "tutorial", "datos"}
# No puede haber "python" dos veces
# Orden no importa
```
::::

:::::

**Más ejemplos prácticos:**

- **Lista**: Historial de navegación, pasos de un algoritmo, resultados de una búsqueda
- **Set**: Visitantes únicos de un sitio, palabras clave sin duplicados, elementos comunes entre grupos

¡Empecemos! 

---

(listas)= 
## Listas: Tu Colección Ordenada 

### ¿Qué es una Lista?

Una **lista** es la estructura de datos más versátil y utilizada en Python. Pensala como una **fila de cajitas** numeradas donde podés guardar cualquier tipo de objeto. Lo más importante de las listas es que son **ordenadas** (mantienen el orden en que ponés las cosas) y **mutables** (podés cambiarlas después de crearlas).

Características principales:
- **Ordenada:** Cada cosa tiene su posición (0, 1, 2…).
- **{term}`mutable`:** Podés cambiar, agregar o quitar elementos.
- **Versátil:** Puede contener cualquier tipo de dato.
- **Duplicados:** Puede tener elementos repetidos.

::::{tip} Analogía: Lista de Compras

Una lista de Python es como tu lista del supermercado:

```python
compras = ["pan", "leche", "huevos", "queso"]
```

- ✓ Está **ordenada** (pan es primero, queso último).
- ✓ Podés **tachar** cosas (eliminar elementos).
- ✓ Podés **agregar** más cosas (`append`).
- ✓ Podés tener “pan” dos veces si querés.

**En la vida real:** Escribís en papel.  
**En Python:** Usás corchetes `[]`.
::::

---

### Crear Listas: Tres Formas

Existen varias formas de crear listas en Python, cada una apropiada para diferentes situaciones. Podés crear listas vacías que llenarás después, listas con elementos iniciales, o incluso listas que contengan diferentes tipos de datos mezclados. La sintaxis básica usa corchetes `[]` para definir los elementos de la lista.

```{code-cell} ipython3
# 1. Lista vacía (para ir agregando después)
mi_lista = []
otra_vacia = list()  # Alternativa

# 2. Lista con elementos (lo más común)
numeros = [1, 2, 3, 4, 5]
frutas = ["manzana", "banana", "naranja"]
precios = [10.5, 20.0, 15.75]

# 3. Lista mixta (diferentes tipos)
mixta = [1, "dos", 3.0, True, ["lista", "dentro"]]
print(f"Una lista puede tener {len(mixta)} tipos diferentes!")
```

:::{note} Listas con Diferentes Tipos
Python es **flexible**. Una lista puede contener números, strings, booleanos, e incluso otras listas (listas anidadas).

**Tip:** En la práctica, generalmente usás un solo tipo por lista para que sea más fácil de procesar.
:::

**Lista en múltiples líneas (más legible):**

```{code-cell} ipython3
# Cuando la lista es larga, formato multi-línea
colores_arcoiris = [
    "rojo",      #
    "naranja",   #
    "amarillo",  #
    "verde",     #
    "azul",      #
    "añil",      #
    "violeta",   #
]  # ← Nota: coma final permitida (buena práctica)

print(f"El arcoíris tiene {len(colores_arcoiris)} colores")
```

### Acceso a Elementos: Los Índices 

Para trabajar con los elementos de una lista, necesitamos una forma de referirnos a cada uno de ellos. Python utiliza **índices**, que son números enteros que representan la posición de cada elemento.

#### La Regla del Índice 0

:::{danger} ¡IMPORTANTE!
En Python, **¡contamos desde 0!** No desde 1.

El **primer** elemento está en la posición **0**.
:::

::::{tip} Analogía: Los Pisos del Edificio

En algunos países, los edificios se numeran así:
- Planta Baja = Piso 0
- Primer Piso = Piso 1
- Segundo Piso = Piso 2

Python funciona igual:
```python
pisos = ["Lobby", "Oficinas", "Restaurant", "Gimnasio"]
#        índice 0    índice 1    índice 2      índice 3
```

Para llegar al Lobby (planta baja), pedís `pisos[0]`.
::::

---

#### Índices Positivos y Negativos

Además de contar desde el principio (`0`, `1`, `2`…), Python tiene una característica muy útil: permite contar desde el final hacia atrás usando números negativos. El `-1` es el último elemento, el `-2` el penúltimo, y así sucesivamente.

:::{dibu}
:label: fig-indices-lista
:caption: En la lista valores, 10 tiene índices 0 y −4, 20 tiene 1 y −3, 30 tiene 2 y −2, y 40 tiene 3 y −1.
:align: center
type: array
variant: python_sequence
kind: list
name: valores
values: [10, 20, 30, 40]
showNegativeIndices: true
:::
<!-- {dibu} fig-indices-lista -->

```{code-cell} ipython3
valores = [10, 20, 30, 40]

# Índices POSITIVOS (de izquierda a derecha)
print(f"Primer valor: {valores[0]}")   # 10
print(f"Segundo valor: {valores[1]}")  # 20
print(f"Tercer valor: {valores[2]}")   # 30
print(f"Cuarto valor: {valores[3]}")   # 40

print("\n" + "="*50 + "\n")

# Índices NEGATIVOS (de derecha a izquierda)
print(f"Último valor: {valores[-1]}")     # 40
print(f"Penúltimo: {valores[-2]}")        # 30
print(f"Antepenúltimo: {valores[-3]}")    # 20
print(f"Primero (con -4): {valores[-4]}")  # 10
```

:::{tip} ¿Cuándo usar índices negativos?
**Índices positivos:** Cuando sabés la posición exacta desde el inicio.  
**Índices negativos:** Cuando querés el último, penúltimo, etc. sin saber el tamaño de la lista.
:::

---

#### Comparación Visual

:::::{grid} 1 1 2 2

::::{grid-item-card} ✓ Índice Válido
```python
letras = ['A', 'B', 'C', 'D']
print(letras[0])  # 'A' ✓
print(letras[3])  # 'D' ✓
print(letras[-1]) # 'D' ✓
```

**Resultado:** ✓ Funciona perfecto
::::

::::{grid-item-card} ✗ Índice Fuera de Rango
```python
letras = ['A', 'B', 'C', 'D']
print(letras[4])   # ✗ Error
print(letras[100]) # ✗ Error
print(letras[-5])  # ✗ Error
```

**Resultado:** `IndexError: list index out of range`
::::

:::::

:::{danger} Error Común: Índice Fuera de Rango

Intentar acceder a un índice que no existe (por ejemplo, índice 5 en una lista de 2 elementos) causará un error `IndexError`. Siempre verificá el tamaño de la lista si no estás seguro.

```python
frutas = ["manzana", "banana"]
print(len(frutas))  # 2: los índices válidos son 0 y 1
print(frutas[5])    # ✗ IndexError: list index out of range
```

El mensaje `list index out of range` dice exactamente eso: el índice está fuera del rango de la lista.
:::

#### Para practicar

````{exercise}
:label: ej-e-indices
Con `numeros = [10, 20, 30, 40, 50]`, ¿qué muestra cada línea? Una de ellas termina con un error: ¿cuál, y qué dice?

```python
print(numeros[0])
print(numeros[-1])
print(numeros[2])
print(numeros[5])
```
````

````{solution} ej-e-indices
:class: dropdown

`10`, `50` y `30`. La última termina con `IndexError: list index out of range`: la lista tiene 5 elementos, así que los índices válidos van de `0` a `4` (o de `-1` a `-5`). El índice del último elemento siempre es `len(numeros) - 1`.
````

### Slicing: Cortar Rebanadas de la Lista

#### ¿Qué es Slicing?

A veces no querés un solo elemento, sino un grupo de ellos (un subconjunto). **Slicing** (rebanado) es la técnica para obtener una parte de la lista especificando dónde empezar y dónde terminar.

::::{tip} Analogía: Torta con 10 Rebanadas

Imaginate una torta con 10 rebanadas numeradas del 0 al 9:

```python
torta = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
```

**Slicing te permite decir:**
- “Dame las rebanadas 2 a 5” → `torta[2:5]` = `[2, 3, 4]`
- “Dame las primeras 3” → `torta[:3]` = `[0, 1, 2]`
- “Dame las últimas 2” → `torta[-2:]` = `[8, 9]`
- “Dame de 2 en 2” → `torta[::2]` = `[0, 2, 4, 6, 8]`
::::

El slicing crea una lista nueva con los elementos de la lista original en las posiciones que le indiquemos.

---

#### Sintaxis: `lista[inicio:fin:paso]`

La sintaxis completa de slicing tiene tres partes separadas por dos puntos: inicio, fin y paso. Todas son opcionales y tienen valores por defecto si se omiten.

:::{dibu}
:label: fig-corte-lista
:caption: El corte numeros[2:5] empieza en el índice 2 y termina antes del 5. El resultado es la lista con 2, 3 y 4.
:align: center
type: array
variant: python_sequence
kind: list
name: numeros
values: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
showBoundaries: true
slice: {start: 2, stop: 5}
:::
<!-- {dibu} fig-corte-lista -->

```{code-cell} ipython3
numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# 1. [inicio:fin] - desde inicio hasta fin-1 (¡el fin NO se incluye!)
print("Elementos [2:5]:", numeros[2:5])    # [2, 3, 4] (NO incluye el 5)

# 2. [inicio:] - desde inicio hasta el final
print("Elementos [5:]:", numeros[5:])      # [5, 6, 7, 8, 9]

# 3. [:fin] - desde el inicio hasta fin-1
print("Elementos [:4]:", numeros[:4])      # [0, 1, 2, 3]

# 4. [:] - copia toda la lista
print("Copia [:]:", numeros[:])            # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# 5. [inicio:fin:paso] - con incremento (saltos)
print("Cada 2 [::2]:", numeros[::2])       # [0, 2, 4, 6, 8]
print("Cada 3 [::3]:", numeros[::3])       # [0, 3, 6, 9]

# 6. Paso negativo - invertir
print("Invertido [::-1]:", numeros[::-1])  # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
```

:::{tip} Regla del Fin No Incluido
El {term}`índice` final **NO se incluye** en el slice. Esto es deliberado y matemático: `fin - inicio` te da exactamente la cantidad de elementos.

```python
lista[2:5]  # Tamaño = 5 - 2 = 3 elementos ✓ (índices 2, 3, 4)
```
:::

---

#### Ejemplos Prácticos de Slicing

Veamos cómo usar slicing en situaciones reales comunes, como obtener los primeros elementos, filtrar pares, o invertir una lista.

:::::{grid} 1 1 2 2

::::{grid-item-card} Primeros y Últimos
```python
numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Primeros 3
primeros = numeros[:3]
# [0, 1, 2]

# Últimos 3
ultimos = numeros[-3:]
# [7, 8, 9]

# Todos excepto primero y último
medio = numeros[1:-1]
# [1, 2, 3, 4, 5, 6, 7, 8]
```
::::

::::{grid-item-card} Pares e Impares
```python
numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Solo pares (empieza en 0, salta de 2)
pares = numeros[::2]
# [0, 2, 4, 6, 8]

# Solo impares (empieza en 1, salta de 2)
impares = numeros[1::2]
# [1, 3, 5, 7, 9]
```
::::

::::{grid-item-card} Invertir
```python
palabra = ['P', 'Y', 'T', 'H', 'O', 'N']

# Invertir con paso negativo
invertida = palabra[::-1]
# ['N', 'O', 'H', 'T', 'Y', 'P']

# Cada 2, pero al revés
salteada = palabra[::-2]
# ['N', 'H', 'Y']
```
::::

::::{grid-item-card} Copiar Lista
```python
original = [1, 2, 3, 4, 5]

# Copia superficial
copia = original[:]

copia[0] = 999
print(original)  # [1, 2, 3, 4, 5] ✓
print(copia)     # [999, 2, 3, 4, 5]
```
::::

:::::

---

#### Slicing con Índices Negativos

Podés combinar slicing con índices negativos para obtener partes relativas al final de la lista. Esto es muy útil cuando no sabés el largo exacto de la lista.

```{code-cell} ipython3
letras = ['A', 'B', 'C', 'D', 'E', 'F']
#         0    1    2    3    4    5     ← Índices positivos
#        -6   -5   -4   -3   -2   -1     ← Índices negativos

# Desde penúltimo hasta el final
print("[-2:]:", letras[-2:])      # ['E', 'F']

# Desde inicio hasta antepenúltimo
print("[:-2]:", letras[:-2])      # ['A', 'B', 'C', 'D']

# Desde antepenúltimo hasta penúltimo (sin incluir)
print("[-3:-1]:", letras[-3:-1])  # ['D', 'E']

# Últimos 4, cada 2
print("[-4::2]:", letras[-4::2])  # ['C', 'E']
```

:::{danger} Error Común: Orden Invertido

Si usás un inicio mayor que el fin con un paso positivo, obtendrás una lista vacía porque Python intenta ir hacia adelante y “se pasa” antes de empezar.

```{code-cell} ipython3
numeros = [0, 1, 2, 3, 4, 5]

# ✗ Esto da lista vacía (inicio > fin con paso positivo)
print("Mal [5:2]:", numeros[5:2])  # [] vacío

# ✓ Para ir hacia atrás, usá paso negativo
print("Bien [5:2:-1]:", numeros[5:2:-1])  # [5, 4, 3]
```

```{dibu}
:label: fig-corte-inverso
:caption: Con paso −1, el corte visita los índices 5, 4 y 3 en ese orden. Se detiene antes de incluir el índice 2.
:align: center
type: array
variant: python_sequence
kind: list
name: numeros
values: [0, 1, 2, 3, 4, 5]
slice: {start: 5, stop: 2, step: -1}
```

**Regla:** Si inicio > fin, necesitás paso negativo.
:::

---

#### Tabla de Referencia Rápida

| Sintaxis | Descripción | Ejemplo | Resultado |
|----------|-------------|---------|-----------|
| `[n]` | Elemento en posición n | `lst[2]` | Un elemento |
| `[n:m]` | Desde n hasta m-1 | `lst[1:4]` | `[lst[1], lst[2], lst[3]]` |
| `[n:]` | Desde n hasta el final | `lst[3:]` | Todo desde 3 |
| `[:m]` | Desde inicio hasta m-1 | `lst[:5]` | Primeros 5 |
| `[:]` | Copia completa | `lst[:]` | Toda la lista |
| `[::s]` | Cada s elementos | `lst[::2]` | Cada 2 |
| `[::-1]` | Invertida | `lst[::-1]` | Al revés |
| `[-n:]` | Últimos n | `lst[-3:]` | Últimos 3 |
| `[:-n]` | Todos menos últimos n | `lst[:-2]` | Sin últimos 2 |

#### Para practicar

````{exercise}
:label: ej-e-slicing
Con `numeros = [10, 20, 30, 40, 50]`, predecí:

```python
print(numeros[1:3])
print(numeros[:2])
print(numeros[::2])
```
````

````{solution} ej-e-slicing
:class: dropdown

```text
[20, 30]
[10, 20]
[10, 30, 50]
```

Como en `range`, el final del corte no se incluye: `[1:3]` toma los índices 1 y 2.
````

---

### Modificar Listas: El Poder de lo Mutable 

#### ¿Qué Significa Mutable?

La **mutabilidad** es la capacidad de un objeto de cambiar su estado o contenido después de haber sido creado. Las listas son mutables, lo que significa que podés alterar sus elementos sin crear una lista nueva.

::::{tip} Analogía: Lista de Papel vs Piedra

**Lista Python = Lista de papel:**
- Podés **tachar** cosas (eliminar).
- Podés **agregar** más cosas (`append`).
- Podés **cambiar** una cosa por otra (modificar).
- Es **flexible** y **editable**.

**Tupla Python = Texto en piedra:**
- Una vez escrito, **NO podés cambiar**.
- Es **{term}`inmutable`**. Las tuplas no son parte de este capítulo; si te interesan, están en el {ref}`Apéndice F <referencia-tuple>`.

% chequeo: omitir
```python
# Mutable (lista) - ✓ Podés cambiar
compras = ["pan", "leche"]
compras[0] = "facturas"  # ✓ Funciona

# Inmutable (tupla) - ✗ NO podés cambiar
coordenadas = (10, 20)
coordenadas[0] = 15  # ✗ ERROR: no se puede
```
::::

---

#### Formas de Modificar

Podés modificar elementos individuales accediendo por su índice, o modificar múltiples elementos a la vez usando slicing.

```{code-cell} ipython3
frutas = ["manzana", "banana", "naranja"]

print("Original:", frutas)

# 1. Modificar UN elemento por índice
frutas[1] = "pera"
print("Después de [1]='pera':", frutas)

# 2. Modificar VARIOS elementos con slice
frutas[0:2] = ["kiwi", "uva"]
print("Después de [0:2]=['kiwi','uva']:", frutas)

# 3. Reemplazar con diferente cantidad
colores = ["rojo", "verde", "azul"]
colores[1:2] = ["amarillo", "naranja", "violeta"]  # 1 por 3
print("Reemplazo de diferente tamaño:", colores)
```

:::{warning} Diferencia Importante
**Asignación directa vs Slice:**

```python
lista = [1, 2, 3, 4, 5]

# Asignación directa - REEMPLAZA un elemento
lista[2] = 99
# [1, 2, 99, 4, 5]

# Asignación con slice - REEMPLAZA un rango (puede cambiar el tamaño)
lista[2:4] = [88, 77, 66]
# [1, 2, 88, 77, 66, 5]
```
:::

---

#### Modificar con Índices Negativos

También podés usar índices negativos para modificar elementos contando desde el final.

```{code-cell} ipython3
numeros = [10, 20, 30, 40, 50]

# Modificar el último
numeros[-1] = 999
print("Último modificado:", numeros)  # [10, 20, 30, 40, 999]

# Modificar los últimos 2
numeros[-2:] = [888, 777]
print("Últimos 2 modificados:", numeros)  # [10, 20, 30, 888, 777]
```

---

#### Insertar en el Medio con Slice

Un truco avanzado del slicing es usar un rango vacío para insertar elementos en cualquier posición sin borrar nada.

```{code-cell} ipython3
# Truco: slice vacío para insertar sin eliminar
letras = ['A', 'B', 'E', 'F']
print("Original:", letras)

# Insertar en posición 2 (sin eliminar nada)
letras[2:2] = ['C', 'D']
print("Con C,D insertadas:", letras)  # ['A', 'B', 'C', 'D', 'E', 'F']
```

:::{tip} Slice Vacío para Insertar
`lista[n:n] = [valores]` inserta **antes** de la posición `n` **sin eliminar nada**.

```python
nums = [1, 2, 5, 6]
nums[2:2] = [3, 4]  # Inserta en posición 2
# Resultado: [1, 2, 3, 4, 5, 6]
```
:::

---

#### Eliminar con Slice

Del mismo modo, asignar una lista vacía a un slice elimina esos elementos.

```{code-cell} ipython3
numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Eliminar elementos con slice vacío
numeros[3:6] = []  # Elimina posiciones 3, 4, 5
print("Después de eliminar [3:6]:", numeros)  # [0, 1, 2, 6, 7, 8, 9]
```

#### Para practicar

````{exercise}
:label: ej-e-modificar
Después de cada línea, ¿cómo queda la lista?

```python
compras = ["pan", "leche", "yerba"]
compras[1] = "queso"
compras[-1] = "café"
```
````

````{solution} ej-e-modificar
:class: dropdown

`["pan", "queso", "yerba"]` y después `["pan", "queso", "café"]`. Una lista es mutable: asignar a una posición reemplaza ese elemento y deja los demás como estaban.
````

---

### Métodos de Listas: Tu Caja de Herramientas

Las listas tienen **métodos** (funciones integradas) que facilitan operaciones comunes como agregar, quitar y ordenar.

---

#### Agregar Elementos

Para añadir elementos a una lista, Python ofrece tres métodos principales dependiendo de lo que necesites: `append` para uno solo, `insert` para una posición específica, y `extend` para agregar varios a la vez.

::::{tip} Analogía: Agregar a una Fila

Imaginate una fila de personas esperando:

**`append()`** = Una persona se suma **al final** de la fila.
**`insert()`** = Una persona se **mete en el medio** (posición específica).
**`extend()`** = Llega un **grupo** y se suma al final.
::::

```{code-cell} ipython3
# Lista inicial
frutas = ["manzana", "banana"]
print("Inicial:", frutas)

# 1. append(elemento) - agrega UN elemento al final
frutas.append("naranja")
print("Después de append:", frutas)

# 2. insert(índice, elemento) - inserta en posición específica
frutas.insert(1, "pera")  # Inserta en posición 1
print("Después de insert(1):", frutas)

# 3. extend(iterable) - agrega VARIOS elementos al final
frutas.extend(["kiwi", "uva"])
print("Después de extend:", frutas)
```

---

##### `append()` vs `extend()` vs `+` : ¿Cuál usar?

Es común confundirse entre estas opciones. La diferencia clave está en si agregan el elemento como un todo (`append`) o si agregan sus partes (`extend`), y si modifican la lista original o crean una nueva (`+`).

:::::{grid} 1 1 3 3

::::{grid-item-card} `append()`
**Agrega 1 elemento**

```python
lista = [1, 2, 3]
lista.append(4)
# [1, 2, 3, 4]

lista.append([5, 6])
# [1, 2, 3, 4, [5, 6]]
#              ↑ lista dentro
```

**Usa cuando:** Agregás 1 cosa.
::::

::::{grid-item-card} `extend()`
**Agrega varios elementos**

```python
lista = [1, 2, 3]
lista.extend([4, 5, 6])
# [1, 2, 3, 4, 5, 6]

lista.extend("abc")
# [1, 2, 3, 4, 5, 6, 'a', 'b', 'c']
```

**Usa cuando:** Agregás varios.
::::

::::{grid-item-card} Operador `+`
**Crea lista nueva**

```python
lista1 = [1, 2, 3]
lista2 = [4, 5, 6]
lista3 = lista1 + lista2
# [1, 2, 3, 4, 5, 6]

# lista1 NO cambia
print(lista1)
# [1, 2, 3]
```

**Usa cuando:** No querés modificar original.
::::

:::::

```{code-cell} ipython3
# Comparación práctica
a = [1, 2, 3]
b = [1, 2, 3]
c = [1, 2, 3]

# append - agrega el objeto completo
a.append([4, 5])
print("append([4,5]):", a)  # [1, 2, 3, [4, 5]]

# extend - agrega cada elemento
b.extend([4, 5])
print("extend([4,5]):", b)  # [1, 2, 3, 4, 5]

# + - crea nueva lista
c = c + [4, 5]
print("c + [4,5]:", c)      # [1, 2, 3, 4, 5]
```

:::{tip} Regla Rápida
- `append(x)` → Agrega `x` **como está** (1 elemento, puede ser lista).
- `extend(iterable)` → Agrega **cada elemento** del iterable.
- `lista + otra` → Crea **nueva lista** (no modifica original).
:::

---

##### `insert()`: Insertar en Cualquier Posición

`insert()` te permite colocar un elemento exactamente donde querés, desplazando los demás a la derecha.

```{code-cell} ipython3
numeros = [10, 20, 40, 50]
print("Original:", numeros)

# Insertar en posición 2 (antes del 40)
numeros.insert(2, 30)
print("insert(2, 30):", numeros)  # [10, 20, 30, 40, 50]

# Insertar al principio
numeros.insert(0, 5)
print("insert(0, 5):", numeros)   # [5, 10, 20, 30, 40, 50]

# Insertar al final (equivalente a append)
numeros.insert(len(numeros), 60)
print("insert(len, 60):", numeros)  # [5, 10, 20, 30, 40, 50, 60]

# Índice mayor al tamaño - inserta al final
numeros.insert(1000, 70)
print("insert(1000, 70):", numeros)  # Se agrega al final
```

:::{note} Comportamiento de insert()
- **insert(0, x)** → Inserta al **principio**.
- **insert(n, x)** → Inserta **antes** de la posición `n`.
- **insert(len(lista), x)** → Inserta al **final** (= append).
- **insert(999, x)** → Si {term}`índice` > tamaño, inserta al final.
:::

---

#### Eliminar Elementos

Al igual que para agregar, existen múltiples formas de eliminar elementos según si conocés el valor, la posición, o si querés vaciar todo.

::::{tip} Analogía: Sacar de la Fila

Hay 4 formas de sacar a alguien de la fila:

1. **`remove("nombre")`** → Buscás por nombre y lo sacás (primera coincidencia).
2. **`pop()`** → Sacás el último de la fila.
3. **`pop(n)`** → Sacás al que está en posición `n`.
4. **`del lista[n]`** → Eliminás sin recibir el {term}`elemento`.
5. **`clear()`** → Echás a TODOS (vacías la fila).
::::

---

##### `remove()`: Eliminar por Valor

Usá `remove()` cuando sabés **qué** querés eliminar pero no dónde está.

```{code-cell} ipython3
frutas = ["manzana", "banana", "naranja", "pera", "banana"]
print("Original:", frutas)

# remove(valor) - elimina la PRIMERA ocurrencia
frutas.remove("banana")
print("Después de remove:", frutas)  # Solo elimina la primera banana
```

:::{danger} Error si el {term}`valor<Value>` no existe

Si intentás remover algo que no está, Python lanza un error.

```python
frutas = ["manzana", "naranja"]
frutas.remove("banana") # ✗ ValueError: list.remove(x): x not in list
```

Para evitarlo, se verifica antes con `in`, que con una lista pregunta si el valor es uno de sus elementos:

```{code-cell} ipython3
frutas = ["manzana", "naranja"]

# ✓ Verificar antes de eliminar
if "banana" in frutas:
    frutas.remove("banana")
else:
    print("Banana no está en la lista")
```
:::

---

##### `pop()`: Eliminar y Obtener el Elemento

Usá `pop()` cuando querés sacar un elemento (generalmente el último) y **usarlo**.

```{code-cell} ipython3
pila_libros = ["libro1", "libro2", "libro3", "libro4"]
print("Pila inicial:", pila_libros)

# 1. pop() sin argumentos - elimina y retorna el ÚLTIMO
ultimo = pila_libros.pop()
print(f"Sacaste: {ultimo}")
print(f"Quedan: {pila_libros}")

# 2. pop(índice) - elimina y retorna elemento en posición específica
segundo = pila_libros.pop(1)
print(f"Sacaste el segundo: {segundo}")
print(f"Quedan: {pila_libros}")

# 3. pop(0) - saca el primero (uso común en colas)
primero = pila_libros.pop(0)
print(f"Sacaste el primero: {primero}")
print(f"Quedan: {pila_libros}")
```

:::{tip} pop() vs remove()

| Método | Elimina por | Retorna el elemento | Error si vacía |
|--------|-------------|---------------------|----------------|
| `remove(valor)` | Valor | ✗ No (`None`) | `ValueError` si no existe |
| `pop()` | Posición (último) | ✓ Sí | `IndexError` si vacía |
| `pop(n)` | Posición n | ✓ Sí | `IndexError` si índice inválido |

**Usa `pop()`** cuando necesitás el {term}`elemento` eliminado (ej: pila, cola).  
**Usa `remove()`** cuando solo querés eliminar algo específico.
:::

---

##### del: Eliminar sin Retornar

La sentencia `del` es una instrucción de Python (no un método de lista) que elimina objetos o partes de ellos. Es útil para eliminar rangos completos.

```{code-cell} ipython3
numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print("Original:", numeros)

# 1. del lista[índice] - elimina un elemento
del numeros[5]
print("Después de del [5]:", numeros)

# 2. del lista[inicio:fin] - elimina un rango
del numeros[2:5]
print("Después de del [2:5]:", numeros)

# 3. del lista[::paso] - elimina con patrón
numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
del numeros[::2]  # Elimina elementos en posiciones pares
print("Después de del [::2]:", numeros)  # [1, 3, 5, 7, 9]
```

:::{note} `del` vs `pop()`
**`del`:**
- No retorna el {term}`elemento`.
- Puede eliminar slices completos.
- Es una **declaración** (statement), no un método.

**`pop()`:**
- Retorna el {term}`elemento` eliminado.
- Solo elimina un {term}`elemento` a la vez.
- Es un **método** de lista.
:::

---

##### `clear()`: Vaciar Completamente

Cuando querés dejar la lista en blanco (como nueva) pero manteniendo la misma variable.

```{code-cell} ipython3
tareas = ["tarea1", "tarea2", "tarea3"]
print("Antes de clear:", tareas)

# clear() - elimina TODOS los elementos
tareas.clear()
print("Después de clear:", tareas)  # []
print(f"¿Está vacía? {len(tareas) == 0}")
```

:::::{grid} 1 1 2 2

::::{grid-item-card} `clear()`
```python
lista = [1, 2, 3]
lista.clear()
print(lista)  # []
```
**Ventaja:** Claro y legible.
**Efecto:** Vacía la lista.
::::

::::{grid-item-card} Alternativas
```python
# Opción 2: Asignar slice vacío
lista[:] = []

# Opción 3: Crear nueva (NO es lo mismo)
lista = []  # Crea nueva referencia
```
**Diferencia:** `clear()` modifica la lista existente.
::::

:::::

---

#### Comparación Visual: Métodos de Eliminación

:::{dibu}
type: flowchart
steps:
  - if: "¿Conocés el valor?"
    then:
      - "remove(valor)"
    else:
      - if: "¿Es el último elemento?"
        then:
          - "pop()"
        else:
          - if: "¿Es una posición específica?"
            then:
              - "pop(índice)"
            else:
              - "del lista[inicio:fin]"
  - if: "¿Vaciar todo?"
    then:
      - "clear()"
:::

---

#### Búsqueda y Conteo

Para encontrar elementos dentro de una lista o saber cuántas veces aparecen, usamos `index`, `count` y el operador `in`.

::::{tip} Analogía: Buscar en la Biblioteca

**`count()`** = ¿Cuántos libros de Harry Potter tenés?
**`index()`** = ¿En qué estante está Harry Potter?
**`in`** = ¿Tenés Harry Potter? (Sí/No).
::::

---

##### `count()`: Contar Ocurrencias

```{code-cell} ipython3
numeros = [1, 3, 5, 3, 7, 3, 9, 3]
print("Lista:", numeros)

# Contar cuántas veces aparece el 3
veces = numeros.count(3)
print(f"El 3 aparece {veces} veces")

# Contar algo que no existe
veces_10 = numeros.count(10)
print(f"El 10 aparece {veces_10} veces")  # 0 (no da error)
```

**Ejemplo práctico:**

```{code-cell} ipython3
# Contar votos
votos = ["manzana", "banana", "manzana", "naranja", "manzana"]

print(f"Votos por manzana: {votos.count('manzana')}")
print(f"Votos por banana: {votos.count('banana')}")
print(f"Votos por naranja: {votos.count('naranja')}")
```

---

##### `index()`: Encontrar la Primera Posición

Retorna el índice donde se encuentra el elemento por primera vez.

```{code-cell} ipython3
frutas = ["manzana", "banana", "naranja", "pera", "banana"]
print("Lista:", frutas)

# Encontrar la primera posición de banana
posicion = frutas.index("banana")
print(f"Primera banana está en posición: {posicion}")  # 1

# index() con rango de búsqueda
# Buscar banana después de la posición 2
segunda_banana = frutas.index("banana", 2) # Busca desde índice 2
print(f"Segunda banana está en posición: {segunda_banana}")  # 4
```

:::{danger} Error si no existe

Si el elemento no está en la lista, `index()` falla con un error.

```python
frutas = ["manzana", "banana"]
pos = frutas.index("uva") # ✗ ValueError: 'uva' is not in list
```

Igual que con `remove()`, se verifica antes con `in`:

```{code-cell} ipython3
frutas = ["manzana", "banana"]

# ✓ Verificar antes de buscar
if "uva" in frutas:
    pos = frutas.index("uva")
    print(f"Posición: {pos}")
else:
    print("Uva no está en la lista")
```
:::

**`index()` con inicio y fin:**

```{code-cell} ipython3
numeros = [10, 20, 30, 40, 30, 50, 30]
#          0   1   2   3   4   5   6

# Buscar 30 en toda la lista
print("Primer 30:", numeros.index(30))  # 2

# Buscar 30 desde posición 3
print("30 desde pos 3:", numeros.index(30, 3))  # 4

# Buscar 30 entre posiciones 5 y 7
print("30 entre [5:7]:", numeros.index(30, 5, 7))  # 6
```

:::{tip} Sintaxis de `index()`
```python
lista.index(valor)              # Busca en toda la lista
lista.index(valor, inicio)      # Busca desde inicio hasta el final
lista.index(valor, inicio, fin) # Busca en rango [inicio:fin)
```
:::

---

##### `in` / `not in`: Verificar Pertenencia

La forma más Pythonic de chequear si algo está en una lista es usar `in`. Retorna `True` o `False`.

```{code-cell} ipython3
colores = ["rojo", "verde", "azul"]

# Operador 'in' - retorna True/False
print("¿Está rojo?", "rojo" in colores)      # True
print("¿Está amarillo?", "amarillo" in colores)  # False

# Operador 'not in'
print("¿No está amarillo?", "amarillo" not in colores)  # True
```

**Uso práctico con `if`:**

```{code-cell} ipython3
lista_compras = ["pan", "leche", "huevos"]

# Agregar solo si no existe
nueva_compra = "pan"
if nueva_compra not in lista_compras:
    lista_compras.append(nueva_compra)
    print(f"✓ Agregado: {nueva_compra}")
else:
    print(f"Ya estaba: {nueva_compra}")

# Eliminar solo si existe
item_a_borrar = "leche"
if item_a_borrar in lista_compras:
    lista_compras.remove(item_a_borrar)
    print(f"✓ Eliminado: {item_a_borrar}")
```

---

##### Comparación: `count()` vs `index()` vs `in`

| Método | Retorna | Si no existe | Velocidad | Uso |
|--------|---------|--------------|-----------|-----|
| `count(x)` | Número (`int`) | 0 | O(n) | Contar repeticiones |
| `index(x)` | Posición (`int`) | `ValueError` | O(n) | Encontrar ubicación |
| `x in lista` | `Bool` | False | O(n) | Verificar existencia |

```{code-cell} ipython3
# Comparación práctica
lista = [1, 2, 3, 2, 4, 2, 5]

print(f"count(2): {lista.count(2)}")        # 3
print(f"index(2): {lista.index(2)}")        # 1 (primera posición)
print(f"2 in lista: {2 in lista}")          # True
print(f"10 in lista: {10 in lista}")        # False
```

---

#### Ordenamiento y Reversión

Python te permite ordenar listas de manera muy eficiente. Es importante distinguir entre métodos que ordenan la lista original y funciones que crean una nueva lista ordenada.

::::{tip} Analogía: Ordenar Cartas

**`sort()`** = Reordenar tu mano de cartas (modifica tu mano).  
**`sorted()`** = Copiar las cartas y ordenar la copia (tu mano original no cambia).  
**`reverse()`** = Dar vuelta la mano (del final al principio).
::::

---

##### `sort()`: Ordenar In-Place

Ordena la lista original. ¡Cuidado! Los datos originales cambian de posición.

```{code-cell} ipython3
# Lista desordenada
numeros = [5, 2, 8, 1, 9, 3, 7, 4, 6]
print("Original:", numeros)

# 1. sort() - ordena de menor a mayor (modifica la lista)
numeros.sort()
print("Después de sort():", numeros)

# 2. sort(reverse=True) - orden descendente
numeros.sort(reverse=True)
print("Descendente:", numeros)
```

**Con strings:**

```{code-cell} ipython3
frutas = ["naranja", "manzana", "pera", "banana"]
print("Original:", frutas)

# Orden alfabético
frutas.sort()
print("Alfabético:", frutas)

# Orden alfabético inverso
frutas.sort(reverse=True)
print("Inverso:", frutas)
```

:::{note} Para profundizar: ordenar con un criterio propio
:class: dropdown

Con `key=` se indica una función que calcula, para cada elemento, el valor por el que se ordena.

```{code-cell} ipython3
# Ordenar por longitud (cantidad de caracteres)
palabras = ["sol", "mariposa", "pan", "elefante", "aro"]
print("Original:", palabras)

palabras.sort(key=len)  # key=función que extrae el criterio
print("Por longitud:", palabras)

# Ordenar ignorando mayúsculas/minúsculas
nombres = ["ana", "Bruno", "carlos", "Diana"]
nombres.sort(key=str.lower)  # Convierte a minúsculas para comparar
print("Orden alfabético (case-insensitive):", nombres)
```
:::

:::{note} `sort()` modifica la lista
**sort():**
- Modifica la lista **in-place** (en el lugar).
- Retorna `None` (no retorna la lista).
- Es un **método** de lista.

```python
numeros = [3, 1, 2]
resultado = numeros.sort()
print(resultado)  # None
print(numeros)    # [1, 2, 3] ← La lista cambió
```
:::

---

##### `sorted()`: Crear Lista Ordenada Nueva

Si querés una versión ordenada pero necesitás mantener la original intacta, usá `sorted()`.

```{code-cell} ipython3
# Lista original
original = [5, 2, 8, 1, 9, 3]
print("Original:", original)

# sorted() crea una NUEVA lista ordenada
ordenada = sorted(original)
print("Ordenada (nueva):", ordenada)
print("Original (sin cambios):", original)  # ← ¡No cambió!

# sorted() también funciona con reverse
desc = sorted(original, reverse=True)
print("Descendente (nueva):", desc)
```

:::::{grid} 1 1 2 2

::::{grid-item-card} `sort()`
**Método de lista**

```python
lista = [3, 1, 2]
lista.sort()
print(lista)  # [1, 2, 3]
```

**Modifica** la lista original.
**Retorna** `None`.
**Solo** para listas.
::::

::::{grid-item-card} `sorted()`
**Función built-in**

```python
lista = [3, 1, 2]
nueva = sorted(lista)
print(nueva)  # [1, 2, 3]
print(lista)  # [3, 1, 2]

# ✓ También funciona con una cadena: devuelve una lista de letras ordenadas
sorted("cab")    # ['a', 'b', 'c']
```

**No modifica** el original.
**Retorna** nueva lista.
**Funciona** con cualquier iterable.
::::

:::::

---

##### `reverse()`: Invertir el Orden

Invierte el orden de los elementos tal cual están (el último pasa a ser el primero). No ordena, solo invierte.

```{code-cell} ipython3
# Invertir lista
numeros = [1, 2, 3, 4, 5]
print("Original:", numeros)

numeros.reverse()  # Invierte in-place
print("Después de reverse():", numeros)

# También se puede con slicing [::-1]
letras = ['A', 'B', 'C', 'D']
invertida = letras[::-1]  # Crea nueva lista
print("Con [::-1]:", invertida)
print("Original sin cambios:", letras)
```

:::::{grid} 1 1 2 2

::::{grid-item-card} `reverse()`
**Método**

```python
lista = [1, 2, 3]
lista.reverse()
print(lista)  # [3, 2, 1]
```

**Modifica** la lista.
**Retorna** `None`.
**Más rápido**.
::::

::::{grid-item-card} `[::-1]`
**Slicing**

```python
lista = [1, 2, 3]
nueva = lista[::-1]
print(nueva)  # [3, 2, 1]
print(lista)  # [1, 2, 3]
```

**Crea** nueva lista.
**No modifica** original.
**Más flexible**.
::::

:::::

:::{tip} ¿Cuándo usar cada uno?

**`sort()`** → Cuando querés modificar la lista existente.
**`sorted()`** → Cuando necesitás conservar el original.
**`reverse()`** → Para invertir in-place.
**`[::-1]`** → Para obtener copia invertida.
:::

---

##### `copy()`: Copiar una Lista

Crear una copia de una lista no es tan simple como `lista2 = lista1`. Eso solo crea una referencia. Para duplicar los datos, necesitamos copiar explícitamente.

```{code-cell} ipython3
# Problema: asignación simple NO copia
original = [1, 2, 3]
referencia = original  # ¡NO es una copia!

referencia[0] = 999
print("Original:", original)      # [999, 2, 3] ← ¡Cambió!
print("Referencia:", referencia)  # [999, 2, 3]

print("\n" + "="*50 + "\n")

# Solución 1: método copy()
lista1 = [1, 2, 3]
lista2 = lista1.copy()  # Copia superficial

lista2[0] = 777
print("Lista1:", lista1)  # [1, 2, 3] ← No cambió ✓
print("Lista2:", lista2)  # [777, 2, 3]

print("\n" + "="*50 + "\n")

# Solución 2: slicing [:]
lista3 = [1, 2, 3]
lista4 = lista3[:]

lista4[0] = 555
print("Lista3:", lista3)  # [1, 2, 3] ← No cambió ✓
print("Lista4:", lista4)  # [555, 2, 3]
```

:::{warning} Copia superficial
`copy()` y `[:]` hacen una copia **superficial**: copian la lista de afuera, pero si adentro hay otras listas, esas se siguen compartiendo. El caso, con un diagrama de memoria, está en {ref}`referencias-memoria`.
:::

---

### Longitud y Operaciones Básicas

Python proporciona funciones integradas (built-in) que trabajan con cualquier tipo de colección, incluyendo listas. Estas funciones te permiten obtener información básica sobre la lista (como su longitud), realizar cálculos matemáticos (suma, mínimo, máximo), o verificar condiciones sobre todos los elementos.

```{code-cell} ipython3
frutas = ["manzana", "banana", "naranja"]

# len() - cantidad de elementos
print(f"Cantidad: {len(frutas)}")  # 3

# min() y max() - mínimo y máximo
numeros = [5, 2, 8, 1, 9]
print(f"Mínimo: {min(numeros)}")   # 1
print(f"Máximo: {max(numeros)}")   # 9

# sum() - suma de elementos
print(f"Suma: {sum(numeros)}")     # 25

# any() - ¿alguno es True?
booleanos = [False, False, True, False]
print(f"¿Alguno True? {any(booleanos)}")  # True

# all() - ¿todos son True?
print(f"¿Todos True? {all(booleanos)}")   # False
```

#### Para practicar

````{exercise}
:label: ej-e-metodos
¿Qué muestra este programa?

```python
lista = [3, 1, 2]
lista.append(5)
lista.insert(0, 9)
ultimo = lista.pop()
lista.remove(1)
print(lista, ultimo)
```
````

````{solution} ej-e-metodos
:class: dropdown

Paso a paso:
- `[3, 1, 2]`
- `[3, 1, 2, 5]`
- `[9, 3, 1, 2, 5]`
- `pop()` saca el último: `ultimo` vale `5` y queda `[9, 3, 1, 2]`.
- `remove(1)` borra el **valor** 1, no la posición 1: queda `[9, 3, 2]`.

Muestra `[9, 3, 2] 5`.
````

````{exercise}
:label: ej-e-sort
Este programa debería mostrar la lista ordenada, pero muestra `None`. ¿Por qué? Corregilo de dos formas.

```python
notas = [7, 4, 9]
ordenadas = notas.sort()
print(ordenadas)
```
````

````{solution} ej-e-sort
:class: dropdown

`sort()` ordena la lista **en su lugar** y devuelve `None`. Es lo que se guarda en `ordenadas`.

```python
# Forma 1: ordenar la lista y mostrarla
notas = [7, 4, 9]
notas.sort()
print(notas)

# Forma 2: crear una lista ordenada nueva
notas = [7, 4, 9]
ordenadas = sorted(notas)
print(ordenadas)
```
````

---

### Iterar sobre Listas: Las 3 Formas

Recorrer una lista es una de las tareas más comunes. Python ofrece varias formas, pero algunas son más recomendables que otras (“Pythonic”).

::::{tip} Analogía: Recorrer una Fila

Imaginate que tenés que saludar a cada persona en una fila:

**Forma 1:** “Hola `[nombre]`” → No te importa la posición.
**Forma 2:** “Sos el número `[N]`, `[nombre]`” → Necesitás la posición.
**Forma 3:** “Hola persona en posición `[N]`” → Estilo antiguo (no recomendado).
::::

---

#### Forma 1: Iterar sobre elementos (Pythonic)

Esta es la forma directa y preferida cuando no necesitás el índice.

```{code-cell} ipython3
frutas = ["manzana", "banana", "naranja"]

# La forma más común y legible
for fruta in frutas:
    print(f"Me gusta: {fruta}")
```

**Ventajas:**
- ✓ Más legible.
- ✓ Menos propenso a errores.
- ✓ Más eficiente.
- ✓ **Estilo Pythonic**.

---

#### Forma 2: Iterar con índice y elemento (`enumerate`)

Usá `enumerate` cuando necesitás tanto el valor como su posición.

```{code-cell} ipython3
frutas = ["manzana", "banana", "naranja"]

# enumerate() te da (índice, elemento)
for i, fruta in enumerate(frutas):
    print(f"{i+1}. {fruta}")  # Numeración desde 1

# enumerate() con inicio personalizado: el segundo valor indica desde qué número contar
for i, fruta in enumerate(frutas, 1):
    print(f"{i}. {fruta}")  # Más directo
```

**Cuándo usar:**
- Necesitás saber la posición.
- Querés numerar elementos.
- Necesitás el {term}`índice` para algo más.

---

#### Forma 3: Iterar con Índices (Estilo C/Java)

Esta forma manual es común en otros lenguajes, pero se considera poco elegante en Python.

```{code-cell} ipython3
frutas = ["manzana", "banana", "naranja"]

# Forma "antigua" (menos Pythonic)
for i in range(len(frutas)):
    print(f"{i}: {frutas[i]}")
```

:::{warning} Esta forma es menos Pythonic
**Evitala** a menos que tengas una razón específica:
- Necesitás modificar índices específicos en múltiples listas.
- Estás trabajando con índices de forma compleja.

**Es mejor usar `enumerate()`** en su lugar cuando necesites índices.
:::

---

#### Comparación: Las 3 Formas

:::::{grid} 1 1 3 3

::::{grid-item-card} Solo Elementos
```python
for item in lista:
    print(item)
```

**Uso:** 90% de los casos.  
**Legibilidad:** Alta.
**Pythonic:** ✓
::::

::::{grid-item-card} Con Índice
```python
for i, item in enumerate(lista):
    print(i, item)
```

**Uso:** Cuando necesitás posición.  
**Legibilidad:** Media.
**Pythonic:** ✓
::::

::::{grid-item-card} Solo Índices
```python
for i in range(len(lista)):
    print(i, lista[i])
```

**Uso:** Casos específicos.  
**Legibilidad:** Baja.
**Pythonic:** ✗
::::

:::::

---

#### Ejemplos Prácticos

```{code-cell} ipython3
# Ejemplo 1: Procesar elementos
precios = [100, 200, 150, 300]
total = 0
for precio in precios:
    total += precio
print(f"Total: ${total}")

# Ejemplo 2: Filtrar y procesar
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for num in numeros:
    if num % 2 == 0:
        print(f"{num} es par")

# Ejemplo 3: Enumerar con formato
tareas = ["Estudiar", "Programar", "Ejercicio"]
print("MI LISTA DE TAREAS:")
for i, tarea in enumerate(tareas, 1):
    print(f"  {i}. {tarea}")
```

---


### Cuándo Usar Cada Método

La tabla completa de métodos de listas, con lo que devuelve cada uno y si modifica la lista, está en el {ref}`Apéndice F <referencia-list>`. Para elegir, alcanza con dos preguntas: ¿querés cambiar la lista o sólo consultarla? Y si la cambiás, ¿agregás, sacás o reordenás?


:::{dibu}
type: flowchart
steps:
  - if: "¿Agregar elementos?"
    then:
      - "append: agregar 1 al final"
      - "insert: agregar en posición"
      - "extend: agregar varios"
    else:
      - if: "¿Eliminar elementos?"
        then:
          - "remove: eliminar por valor"
          - "pop: sacar y obtener"
          - "clear: vaciar todo"
          - "del: eliminar por índice o slice"
        else:
          - if: "¿Buscar o consultar?"
            then:
              - "in: ¿existe?"
              - "index: ¿dónde está?"
              - "count: ¿cuántas veces?"
            else:
              - "sort: ordenar in-place"
              - "sorted: nueva ordenada"
              - "reverse: invertir"
:::


#### Para practicar

```{exercise}
:label: ej-e-recorrer
Escribí un programa que, dada `temperaturas = [12, 18, 9, 21, 15]`, muestre la temperatura más baja y **en qué posición** está, sin usar `min()`.
```

````{solution} ej-e-recorrer
:class: dropdown

Es el patrón del {ref}`máximo <patron-maximo>`, con `<`, guardando también la posición. Como hace falta el índice, se recorre con `range(len(...))`:

```python
temperaturas = [12, 18, 9, 21, 15]

posicion_minima = 0
for i in range(len(temperaturas)):
    if temperaturas[i] < temperaturas[posicion_minima]:
        posicion_minima = i

print("Mínima:", temperaturas[posicion_minima], "en la posición", posicion_minima)
```

Muestra `Mínima: 9 en la posición 2`. Guardar la posición alcanza: el valor se obtiene con ella.
````

---

(referencias-memoria)=
### Referencias y Memoria: Entendiendo Cómo Python Guarda Datos

Cuando trabajás con listas (y otros objetos mutables), es fundamental entender cómo Python maneja la memoria para evitar errores sutiles pero importantes. En Python, las variables son como etiquetas que se pegan a los objetos, no cajas donde se guarda el objeto.

#### El Problema de las Referencias Compartidas

Cuando asignás una lista a otra variable (`lista2 = lista1`), no estás copiando la lista, estás creando una nueva etiqueta para la misma lista en memoria.

::::{warning} Analogía: Documento Compartido

Imaginate que vos y un amigo están editando el **mismo documento** de Google Docs (no una copia, el mismo archivo):

- Si tu amigo cambia algo, **vos también lo ves**.
- Si vos cambiás algo, **tu amigo también lo ve**.
- Ambos están mirando y editando **el mismo documento**.

Esto es lo que pasa con listas cuando hacés `lista2 = lista1`:
::::

```{code-cell} ipython3
# CUIDADO: Esto NO crea una copia
lista1 = [1, 2, 3]
lista2 = lista1  # lista2 apunta a la MISMA lista que lista1

print("Antes de modificar:")
print("lista1:", lista1)  # [1, 2, 3]
print("lista2:", lista2)  # [1, 2, 3]

# Modificamos lista2
lista2[0] = 999

print("\nDespués de modificar lista2:")
print("lista1:", lista1)  # [999, 2, 3] ← ¡También cambió!
print("lista2:", lista2)  # [999, 2, 3]

# ¿Por qué? Porque ambas variables apuntan al MISMO objeto en memoria
print("\n¿Son el mismo objeto?", lista1 is lista2)  # True
```

:::{dibu}
:label: fig-memoria-referencias
:caption: Después de `lista2[0] = 999`, los dos nombres siguen apuntando a la misma lista.
:alt: Los nombres lista1 y lista2 apuntan a la misma lista A, que contiene 999, 2 y 3.
:align: center
type: object_heap
variant: python
zones: {stack: Nombres, heap: Objetos}
frames:
  - function: '<módulo>'
    vars:
      - {name: lista1, ref: A}
      - {name: lista2, ref: A}
objects:
  - {id: A, type: list, elements: [999, 2, 3]}
:::
<!-- {dibu} fig-memoria-referencias -->

#### Cómo Copiar Listas Correctamente

Para evitar que ambos nombres apunten a la misma lista, creá una copia explícita. Cada método del ejemplo crea una nueva lista exterior.

```{code-cell} ipython3
# ✓ CORRECTO: Estas formas SÍ crean copias independientes

# Método 1: Slicing [:]
original = [1, 2, 3]
copia1 = original[:]
copia1[0] = 999
print("Original:", original)  # [1, 2, 3] ✓ No cambió
print("Copia1:", copia1)      # [999, 2, 3]

# Método 2: .copy()
copia2 = original.copy()
copia2[0] = 888
print("Original:", original)  # [1, 2, 3] ✓ Sigue igual
print("Copia2:", copia2)      # [888, 2, 3]

# Método 3: list()
copia3 = list(original)
copia3[0] = 777
print("Original:", original)  # [1, 2, 3] ✓ Intacta
print("Copia3:", copia3)      # [777, 2, 3]
```

#### Copias Superficiales vs Profundas

Aun copiando la lista, si los elementos de adentro son a su vez mutables (como otras listas), esos elementos internos se siguen compartiendo. Esto se llama “copia superficial”.

:::{warning} Copia Superficial (Shallow Copy)
Los métodos anteriores hacen **copias superficiales**: copian la lista, pero si la lista contiene otras listas, esas listas internas **sí se comparten**.

```{code-cell} ipython3
# Problema con listas anidadas
original = [[1, 2], [3, 4]]
copia = original.copy()  # Copia superficial

# Modificar una lista interna
copia[0][0] = 999

print("Original:", original)  # [[999, 2], [3, 4]] ← ¡Se modificó!
print("Copia:", copia)        # [[999, 2], [3, 4]]
```

```{dibu}
:label: fig-copia-superficial
:caption: `original` y `copia` apuntan a dos listas exteriores distintas. Las flechas de sus elementos llegan a las mismas sublistas. Por eso ambas muestran el cambio a `999`.
:alt: original apunta a la lista A y copia a la lista B. El elemento 0 de ambas apunta a la sublista C, con 999 y 2. El elemento 1 de ambas apunta a D, con 3 y 4.
:align: center
type: object_heap
variant: python
zones: {stack: Nombres, heap: Objetos}
frames:
  - function: '<módulo>'
    vars:
      - {name: original, ref: A}
      - {name: copia, ref: B}
objects:
  - {id: A, type: list, elements: [{ref: C}, {ref: D}]}
  - {id: B, type: list, elements: [{ref: C}, {ref: D}]}
  - {id: C, type: list, elements: [999, 2]}
  - {id: D, type: list, elements: [3, 4]}
```

:::

:::{note} Para profundizar: copia profunda
:class: dropdown

Para copiar también las listas de adentro hace falta una **copia profunda**, con la función `deepcopy()` del módulo `copy`. Un módulo es un conjunto de funciones que se incorpora al programa con `import`.

% chequeo: omitir
```{code-cell} ipython3
import copy

original = [[1, 2], [3, 4]]
copia_profunda = copy.deepcopy(original)

copia_profunda[0][0] = 999

print("Original:", original)        # [[1, 2], [3, 4]] ✓ Intacta
print("Copia profunda:", copia_profunda)  # [[999, 2], [3, 4]]
```
:::

#### Verificar si Dos Variables Comparten el Mismo Objeto

Podés usar el operador `is` para verificar identidad (si son el mismo objeto) y `==` para igualdad (si tienen el mismo contenido).

```{code-cell} ipython3
lista1 = [1, 2, 3]
lista2 = lista1        # Referencia al mismo objeto
lista3 = lista1[:]     # Copia nueva

# is: verifica si son el MISMO objeto en memoria
print("lista1 is lista2:", lista1 is lista2)  # True - mismo objeto
print("lista1 is lista3:", lista1 is lista3)  # False - objetos diferentes

# ==: verifica si tienen el MISMO contenido
print("lista1 == lista2:", lista1 == lista2)  # True - mismo contenido
print("lista1 == lista3:", lista1 == lista3)  # True - mismo contenido

# id(): muestra la dirección en memoria
print("\nDirecciones en memoria:")
print("id(lista1):", id(lista1))
print("id(lista2):", id(lista2))  # Misma dirección que lista1
print("id(lista3):", id(lista3))  # Dirección diferente
```

:::{important} Regla de Oro
- **Tipos inmutables** (`int`, `float`, `str`, `tuple`): Se copian automáticamente por valor.
- **Tipos mutables** (`list`, `dict`, `set`): Se comparten por referencia, necesitás copiar explícitamente.

```python
# Inmutables - no hay problema
a = 10
b = a
b = 20  # a sigue siendo 10

# Mutables - ¡cuidado!
lista_a = [1, 2, 3]
lista_b = lista_a  # Referencia compartida
lista_b[0] = 999   # lista_a también cambió a [999, 2, 3]
```
:::

#### Para practicar

````{exercise}
:label: ej-e-referencias
Después de este programa, ¿a qué lista apunta cada nombre? Dibujá las flechas y completá los valores de cada lista. ¿Qué muestra el `print`?

```python
a = [1, 2, 3]
b = a
c = a.copy()
b.append(4)
print(a, b, c)
```

:::{dibu}
type: object_heap
variant: python
zones: {stack: Nombres, heap: Objetos}
blankRefs: true
blankValues: true
frames:
  - function: '<módulo>'
    vars:
      - {name: a, ref: L1}
      - {name: b, ref: L1}
      - {name: c, ref: L2}
objects:
  - {id: L1, type: list, elements: [1, 2, 3, 4]}
  - {id: L2, type: list, elements: [1, 2, 3]}
:::
````

````{solution} ej-e-referencias
:class: dropdown

:::{dibu}
type: object_heap
variant: python
zones: {stack: Nombres, heap: Objetos}
frames:
  - function: '<módulo>'
    vars:
      - {name: a, ref: L1}
      - {name: b, ref: L1}
      - {name: c, ref: L2}
objects:
  - {id: L1, type: list, elements: [1, 2, 3, 4]}
  - {id: L2, type: list, elements: [1, 2, 3]}
:::

Muestra `[1, 2, 3, 4] [1, 2, 3, 4] [1, 2, 3]`. `b = a` no copia: pega otro nombre a la misma lista, así que el `append` se ve desde `a` y desde `b`. `copy()` crea una lista nueva, y `c` no se entera.
````

---

(cadenas-secuencias)=
## Cadenas: Otra Secuencia

En el {ref}`capítulo 3 <lazos-capitulo>` viste que una cadena es una **secuencia de caracteres**: cada caracter tiene un índice y se puede recorrer con `for`. Con lo que aprendiste de listas, ahora podés ver todo lo que las dos secuencias tienen en común, y la diferencia que las separa.

### Lo que Funciona Igual que en las Listas

Índices positivos y negativos, slicing, `len()`, `in` y el recorrido con `for` se escriben igual en una cadena que en una lista:

```{code-cell} ipython3
palabra = "programa"

print(palabra[0])      # p
print(palabra[-1])     # a
print(palabra[0:3])    # pro
print(palabra[::-1])   # amargorp
print(len(palabra))    # 8
print("gra" in palabra)  # True

for letra in palabra[:3]:
    print(letra)
```

Hay una diferencia con `in`: en una lista pregunta si hay un **elemento** igual, y en una cadena pregunta si hay un **trozo** igual. Por eso `"gra" in palabra` da `True`, aunque `"gra"` no es un solo caracter.

### Lo que Cambia: las Cadenas no se Modifican

Las listas son **mutables**: podés cambiar un elemento en su lugar. Las cadenas son **inmutables**: una vez creadas, no cambian.

```python
palabra = "programa"
palabra[0] = "P"
```

```text
TypeError: 'str' object does not support item assignment
```

Para “cambiar” una cadena se arma una **nueva** con las partes que sirven, y se guarda en la variable:

```{code-cell} ipython3
palabra = "programa"
palabra = "P" + palabra[1:]
print(palabra)  # Programa
```

:::{important} Una consecuencia práctica
Como una cadena no puede cambiar, **ningún método de cadenas la modifica**: todos devuelven una cadena nueva. Si no guardás el resultado, se pierde.

```python
nombre = "  ada  "
nombre.strip()          # ✗ el resultado se pierde: nombre sigue con espacios
nombre = nombre.strip() # ✓ ahora nombre vale "ada"
```

Es lo opuesto a `sort()` de las listas, que modifica la lista y no devuelve nada.
:::

### Métodos de Cadenas Más Usados

Las cadenas tienen muchos métodos. Estos son los que más vas a usar en el curso; el resto está en la {ref}`referencia de str <referencia-str>` del Apéndice F.

| Método | Qué devuelve | Ejemplo | Resultado |
|:--|:--|:--|:--|
| `upper()` | La cadena en mayúsculas | `"Hola".upper()` | `"HOLA"` |
| `lower()` | La cadena en minúsculas | `"Hola".lower()` | `"hola"` |
| `strip()` | Sin los espacios de los extremos | `"  hola  ".strip()` | `"hola"` |
| `replace(viejo, nuevo)` | Con cada `viejo` cambiado por `nuevo` | `"banana".replace("a", "o")` | `"bonono"` |
| `count(trozo)` | Cuántas veces aparece `trozo` | `"banana".count("a")` | `3` |
| `isdigit()` | `True` si son todos dígitos | `"2026".isdigit()` | `True` |
| `split(sep)` | Una lista con los trozos separados por `sep` | `"a,b,c".split(",")` | `["a", "b", "c"]` |
| `sep.join(lista)` | Los textos de la lista unidos con `sep` | `"-".join(["a", "b"])` | `"a-b"` |

Dos usos frecuentes con lo que ya sabés:

```{code-cell} ipython3
# Comparar sin que importen las mayúsculas
respuesta = "SI"
if respuesta.lower() == "si":
    print("Confirmado")

# Validar antes de convertir: isdigit() evita el ValueError de int()
dato = "12a"
if dato.isdigit():
    print(int(dato) * 2)
else:
    print("No es un número entero positivo")
```

:::{note} `isdigit()` y los negativos
`"-3".isdigit()` da `False`, porque el signo no es un dígito. Para el curso alcanza con números enteros sin signo; si necesitás negativos, comprobá aparte el primer caracter.
:::

### De Cadena a Lista y de Vuelta

`split()` y `join()` conectan las dos secuencias. `split()` sin argumentos corta por los espacios, y es la forma habitual de leer varios datos en una sola línea:

```{code-cell} ipython3
linea = "4 8 15"          # como si viniera de input()
partes = linea.split()    # ["4", "8", "15"]: siguen siendo cadenas

total = 0
for parte in partes:
    total = total + int(parte)
print(total)              # 27
```

`join()` hace el camino inverso: une una lista de cadenas en una sola.

```{code-cell} ipython3
nombres = ["Ana", "Beto", "Carla"]
print(", ".join(nombres))  # Ana, Beto, Carla
```

#### Para practicar

````{exercise}
:label: ej-e-palindromo
Escribí un programa que pida una frase y diga si es un **palíndromo**: si se lee igual al derecho y al revés, sin contar los espacios ni las mayúsculas. «Anita lava la tina» lo es.
````

````{solution} ej-e-palindromo
:class: dropdown

```python
frase = input("Frase: ")
limpia = frase.lower().replace(" ", "")

if limpia == limpia[::-1]:
    print("Es un palíndromo")
else:
    print("No es un palíndromo")
```

`lower()` y `replace()` devuelven cadenas nuevas, por eso el resultado se guarda en `limpia`. `[::-1]` es el slicing que recorre la cadena al revés, igual que en una lista.
````

````{exercise}
:label: ej-e-split
Escribí un programa que pida, en una sola línea, varias notas separadas por espacios (por ejemplo `7 9 4 10`) y muestre cuántas son y su promedio.
````

````{solution} ej-e-split
:class: dropdown

```python
linea = input("Notas separadas por espacios: ")
partes = linea.split()

suma = 0
for parte in partes:
    suma = suma + int(parte)

print("Cantidad:", len(partes))
print("Promedio:", suma / len(partes))
```

`split()` devuelve una lista de **cadenas**, por eso cada parte pasa por `int()` antes de sumarse. Si la línea viene vacía, `len(partes)` vale 0 y la división falla: es un caso especial para tener en cuenta, como en la {ref}`etapa de revisión <polya-revisar>` del capítulo 6.
````

---

## Sets (Conjuntos)

Un **set** es una {term}`colección` **no ordenada** de elementos **únicos**. Es útil para eliminar duplicados y realizar operaciones matemáticas de conjuntos.

### Crear Sets

Los sets se crean usando llaves `{}` con elementos separados por comas, o con la función `set()` pasando cualquier iterable. Es importante recordar que para crear un set vacío debés usar `set()`, ya que `{}` crea un diccionario vacío. Los sets automáticamente eliminan duplicados al crearlos.

% chequeo: omitir
```{code-cell} ipython3
# Con llaves
numeros = {1, 2, 3, 4, 5}
colores = {"rojo", "verde", "azul"}

# Con set()
letras = set("abracadabra")
print(letras)  # {'a', 'b', 'r', 'c', 'd'} - sin duplicados

# Set vacío (DEBE usar set(), no {})
vacio = set()   # Set vacío
no_set = {}     # ¡Esto NO es un set! Es un diccionario vacío (ver Apéndice C)
```

:::{warning} Sets no tienen orden
Los sets no mantienen orden de inserción: 

```{code-cell} ipython3
numeros = {5, 1, 3, 2, 4}
print(numeros)  # Puede imprimir en cualquier orden
```

No podés acceder por índice: `numeros[0]` causará un error.
:::

### Operaciones Básicas

Los sets tienen operaciones para agregar y eliminar elementos, pero con comportamientos únicos debido a su naturaleza de colección sin duplicados. Al agregar un elemento que ya existe, no pasa nada (no hay error). Python ofrece varios métodos para eliminar elementos, cada uno con diferentes comportamientos ante elementos inexistentes.

```{code-cell} ipython3
# Agregar elementos
colores = {"rojo", "verde"}
colores.add("azul")
print(colores)  # {'rojo', 'verde', 'azul'}

# Agregar no tiene efecto si ya existe
colores.add("rojo")
print(colores)  # {'rojo', 'verde', 'azul'} - sin cambios

# Eliminar
colores.remove("verde")  # KeyError si no existe
print(colores)  # {'rojo', 'azul'}

# discard() - elimina sin error si no existe
colores.discard("amarillo")  # No da error
print(colores)  # {'rojo', 'azul'}

# pop() - elimina elemento arbitrario
elemento = colores.pop()
print(elemento)
```

### Operaciones de Conjuntos

Los sets implementan operaciones matemáticas de teoría de conjuntos. Podés calcular uniones (elementos en cualquiera de los conjuntos), intersecciones (elementos en ambos), diferencias (elementos en uno pero no en el otro), y diferencias simétricas (elementos en uno u otro, pero no en ambos). Estas operaciones son muy eficientes y útiles para análisis de datos.

```{code-cell} ipython3
a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}

# Unión (elementos en a O en b)
union = a | b
print(union)  # {1, 2, 3, 4, 5, 6, 7, 8}

# O con método
union = a.union(b)

# Intersección (elementos en a Y en b)
interseccion = a & b
print(interseccion)  # {4, 5}

# O con método
interseccion = a.intersection(b)

# Diferencia (elementos en a pero NO en b)
diferencia = a - b
print(diferencia)  # {1, 2, 3}

# Diferencia simétrica (en a O b pero NO en ambos)
dif_simetrica = a ^ b
print(dif_simetrica)  # {1, 2, 3, 6, 7, 8}
```

**Diagrama de operaciones:**

:::{dibu}
type: venn
sets: [A, B]
shade: ["A ∪ B", "A ∩ B", "A − B"]
regions:
  A: [1, 2, 3]
  "A,B": [4, 5]
  B: [6, 7, 8]
:::

### Métodos de Verificación

Los sets tienen métodos especiales para verificar relaciones entre conjuntos. Podés determinar si un set es subconjunto de otro (todos sus elementos están contenidos), superconjunto (contiene todos los elementos del otro), o si dos sets son disjuntos (no tienen elementos en común). Estas operaciones son fundamentales en lógica y análisis de datos.

```{code-cell} ipython3
a = {1, 2, 3}
b = {1, 2, 3, 4, 5}

# Subconjunto (todos los elementos de a están en b)
print(a.issubset(b))     # True
print(a <= b)            # True

# Superconjunto (a contiene todos los elementos de b)
print(b.issuperset(a))   # True
print(b >= a)            # True

# Disjuntos (no tienen elementos en común)
x = {1, 2, 3}
y = {4, 5, 6}
print(x.isdisjoint(y))   # True
```

### Uso Práctico: Eliminar Duplicados

Uno de los usos más comunes de los sets es eliminar elementos duplicados de una lista. Como los sets solo mantienen elementos únicos, convertir una lista a set y luego de vuelta a lista es una forma rápida y eficiente de eliminar duplicados. Sin embargo, esto no preserva el orden original en versiones anteriores a Python 3.7.

```{code-cell} ipython3
# Eliminar duplicados de una lista
numeros = [1, 2, 2, 3, 3, 3, 4, 4, 5]
sin_duplicados = list(set(numeros))
print(sin_duplicados)  # [1, 2, 3, 4, 5]

# Nota: el orden puede cambiar
```

---

## Operaciones Comunes entre Estructuras

Python facilita la conversión entre diferentes estructuras de datos, permitiéndote elegir la más apropiada para cada tarea y convertir cuando sea necesario. También proporciona funciones integradas que funcionan con cualquier tipo de colección, haciendo el código más versátil.

### Conversiones

Es común necesitar convertir entre listas y sets. Python lo hace con las funciones `list()` y `set()`. Cada conversión tiene sus efectos sobre los datos: convertir a set elimina los duplicados y pierde el orden.

```{code-cell} ipython3
# Lista ⟷ Set
lista = [1, 2, 2, 3, 3]
conjunto = set(lista)  # {1, 2, 3}
lista_sin_dup = list(conjunto)
print(lista_sin_dup)
```

### Funciones Built-in Útiles

Python proporciona un conjunto de funciones integradas que trabajan con cualquier tipo de iterable (listas, tuplas, sets, etc.). Estas funciones realizan operaciones comunes como obtener la longitud, calcular sumas, encontrar valores extremos, o transformar colecciones. Son eficientes y optimizadas en C, por lo que son más rápidas que implementar estas operaciones manualmente.

```{code-cell} ipython3
numeros = [3, 1, 4, 1, 5, 9, 2, 6]

# len() - longitud
print(len(numeros))  # 8

# sum() - suma
print(sum(numeros))  # 31

# min() / max() - mínimo y máximo
print(min(numeros))  # 1
print(max(numeros))  # 9

# sorted() - retorna lista ordenada
ordenados = sorted(numeros)
print(ordenados)  # [1, 1, 2, 3, 4, 5, 6, 9]

# reversed() - iterador inverso
for n in reversed(numeros):
    print(n, end=" ")  # 6 2 9 5 1 4 1 3

# enumerate() - con índices
for i, n in enumerate(numeros):
    print(f"{i}: {n}")

# zip() - combina múltiples iterables
nombres = ["Ana", "Bruno", "Carlos"]
edades = [20, 21, 22]
for nombre, edad in zip(nombres, edades):
    print(f"{nombre}: {edad}")
```

---

(errores-comunes-estructuras)= 
## Errores Comunes

Cuando un error tiene mensaje, empezá por su última línea: dice qué tipo de error es y por qué. Si no recordás cómo se lee, está en {ref}`leer-errores`. Los errores de lógica no dan mensaje: se encuentran probando con casos cuyo resultado conocés.

Trabajar con estructuras de datos implica enfrentar trampas comunes que todos los programadores encuentran al comenzar. Estos errores no son señal de falta de habilidad, sino oportunidades de aprendizaje. Entender por qué ocurren y cómo prevenirlos te ahorrará horas de debugging frustrante. Los errores más frecuentes involucran modificar estructuras durante iteración, confundir mutabilidad, y compartir referencias inadvertidamente.

### 1. Modificar lista mientras se itera

Modificar una lista mientras la estás iterando es un error clásico que puede causar comportamiento inesperado. Cuando eliminás elementos durante la iteración, los índices cambian y el loop puede saltear elementos o lanzar errores. La solución es crear una nueva lista con los elementos que querés mantener usando `filter()`.

```python
# ✗ Incorrecto
numeros = [1, 2, 3, 4, 5]
for n in numeros:
    if n % 2 == 0:
        numeros.remove(n)  # Problemático

# ✓ Correcto - crear nueva lista
numeros = [1, 2, 3, 4, 5]
impares = []
for n in numeros:
    if n % 2 != 0:
        impares.append(n)
```

### 2. Confundir métodos que modifican vs que retornan

Algunos métodos de listas modifican la lista en su lugar y retornan `None` (como `sort()`, `reverse()`, `append()`), mientras que otros retornan una nueva estructura sin modificar la original (como `sorted()`, `reversed()`). Confundir estos dos comportamientos es un error común. Siempre verificá la documentación para saber si un método modifica in-place o retorna un nuevo valor.

```python
# ✗ sort() modifica, no retorna
numeros = [3, 1, 4]
ordenados = numeros.sort()  # ordenados es None!

# ✓ Correcto
numeros.sort()  # Modifica numeros
print(numeros)  # [1, 3, 4]

# O usa sorted()
numeros = [3, 1, 4]
ordenados = sorted(numeros)  # Retorna nueva lista
```

### 3. Olvidar que sets no tienen orden

Los sets son colecciones no ordenadas, por lo que no podés acceder a elementos por índice como lo harías con listas. Si necesitás orden y acceso por índice, usá una lista. Si necesitás tanto las ventajas de un set (unicidad, operaciones rápidas) como acceso ocasional por índice, convertí temporalmente a lista.

```python
# ✗ Incorrecto
conjunto = {3, 1, 4, 1, 5}
# primero = conjunto[0]  # TypeError

# ✓ Correcto - convertir a lista si necesitás índices
lista = list(conjunto)
primero = lista[0]
```

### 4. Copia superficial vs profunda

Cuando copiás una lista que contiene otras listas (u otros objetos mutables), una copia superficial (`copy()` o `[:]`) solo copia la lista externa. Las listas internas siguen siendo las mismas en memoria, por lo que modificarlas afecta tanto a la copia como al original. La solución, la copia profunda, está en {ref}`referencias-memoria`.

```{code-cell} ipython3
# Copia superficial - problemas con listas anidadas
original = [[1, 2], [3, 4]]
copia = original.copy()
copia[0][0] = 999
print(original)  # [[999, 2], [3, 4]] - ¡modificó el original!
```

---

(buenas-practicas-estructuras)= 
## Buenas Prácticas

### 1. Elegir la Estructura Apropiada

La elección de la estructura de datos correcta es fundamental para código eficiente y legible: sets para elementos únicos y listas para colecciones ordenadas y modificables. Esta decisión afecta tanto el rendimiento como la claridad del código.

```{code-cell} ipython3
# Para datos únicos sin orden → Set
colores_unicos = {"rojo", "verde", "azul"}

# Para colección ordenada y modificable → Lista
tareas = ["estudiar", "practicar", "descansar"]
```

### 2. Usar `in` para Verificar Pertenencia

El operador `in` es la forma idiomática en Python de verificar si un elemento está en una colección. Es mucho más legible que escribir un loop manual. Además, para sets y diccionarios, `in` es extremadamente eficiente (O(1) en promedio).

```{code-cell} ipython3
# ✓ Pythonic
if "Python" in lenguajes:
    print("Python está en la lista")

# En lugar de
encontrado = False
for lenguaje in lenguajes:
    if lenguaje == "Python":
        encontrado = True
```

### 3. Usar Métodos Apropiados

Elegir el método correcto no solo hace tu código más eficiente, sino también más expresivo. Por ejemplo, `append()` comunica claramente que estás agregando un elemento, mientras que `extend()` indica que estás agregando múltiples. Usar el método correcto hace que tu intención sea obvia para otros programadores (y para vos mismo en el futuro).

```{code-cell} ipython3
# Para agregar un elemento → append()
lista.append(5)

# Para agregar múltiples → extend()
lista.extend([6, 7, 8])

# NO uses append() en un loop para múltiples
# lista.append([6, 7, 8])  # Agrega la lista como un elemento
```

### 4. Nombrar Estructuras Descriptivamente

Los nombres de variables deben describir qué contienen, no su tipo. Nombres como `lista1` o `datos2` no comunican nada útil. En cambio, nombres como `estudiantes_aprobados` o `notas_del_parcial` hacen que el código sea autoexplicativo. Esto es especialmente importante en Python donde no hay declaraciones de tipo explícitas.

```{code-cell} ipython3
# ✓ Descriptivo
estudiantes_aprobados = ["Ana", "Bruno"]
notas_del_parcial = [7, 9, 4]

# ✗ Poco claro
lista1 = ["Ana", "Bruno"]
datos2 = [7, 9, 4]
```

---

## Ejercicios

Del [banco de enunciados](https://ingcom-unrn.github.io/enunciados-python/):

1. [Los ejercicios del capítulo 4](https://ingcom-unrn.github.io/enunciados-python/guias/capitulo-4.html), para resolver en [hijitus](https://ingcom-unrn.github.io/hijitus/).
2. Las guías que acompañan todo el curso. Están ordenadas de menor a mayor: hacé las que usan lo visto hasta este capítulo.
   - [Pruebas de escritorio en Python](https://ingcom-unrn.github.io/enunciados-python/guias/escritorio-python.html): seguir un programa con una tabla, sin la computadora.
   - [Parsons en Python](https://ingcom-unrn.github.io/enunciados-python/guias/parsons-python.html): ordenar e indentar líneas mezcladas.
   - [Depuración](https://ingcom-unrn.github.io/enunciados-python/guias/depuracion.html): encontrar errores con el depurador de hijitus.


---

(resumen-estructuras)= 
## Resumen
Repasemos las estructuras de datos que aprendiste con un mapa mental:

```{mermaid}
mindmap
  root((Estructuras<br/>de Datos))
    Listas
      Ordenadas
      Mutables
      Indexables
      Duplicados OK
    Sets
      Elementos únicos
      Sin orden
      Operaciones de conjuntos
      Mutables
```

:::::{grid} 1 1 2 2

::::{grid-item-card} Listas `[]`
Colecciones ordenadas y mutables.
```python
frutas = ["manzana", "banana"]
frutas.append("pera")
```
::::

::::{grid-item-card} Sets `{}`
Elementos únicos y sin orden.
```python
unicos = {1, 2, 3, 3}
# {1, 2, 3}
```
::::

:::::

### Tabla Comparativa Final

| Característica | Lista | Set |
| :--- | :---: | :---: |
| **Sintaxis** | `[]` | `{}` (vacío: `set()`) |
| **Ordenado** | ✓ | ✗ |
| **Mutable** | ✓ | ✓ |
| **Duplicados** | ✓ | ✗ |
| **Acceso** | Índice | No |

Las tuplas están en el {ref}`Apéndice F <referencia-tipos>` y los diccionarios en el {ref}`Apéndice C <diccionarios>`.

:::{tip} Checklist de lo aprendido

Marcá lo que ya dominás:

- [ ] Crear y manipular **listas** (append, remove, slice).
- [ ] Aplicar índices, slicing y métodos a **cadenas**, y guardar el resultado porque no se modifican.
- [ ] Usar **sets** para eliminar duplicados y operaciones de conjuntos.
- [ ] Elegir la estructura de datos adecuada para un problema.
- [ ] Iterar correctamente sobre cada estructura.

Si marcaste todo, ¡estás listo para el próximo capítulo!

:::

---

### ¿Qué sigue?

Ahora que sabés cómo guardar y organizar datos, el siguiente paso es aprender a **organizar tu código** en bloques reutilizables. En el próximo capítulo entraremos en el mundo de las **Funciones**.

```{mermaid}
graph LR
    A[Capítulo 4<br/>Listas] --> B[Capítulo 5<br/>Funciones]
    B --> C[Capítulo 6<br/>Resolver problemas]

    style A fill:#c8e6c9,stroke:#2e7d32,stroke-width:3px
    style B fill:#fff9c4,stroke:#f57f17
    style C fill:#e1f5fe,stroke:#0277bd
```

:::{important} Practica, practica, practica

**La programación NO se aprende leyendo, se aprende HACIENDO.**

No pases al siguiente capítulo hasta que puedas:
1. Resolver **todos** los ejercicios de la guía del capítulo.
2. Explicar la diferencia entre una lista y un set.
3. Crear un programa que use un set para quitar los elementos repetidos de una lista.

**Recordá:** Los mejores programadores del mundo no llegaron ahí por ser genios, sino por **practicar constantemente**. Cada error que cometas hoy es una lección que no olvidarás mañana.

¡Vamos Manaos!

:::


---

(glosario-estructuras)= 
## Glosario

```{glossary}
Colección
:  Grupo de elementos almacenados juntos. Ejemplo: `[1, 2, 3]` es una {term}`colección` de tres números. 

Elemento
:  Cada ítem individual dentro de una {term}`colección`. En `["Ana", "Bruno"]`, `"Ana"` y `"Bruno"` son elementos.

Índice
:  Posición numérica de un {term}`elemento` en una colección {term}`ordenada`. **Siempre empieza en 0**. En `["x", "y", "z"]`, `"y"` está en el índice 1.

Longitud
:  Cantidad de elementos en una {term}`colección`. Se obtiene con `len()`. Si `lista = [1, 2, 3]`, entonces `len(lista)` es 3.

Mutable
:  Una estructura que **puede cambiar** después de ser creada. Podés modificar, agregar o eliminar elementos. Ejemplo: las **listas** son mutables.

Inmutable
:  Una estructura que **no puede cambiar** después de ser creada. Para "modificarla", debés crear una nueva. Ejemplo: las **tuplas** son inmutables.

Slicing
:  Técnica para extraer una porción de una secuencia. `lista[1:3]` obtiene elementos desde el índice 1 hasta el 2 (el 3 no se incluye). También conocido como **rebanado**.

Iterable
:  Cualquier objeto que se puede recorrer {term}`elemento` por elemento con un bucle `for`. Listas, tuplas, strings, diccionarios y sets son iterables.

Key
:  Identificador único para acceder a un {term}`value` en un diccionario. En `{"nombre": "Ana"}`, `"nombre"` es la clave. También se conoce como **key** en inglés.

Value
:  Dato asociado a una {term}`key` en un diccionario. En `{"edad": 25}`, `25` es el valor. También se conoce como **value** en inglés.

Par key-value
:  Combinación de una {term}`key` y su {term}`value` correspondiente. `"ciudad": "Rosario"` es un par clave-valor.

Mapping
:  Relación que asocia claves únicas con valores. Los diccionarios son estructuras de mapeo (mapping).

Unicidad
:  Propiedad de los sets donde cada {term}`elemento` aparece solo una vez. En `{1, 2, 2, 3}`, el resultado es `{1, 2, 3}`.

Ordenada
:  Colección donde los elementos mantienen su posición. Listas y tuplas son ordenadas.

Desordenada
:  Colección donde no hay orden garantizado. Los sets son desordenados (aunque Python 3.7+ mantiene orden de inserción en diccionarios).

Comprehension
:  Sintaxis compacta para crear colecciones basadas en otras colecciones. Ejemplo: `[x*2 for x in range(5)]` crea `[0, 2, 4, 6, 8]`.

Anidado
:  Estructura dentro de otra estructura. `[[1, 2], [3, 4]]` es una lista anidada (lista de listas). También conocido como **nested** en inglés.

Empaquetado
:  Agrupar múltiples valores en una tupla. Ejemplo: `coords = (10, 20)` empaqueta dos valores. También conocido como **packing** en inglés.

Desempaquetado
:  Extraer valores de una tupla a variables individuales. Ejemplo: `x, y = (10, 20)` desempaqueta los valores en `x=10, y=20`. También conocido como **unpacking** en inglés.
```

---

% deckard export apunte: inicio (generado: no editar a mano)
:::{seealso} Ejercicios para practicar
- **[Listas](https://ingcom-unrn.github.io/enunciados-python/consignas/listas/tema-listas.html)**: 9 ejercicios en el banco de enunciados.
  - [Índice fuera de rango](https://ingcom-unrn.github.io/enunciados-python/consignas/listas/depurar-indice-fuera-de-rango.html) · B3 · ~10 min
  - [Modificar lista](https://ingcom-unrn.github.io/enunciados-python/consignas/listas/escritorio-modificar-lista.html) · B3 · ~10 min
  - [Recorrido de lista](https://ingcom-unrn.github.io/enunciados-python/consignas/listas/escritorio-recorrido-de-lista.html) · B3 · ~10 min
  - [Lista mutada en bucle](https://ingcom-unrn.github.io/enunciados-python/consignas/listas/depurar-lista-mutada-en-bucle.html) · B3 · ~10 min
  - [Búsqueda del mayor](https://ingcom-unrn.github.io/enunciados-python/consignas/listas/escritorio-busqueda-del-mayor.html) · B3 · ~10 min
- **[Diccionarios](https://ingcom-unrn.github.io/enunciados-python/consignas/diccionarios/tema-diccionarios.html)**: 1 ejercicios en el banco de enunciados.
  - [Error en diccionario](https://ingcom-unrn.github.io/enunciados-python/consignas/diccionarios/depurar-error-en-diccionario.html) · B3 · ~10 min

Desde la página de cada ejercicio, «▶ Abrir en hijitus» lo abre en [hijitus](https://ingcom-unrn.github.io/hijitus/), el entorno del curso:
ahí lo resolvés en texto o con bloques, y lo ejecutás y depurás paso a paso.
:::
% deckard export apunte: fin
