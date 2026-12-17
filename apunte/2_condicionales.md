---
title: Condicionales
short_title: Condicionales
subtitle: Programas que toman decisiones con if, elif y else.
---

(control-flujo)=
# Condicionales

:::{note} En este capítulo

**Vas a poder:**
- Hacer que un programa tome decisiones con `if`, `elif` y `else`.
- Combinar condiciones con `and`, `or` y `not`, y anidar decisiones.
- Clasificar valores en rangos sin dejar casos afuera.

**Antes de empezar:** el {ref}`capítulo 1 <fundamentos>`, sobre todo los
operadores de comparación y lógicos.

**Tiempo estimado:** 2 a 3 horas.

:::
<!-- {note} En este capítulo -->

::::{tip} Mapa del capítulo
:class: dropdown

:::{mermaid}

graph TD
    A[Introducción] --> B[if simple]
    B[if simple] --> C[if-else]
    C[if-else] --> D[if-elif-else]
    D[if-elif-else] --> E[Condiciones anidadas]
    E[Condiciones anidadas] --> F[Ejemplos prácticos]

:::
<!-- {mermaid} -->

::::
<!-- {tip} Mapa del capítulo -->

## Introducción y Motivación

### ¿Qué es el Control de Flujo?

Hasta ahora, tus programas han sido como seguir una receta paso a paso: hacés
**una cosa tras otra**, siempre en el mismo orden. Pero los programas reales
necesitan ser **inteligentes**:

**Sin Control de Flujo**

``` python
# Programa "tonto"
print("Buenos días")
print("Buenas tardes")
print("Buenas noches")
# Siempre saluda igual...
```
<!-- python -->

**Con Control de Flujo**

% chequeo: omitir
```{code-block} python
:linenos:
# Programa "inteligente"
hora = 14
if hora < 12:
    print("Buenos días")
elif hora < 20:
    print("Buenas tardes")
else:
    print("Buenas noches")
# ¡Saluda según la hora! 

```
<!-- {code-block} python -->

:::{dibu}

type: number_line
range: [0, 24]
step: 4
guides: true
lines:
  - label: "hora < 12"
    intervals:
      - {from: 0, to: 12, rightOpen: true, label: "Buenos días", color: amber}
  - label: "elif hora < 20"
    intervals:
      - {from: 12, to: 20, rightOpen: true, label: "Buenas tardes", color: blue}
  - label: "else"
    intervals:
      - {from: 20, to: 24, label: "Buenas noches", color: purple}

:::
<!-- {dibu} -->

### Analogía del Semáforo

Imaginate que sos un auto en una intersección:

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}

type: flowchart
steps:
  - "Llego al semáforo"
  - if: "está en verde"
    then:
      - "Paso"
    else:
      - if: "está en amarillo"
        then:
          - "Freno con cuidado"
        else:
          - "Me detengo (rojo)"

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}

type: flowchart
steps:
  - "Llego al semáforo"
  - if: "está en verde"
    then:
      - "Paso"
    else:
      - if: "está en amarillo"
        then:
          - "Freno con cuidado"
        else:
          - "Me detengo (rojo)"
style: blockly

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

Eso es **{term}`control de flujo`**: tu programa “mira” la situación y
**decide** qué hacer, como vos decidís según el color del semáforo.

:::{important} ¿Por qué es tan importante?

El {term}`control de flujo` es lo que convierte una secuencia fija de
instrucciones en un programa que puede:

- **Tomar decisiones** basadas en datos.
- **Evitar repetir código** (no copies y pegues 100 veces).
- **Crear programas interactivos** que responden al usuario.
- **Manejar diferentes escenarios** en el mismo programa.

:::
<!-- {important} ¿Por qué es tan importante? -->

### Ejemplos del Mundo Real

Todos estos usan {term}`control de flujo`:

- **Cajero Automático:** ¿El PIN es correcto? (decisión); permitir 3 intentos
  (repetición, cap. 3); repetir hasta elegir “Salir” (menú).
- **Videojuego:** ¿El jugador chocó? (decisión); lazo principal del juego
  (repetición, cap. 3); ¿quedan vidas? (validación).
- **Termostato:** ¿Temperatura baja? (decisión); revisar cada minuto
  (repetición, cap. 3); encender/apagar calefacción (acción).
- **Aplicación de Mensajes:** ¿Hay conexión? (decisión); revisar nuevos mensajes
  (repetición, cap. 3); ¿mensaje válido? (validación).

### Decisiones y Repeticiones

El control de flujo tiene dos herramientas. Las **decisiones** eligen qué camino
sigue el programa según los datos; las **repeticiones** vuelven a ejecutar un
bloque mientras haga falta. Los ejemplos de arriba combinan las dos.

Este capítulo trata las decisiones: `if`, `elif` y `else`. El {ref}`capítulo 3 <lazos-capitulo>` trata las repeticiones.

---

(condicionales)=
## Estructuras Condicionales

### ¿Qué son las Condicionales? 

Las **condicionales** son como las bifurcaciones en un camino: según la
situación, tu programa toma un camino u otro.

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}

- type: flowchart
  steps:
  - if: "edad >= 18"
    then:
      - {io: 'print("Sos mayor de edad")'}
      - {io: 'print("Podés votar")'}

- type: number_line
  range: [12, 23]
  notation: brackets
  subticks: 1
  step: 1
  intervals:
    - { interval: "(-inf, 18]", color: "#1d4ed8", style: hatch, label: "Menor de
      edad" }
    - { interval: "(18, +inf)", color: amber, style: bar, label: "Mayor de edad"
      }

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}

- type: flowchart
  steps:
    - if: "edad >= 18"
      then:
        - {io: 'print("Sos mayor de edad")'}
        - {io: 'print("Podés votar")'}
  style: blockly
- type: number_line
  range: [12, 23]
  notation: brackets
  subticks: 1
  step: 1
  intervals:
    - { interval: "(-inf, 18)", color: "#1d4ed8", style: hatch, label: "No entra
      al if" }
    - { interval: "[18, +inf)", color: amber, style: bar, label: "Mayor de edad"
      }

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

::::{tip} Analogía: El Guardia de Seguridad

Imaginate un guardia en la entrada de un boliche:

``` python
edad = 17

if edad >= 18:
    print("¡Bienvenido! Pasá")  # Solo si cumple la condición
    
print("Que tengas buen día")  # Esto se ejecuta siempre
```
<!-- python -->

- **Si** tenés 18+ → te deja pasar Y te saluda.
- **Si** tenés menos → solo te saluda.

El guardia **decide** basándose en tu edad. ¡Eso es una condicional!

::::
<!-- {tip} Analogía: El Guardia de Seguridad -->

---

### La Estructura `if` Simple

La forma más básica: “Si se cumple esto, hacé aquello”.

:::{code-cell} ipython3

edad = 18

if edad >= 18:
    print("Sos mayor de edad")
    print("Podés votar")
    
print("Este mensaje se muestra siempre")

:::
<!-- {code-cell} ipython3 -->

#### Anatomía del `if`

% hijitus: no
``` python
if edad >= 18:
    print("Mayor")
    print("Votar")
print("Fin")
```
<!-- python -->

1. **`if`** → palabra clave.
2. **`edad >= 18`** → condición (True/False).
3. **`:`** → dos puntos (obligatorio).
4. **Indentación** → define el bloque.
5. **Sin indentar** → fuera del if.

:::{dibu}
:label: fig-anatomia-if
:caption: Anatomía de un bloque `if` con guías de indentación.
:align: center
type: code_anatomy
lang: python
showIndent: true
code: |
  if edad >= 18:
      print("Mayor")
      print("Votar")
  print("Fin")
annotations:
  - {line: 1, match: "if", label: "Palabra clave", pos: top}
  - {line: 1, match: "edad >= 18", label: "Condición (bool)", pos: top}
  - {line: 1, match: ":", label: "Dos puntos", pos: right}
  - {line: 2, match: 'print("Mayor")', label: "Dentro del if (4 espacios)", pos:
    right}
  - {line: 4, match: 'print("Fin")', label: "Fuera del if (siempre corre)", pos:
    right}

:::
<!-- {dibu} -->

::::{important} Indentación: ¡La Clave en Python!

Python es **especial**: usa **espacios** para definir {term}`bloques <Bloque>`
de código (no llaves `{}` como otros lenguajes).

Esto significa que:

1. Si no hay indentación, hay un error de sintaxis.
2. Si hay indentación, pero no en todas las instrucciones que queremos agrupar,
   nos vamos a encontrar con algo que anda, ¡pero no como esperamos!

:::{figure} ./2_condicionales/indentacion.svg
:label: fig-indentacion
:alt: Indentación
:align: center
:width: 90%

Indentación en bloques condicionales.

:::
<!-- {figure} ./2_condicionales/indentacion.svg -->

**Reglas:**
- ✓ Usá **4 espacios** por nivel.
- ✓ Sé **consistente** (siempre 4).
- ✓ Revisá que las instrucciones que deben ir juntas en el bloque, _lo están_.
- ✗ NO mezcles espacios con tabuladores.
- ✗ NO olvidar los dos puntos `: `.

% hijitus: no
```{code-block} python
:linenos:
# ✓ CORRECTO
if edad >= 18:
    print("Mayor de edad")  # 4 espacios
    print("Podés votar")    # 4 espacios

# ✗ ERROR: Sin indentación
if edad >= 18:
print("Mayor de edad")  # IndentationError!

# ✗ ERROR: Inconsistente
if edad >= 18:
  print("Esto")    # 2 espacios
    print("Malo")  # 4 espacios - ¡No funciona!

```
<!-- {code-block} python -->

> Aunque los editores de texto para programar nos ayudan con este tema, es
  importante para que no nos encontremos con sorpresas al copiar y pegar, o si
  por alguna razón no tenemos acceso a un editor de textos apropiado.

::::
<!-- {important} Indentación: ¡La Clave en Python! -->

**Experimentá con `if`:**

:::{code-cell} ipython3

# Probá cambiando los valores
temperatura = 25

if temperatura > 30:
    print("Hace mucho calor!")
    print("   Mejor quedarse adentro")

if temperatura < 10:
    print("Hace mucho frío!")
    print("   Abrigate bien")

if temperatura >= 10 and temperatura <= 30:
    print("Temperatura agradable")
    print("   Buen día para salir")

print(f"Temperatura actual: {temperatura}°C")

:::
<!-- {code-cell} ipython3 -->

:::{dibu}

type: number_line
range: [0, 40]
step: 5
guides: true
lines:
  - label: "temperatura < 10"
    intervals:
      - {from: -inf, to: 10, rightOpen: true, label: "Mucho frío", color: blue}
  - label: "10 <= temperatura <= 30"
    intervals:
      - {from: 10, to: 30, label: "Agradable", color: green}
  - label: "temperatura > 30"
    intervals:
      - {from: 30, to: inf, leftOpen: true, label: "Mucho calor", color: red}

:::
<!-- {dibu} -->

### La Estructura `if-else`: Dos Caminos

A veces necesitás hacer **una cosa** si se cumple, y **otra cosa diferente** si
no se cumple. Ahí usás `if-else`.

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}

- type: flowchart
  steps:
    - if: "edad >= 18"
      then:
        - {io: 'print("Sos mayor de edad")'}
        - {io: 'print("Podés votar")'}
      else:
        - {io: 'print("Sos menor de edad")'}
        - {io: 'print("Todavía no podés votar")'}
- type: number_line
  range: [0, 30]
  step: 5
  guides: true
  lines:
    - label: "edad >= 18"
      intervals:
        - {from: 18, to: inf, label: "Mayor de edad", color: green}
    - label: "else (edad < 18)"
      intervals:
        - {from: 0, to: 18, rightOpen: true, label: "Menor de edad", color: red}

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}

- type: flowchart
  steps:
    - if: "edad >= 18"
      then:
        - {io: 'print("Sos mayor de edad")'}
        - {io: 'print("Podés votar")'}
      else:
        - {io: 'print("Sos menor de edad")'}
        - {io: 'print("Todavía no podés votar")'}
  style: blockly
- type: number_line
  range: [0, 30]
  step: 5
  guides: true
  lines:
    - label: "edad >= 18"
      intervals:
        - {from: 18, to: inf, label: "Mayor de edad", color: green}
    - label: "else (edad < 18)"
      intervals:
        - {from: 0, to: 18, rightOpen: true, label: "Menor de edad", color: red}

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

::::{tip} Analogía: Moneda al Aire

Tirás una moneda:
- **Si** sale cara → ganás
- **Si** sale cruz (`else`) → perdés

``` python
moneda = "cara"

if moneda == "cara":
    print("¡Ganaste!")
else:
    print("Perdiste")
```
<!-- python -->

**Siempre pasa UNA de las dos cosas**, nunca ambas.

::::
<!-- {tip} Analogía: Moneda al Aire -->

:::{code-cell} ipython3

edad = 16

if edad >= 18:
    print("Sos mayor de edad")
    print("Podés votar")
else:
    print("Sos menor de edad")
    print("Todavía no podés votar")
    
print("Gracias por consultar")

:::
<!-- {code-cell} ipython3 -->

:::{note} ¿Cuándo usar `if-else`?

Usá `if-else` cuando:
- Hay **exactamente 2 opciones** (blanco o negro, sí o no).
- **Siempre** querés hacer algo (una cosa u otra).
- Las opciones son **excluyentes** (no pueden pasar las dos).

**Ejemplos:**
- Aprobar/Reprobar un examen.
- Día/Noche.
- Par/Impar.
- Usuario logueado / No logueado.

:::
<!-- {note} ¿Cuándo usar `if-else`? -->

**Comparación visual:**

**Solo `if`**

% hijitus: no
``` python
if soleado:
    print("¡Vamos al parque!")
# Si no es soleado, no pasa nada
```
<!-- python -->

**Problema:** ¿Y si llueve?

**Con `if-else`**

% hijitus: no
``` python
if soleado:
    print("¡Vamos al parque!")
else:
    print("Nos quedamos en casa")
# Siempre hacemos algo ✓
```
<!-- python -->

**Mejor:** Cubrimos ambos casos ✓

### La Estructura `if-elif-else`: Múltiples Caminos 

Cuando tenés **más de 2 opciones** a elegir, usás `elif` (abreviación de “else
if”).

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}

- type: flowchart
  steps:
    - {io: 'nota = int(input("Nota: "))'}
    - if: "nota >= 90"
      then:
        - {io: 'print("Excelente - A")'}
      else:
        - if: "nota >= 70"
          then:
            - {io: 'print("Muy Bueno - B")'}
          else:
            - if: "nota >= 60"
              then:
                - {io: 'print("Bueno - C")'}
              else:
                - if: "nota >= 40"
                  then:
                    - {io: 'print("Regular - D")'}
                  else:
                    - {io: 'print("Insuficiente - F")'}
- type: number_line
  range: [0, 100]
  step: 10
  guides: true
  lines:
    - label: "nota >= 90"
      intervals:
        - {from: 90, to: 100, label: "Excelente - A", color: green}
    - label: "nota >= 70"
      intervals:
        - {from: 70, to: 90, rightOpen: true, label: "Muy Bueno - B", color:
          blue}
    - label: "nota >= 60"
      intervals:
        - {from: 60, to: 70, rightOpen: true, label: "Bueno - C", color: amber}
    - label: "nota >= 40"
      intervals:
        - {from: 40, to: 60, rightOpen: true, label: "Regular - D", color:
          orange}
    - label: "else"
      intervals:
        - {from: 0, to: 40, rightOpen: true, label: "Insuficiente - F", color:
          red}

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}

- type: flowchart
  steps:
    - {io: 'nota = int(input("Nota: "))'}
    - if: "nota >= 90"
      then:
        - {io: 'print("Excelente - A")'}
      else:
        - if: "nota >= 70"
          then:
            - {io: 'print("Muy Bueno - B")'}
          else:
            - if: "nota >= 60"
              then:
                - {io: 'print("Bueno - C")'}
              else:
                - if: "nota >= 40"
                  then:
                    - {io: 'print("Regular - D")'}
                  else:
                    - {io: 'print("Insuficiente - F")'}
  style: blockly
- type: number_line
  range: [0, 100]
  step: 10
  guides: true
  lines:
    - label: "nota >= 90"
      intervals:
        - {from: 90, to: 100, label: "Excelente - A", color: green}
    - label: "nota >= 70"
      intervals:
        - {from: 70, to: 90, rightOpen: true, label: "Muy Bueno - B", color:
          blue}
    - label: "nota >= 60"
      intervals:
        - {from: 60, to: 70, rightOpen: true, label: "Bueno - C", color: amber}
    - label: "nota >= 40"
      intervals:
        - {from: 40, to: 60, rightOpen: true, label: "Regular - D", color:
          orange}
    - label: "else"
      intervals:
        - {from: 0, to: 40, rightOpen: true, label: "Insuficiente - F", color:
          red}

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

::::{tip} Analogía: El Semáforo de 4 Luces

Imaginate un semáforo especial con 4 luces que indica velocidades:

```{code-block} python
:linenos:
velocidad = 80

if velocidad > 120:
    print("¡Peligro! Muy rápido")
elif velocidad > 80:
    print("Cuidado, reducí velocidad")
elif velocidad > 40:
    print("Velocidad normal, bien")
else:
    print("Muy lento, podés acelerar")

```
<!-- {code-block} python -->

Python revisa **en orden** hasta encontrar la primera que es verdadera. Una vez
que encuentra una, **se detiene y no revisa las demás**.

:::{dibu}

type: number_line
range: [0, 150]
step: 20
guides: true
lines:
  - label: "velocidad > 120"
    intervals:
      - {from: 120, to: inf, leftOpen: true, label: "Peligro", color: red}
  - label: "elif velocidad > 80"
    intervals:
      - {from: 80, to: 120, leftOpen: true, label: "Cuidado", color: orange}
  - label: "elif velocidad > 40"
    intervals:
      - {from: 40, to: 80, leftOpen: true, label: "Normal", color: green}
  - label: "else"
    intervals:
      - {from: 0, to: 40, label: "Muy lento", color: blue}

:::
<!-- {dibu} -->

::::
<!-- {tip} Analogía: El Semáforo de 4 Luces -->

#### Ejemplo Completo: Sistema de Calificaciones

:::{code-cell} ipython3

nota = 85

if nota >= 90:
    print("Excelente - Calificación: A")     # 1.
    print("   ¡Felicitaciones!")
elif nota >= 70:
    print("Muy Bueno - Calificación: B")     # 2. ✓
    print("   Buen trabajo")
elif nota >= 60:
    print("Bueno - Calificación: C")         # 3.
    print("   Aprobado")
elif nota >= 40:
    print("Regular - Calificación: D")       # 4.
    print("   Necesitás mejorar")
else:
    print("Insuficiente - Calificación: F")  # 5.
    print("   Reprobado")

print(f"\nTu nota fue: {nota}")

:::
<!-- {code-cell} ipython3 -->

#### ¿Cómo Funciona?

**Flujo de evaluación para `nota = 85`**

- **1.** ¿`nota >= 90`? → *No* (85 < 90)
   Pasa a la siguiente

- **2.** ¿`nota >= 70`? → **¡Sí!** (85 >= 70)  
   ✓ Ejecuta este bloque  
   **Se detiene acá**, NO se evalúa el resto

- **3.** ~~ ¿`nota >= 60`? ~~ → No se evalúa
- **4.** ~~ ¿`nota >= 40`? ~~ → No se evalúa
- **5.** ~~ `else` ~~ → No se ejecuta

::::{danger} ¡Cuidado con el orden!

El **orden es fundamental**. Python evalúa de arriba hacia abajo y ejecuta
**solo la primera** condición verdadera:

**✓ CORRECTO**

```{code-block} python
:linenos:
numero = 85

# Orden: más restrictivo → menos
if numero >= 90:
    print("A")
elif numero >= 80:
    print("B")  # ✓ Esta se ejecuta
elif numero >= 70:
    print("C")
else:
    print("F")

```
<!-- {code-block} python -->

**Funciona bien:** 85 no pasa el primer filtro, pero sí el segundo.

:::{dibu}

type: number_line
range: [50, 100]
step: 10
guides: true
probes:
  - {value: 85, label: "numero = 85"}
lines:
  - label: "numero >= 90"
    intervals:
      - {from: 90, to: 100, label: "A", color: green}
  - label: "elif >= 80"
    intervals:
      - {from: 80, to: 90, rightOpen: true, label: "B", color: blue}
  - label: "elif >= 70"
    intervals:
      - {from: 70, to: 80, rightOpen: true, label: "C", color: amber}
  - label: "else"
    intervals:
      - {from: 50, to: 70, rightOpen: true, label: "F", color: red}

:::
<!-- {dibu} -->

**✗ INCORRECTO**

```{code-block} python
:linenos:
numero = 85

# Con el orden invertido, obtenemos el resultado incorrecto
if numero >= 70:
    print("C+")  # ✗ ¡Siempre gana!
elif numero >= 80:
    print("B")   # Nunca se alcanza
elif numero >= 90:
    print("A")   # Nunca se alcanza

```
<!-- {code-block} python -->

**Problema:** La primera condición "atrapa" todos los números >= 70, las
siguientes nunca se ejecutan.

:::{dibu}

type: number_line
range: [50, 100]
step: 10
guides: true
probes:
  - {value: 85, label: "numero = 85"}
lines:
  - label: "if >= 70"
    intervals:
      - {from: 70, to: 100, label: "C+ (atrapa todo)", color: red}
  - label: "elif >= 80"
    intervals:
      - {from: 80, to: 100, unreachable: true, label: "Nunca se alcanza"}
  - label: "elif >= 90"
    intervals:
      - {from: 90, to: 100, unreachable: true, label: "Nunca se alcanza"}

:::
<!-- {dibu} -->

::::
<!-- {danger} ¡Cuidado con el orden! -->

**Regla de oro:** Siempre ordená de **más específico/restrictivo** a **menos
específico**.

#### Comparación: `if` múltiple vs `if`-`elif`-`else`

**Múltiples `if` separados**

```{code-block} python
:linenos:
edad = 25

if edad >= 18:
    print("Adulto")
if edad >= 13:
    print("Adolescente")
if edad >= 0:
    print("Persona")

```
<!-- {code-block} python -->

**Resultado:**
```
Adulto
Adolescente
Persona
```

**Se ejecutan TODAS las que sean `True`**

Como son tres estructura{s} {term}`condicional{es} <Condicional>` separadas,
obtenemos tres resultados diferentes.

:::{dibu}

type: number_line
range: [0, 30]
step: 5
guides: true
probes:
  - {value: 25, label: "edad = 25"}
lines:
  - label: "if >= 18"
    intervals:
      - {from: 18, to: inf, label: "Adulto", color: green}
  - label: "if >= 13"
    intervals:
      - {from: 13, to: inf, label: "Adolescente", color: blue}
  - label: "if >= 0"
    intervals:
      - {from: 0, to: inf, label: "Persona", color: amber}

:::
<!-- {dibu} -->

**Con `if-elif-else`**

```{code-block} python
:linenos:
edad = 25

if edad >= 18:
    print("Adulto")
elif edad >= 13:
    print("Adolescente")
elif edad >= 0:
    print("Persona")

```
<!-- {code-block} python -->

**Resultado:**
```
Adulto
```

**Se ejecuta SOLO LA PRIMERA `True`**

Como es una única estructura condicional, obtenemos un solo resultado, el
primero que coincida.

:::{dibu}

type: number_line
range: [0, 30]
step: 5
guides: true
probes:
  - {value: 25, label: "edad = 25"}
lines:
  - label: "if >= 18"
    intervals:
      - {from: 18, to: inf, label: "Adulto", color: green}
  - label: "elif >= 13"
    intervals:
      - {from: 13, to: 18, rightOpen: true, label: "Adolescente", color: blue}
  - label: "elif >= 0"
    intervals:
      - {from: 0, to: 13, rightOpen: true, label: "Persona", color: amber}

:::
<!-- {dibu} -->

**Experimentá con diferentes valores:**

:::{code-cell} ipython3

# Programa: Recomendación de actividad según la temperatura
temperatura = 25

if temperatura >= 35:
    print("¡Mucho calor!")
    print("   Recomendación: Quedáte en casa con AC")
elif temperatura >= 25:
    print("Clima cálido")
    print("   Recomendación: Playa o pileta")
elif temperatura >= 15:
    print(" Clima agradable")
    print("   Recomendación: Caminar o hacer deporte")
elif temperatura >= 5:
    print("Hace frío")
    print("   Recomendación: Abrigate bien")
else:
    print("¡Mucho frío!")
    print("   Recomendación: Quedáte adentro")

print(f"\nTemperatura actual: {temperatura}°C")

:::
<!-- {code-cell} ipython3 -->

:::{dibu}

type: number_line
range: [-5, 45]
step: 5
guides: true
lines:
  - label: ">= 35"
    intervals:
      - {from: 35, to: inf, label: "Mucho calor", color: red}
  - label: "elif >= 25"
    intervals:
      - {from: 25, to: 35, rightOpen: true, label: "Cálido", color: orange}
  - label: "elif >= 15"
    intervals:
      - {from: 15, to: 25, rightOpen: true, label: "Agradable", color: green}
  - label: "elif >= 5"
    intervals:
      - {from: 5, to: 15, rightOpen: true, label: "Frío", color: blue}
  - label: "else"
    intervals:
      - {from: -inf, to: 5, rightOpen: true, label: "Mucho frío", color: purple}

:::
<!-- {dibu} -->

### Condiciones Anidadas: `if` dentro de `if`

A veces necesitás verificar **una cosa dentro de otra**, como muñecas rusas. Eso
se llama **anidamiento**.

::::{tip} Analogía: Seguridad del Banco

Para entrar a la bóveda de un banco:
1. **Primero** verifican tu ID.
2. **Si** tu ID es correcta, **entonces** verifican tu huella.
3. **Si** ambas son correctas → Acceso permitido.

```{code-block} python
:linenos:
id_correcta = True
huella_correcta = True

if id_correcta:
    print("✓ ID verificada")
    if huella_correcta:
        print("✓ Huella verificada")
        print("   Acceso permitido a la bóveda")
    else:
        print("✗ Huella incorrecta - Acceso denegado")
else:
    print("✗ ID incorrecta - Acceso denegado")

```
<!-- {code-block} python -->

::::
<!-- {tip} Analogía: Seguridad del Banco -->

**Ejemplo clásico:**

:::{code-cell} ipython3

edad = 20
tiene_licencia = True

if edad >= 18:
    print("✓ Tenés la edad mínima")
    if tiene_licencia:
        print("✓ Tenés licencia")
        print("¡Podés manejar!")
    else:
        print("✗ No tenés licencia")
        print(" Necesitás obtener la licencia primero")
else:
    print("✗ Sos menor de edad")
    print("Sos muy chico para manejar")

:::
<!-- {code-cell} ipython3 -->

#### Simplificación con Operadores Lógicos

Es común que podamos **simplificar** usando `and` en lugar de anidar cuando la
cantidad de resultados posibles es reducida.

**Anidado (más detallado)**

% hijitus: no
``` python
if edad >= 18:
    if tiene_licencia:
        print("Podés manejar")
else:
    print("No podes manejar")
```
<!-- python -->

Cuando solo necesitamos dos salidas, no es necesario utilizar un segundo `if`.

**Con `and` (más simple)**

% hijitus: no
``` python
if edad >= 18 and tiene_licencia:
    print("Podés manejar")
else:
    print("No podes manejar")
```
<!-- python -->

Al unificar las dos condiciones, simplificamos el código a un único nivel de
{term}`indentación`.

:::{tip} ¿Cuándo anidar vs cuándo usar `and`?

**Usá anidamiento cuando:**
- Querés mostrar mensajes diferentes en ambas partes del condicional.
- La lógica de cada nivel es independiente.
- Necesitás hacer acciones diferentes en cada paso.

**Usá `and` cuando:**
- Todas las condiciones deben ser `True` al mismo tiempo.
- Solo necesitas dos caminos en una condición múltiple.
- Querés código más simple y legible.

**Regla general:** Si podés usar `and`, mejor; hará que el código sea más
simple.

:::
<!-- {tip} ¿Cuándo anidar vs cuándo usar `and`? -->

**Ejemplo combinado:**

:::{code-cell} ipython3

# Sistema de acceso a un club
edad = 21
es_socio = True
tiene_invitacion = False

if edad >= 18:
    if es_socio:
        print("Bienvenido, socio!")
        print("   Entrada gratuita")
    elif tiene_invitacion:
        print("Entrada con invitación")
        print("   Acceso permitido")
    else:
        print("Entrada: $50000")
        print("   Podés pagar en la entrada")
else:
    print("Lo sentimos, solo mayores de 18")
    print("   No podés ingresar")

:::
<!-- {code-cell} ipython3 -->

:::{note} Condicionales complejos

No lo hemos explorado en los ejemplos, pero los condicionales lógicos, ¡pueden
ser realmente complicados!

Por ejemplo:
% hijitus: no
```{code-block} python
:linenos:
puede_acceder = (es_mayor or tiene_permiso) and tiene_dinero and en_bariloche
# Puede entrar si: 
#    - tiene la edad o está autorizado, 
#    - aparte de tambien:
#    - tiene que tener plata y 
#    - tiene que estar en Bariloche.

```
<!-- {code-block} python -->

Y tan complicado como sea necesario, pero la clave acá está en que **el
resultado final** es un “sí” o un “no”. Este condicional no nos indicaría *la
razón* por la cual entró o no, solo el resultado final.

:::
<!-- {note} Condicionales complejos -->

::::{note} Para profundizar: valores «truthy» y «falsy»
:class: dropdown


En Python, ciertos valores se consideran “falsos” en un contexto booleano:
- `False`, `None`, `0`, `0.0`.
- [Secuencias](./4_estructuras.md) vacías: `""`, `[]`, `{}`, `()`.

Todos los demás valores se consideran “verdaderos”. Sin embargo, según las
buenas prácticas, es preferible ser **explícito**:

:::{code-cell} ipython3

nombre = ""

# Menos claro (aunque funciona)
if nombre:
    print("Tiene nombre")

# ✓ Más claro y explícito
if len(nombre) > 0:
    print("Tiene nombre")

# O mejor aún
if nombre != "":
    print("Tiene nombre")
# Pero documentalo si no es obvio

:::
<!-- {code-cell} ipython3 -->

::::
<!-- {note} Para profundizar: valores «truthy» y «falsy» -->

### Para practicar

::::{exercise}
:label: ej-c-predecir-if

¿Qué muestra este programa? Respondé para `temperatura = 25`, después para `30`
y después para `5`.

```{code-block} python
:linenos:
temperatura = 25
if temperatura > 30:
    print("Hace calor")
elif temperatura > 20:
    print("Está lindo")
elif temperatura > 10:
    print("Está fresco")
else:
    print("Hace frío")
print("Fin")

```
<!-- {code-block} python -->

::::
<!-- {exercise} -->

::::{solution} ej-c-predecir-if
:class: dropdown

- Con `25`: `Está lindo` y `Fin`.
- Con `30`: `Está lindo` y `Fin`. `30 > 30` es falso, así que no entra en la
  primera rama.
- Con `5`: `Hace frío` y `Fin`.

Sólo se ejecuta **una** rama: la primera cuya condición es verdadera. `Fin` se
muestra siempre, porque está fuera del `if` (no tiene sangría).

:::{dibu}

type: number_line
range: [0, 40]
step: 5
guides: true
lines:
  - label: "> 30"
    intervals:
      - {from: 30, to: inf, leftOpen: true, label: "Hace calor", color: red}
  - label: "elif > 20"
    intervals:
      - {from: 20, to: 30, leftOpen: true, label: "Está lindo", color: green}
    points:
      - {value: 25, label: "25", color: green}
      - {value: 30, label: "30", color: green}
  - label: "elif > 10"
    intervals:
      - {from: 10, to: 20, leftOpen: true, label: "Está fresco", color: blue}
  - label: "else"
    intervals:
      - {from: -inf, to: 10, label: "Hace frío", color: purple}
    points:
      - {value: 5, label: "5", color: purple}

:::
<!-- {dibu} -->

::::
<!-- {solution} ej-c-predecir-if -->

::::{exercise}
:label: ej-c-orden-elif

Con la nota `9`, este programa muestra `Aprobado` en lugar de `Promocionado`.
Encontrá el error y corregilo.

% hijitus: entrada 8
```{code-block} python
:linenos:
nota = int(input("Nota: "))
if nota >= 4:
    print("Aprobado")
elif nota >= 7:
    print("Promocionado")
else:
    print("Desaprobado")

```
<!-- {code-block} python -->

::::
<!-- {exercise} -->

::::{solution} ej-c-orden-elif
:class: dropdown

Con `9`, la primera condición (`9 >= 4`) ya es verdadera, así que nunca se llega
a preguntar `nota >= 7`. Las condiciones más exigentes tienen que ir primero:

% hijitus: entrada 8
```{code-block} python
:linenos:
nota = int(input("Nota: "))
if nota >= 7:
    print("Promocionado")
elif nota >= 4:
    print("Aprobado")
else:
    print("Desaprobado")

```
<!-- {code-block} python -->

Python no da ningún error: es un error de lógica. Por eso conviene probar con un
caso de cada rama (por ejemplo 9, 5 y 2).

:::{dibu}

- type: number_line
  title: "✗ Orden incorrecto (nota >= 4 atrapa el 9)"
  range: [0, 10]
  step: 1
  guides: true
  lines:
    - label: "if >= 4"
      intervals:
        - {from: 4, to: 10, label: "Aprobado (atrapa todo)", color: red}
      points:
        - {value: 9, label: "9", color: red}
    - label: "elif >= 7"
      intervals:
        - {from: 7, to: 10, style: hatch, label: "Nunca se alcanza", color:
          gray}
    - label: "else"
      intervals:
        - {from: 0, to: 4, rightOpen: true, label: "Desaprobado", color: blue}
- type: number_line
  title: "✓ Orden correcto (más restrictivo primero)"
  range: [0, 10]
  step: 1
  guides: true
  lines:
    - label: "if >= 7"
      intervals:
        - {from: 7, to: 10, label: "Promocionado", color: green}
      points:
        - {value: 9, label: "9", color: green}
    - label: "elif >= 4"
      intervals:
        - {from: 4, to: 7, rightOpen: true, label: "Aprobado", color: blue}
      points:
        - {value: 5, label: "5", color: blue}
    - label: "else"
      intervals:
        - {from: 0, to: 4, rightOpen: true, label: "Desaprobado", color: red}
      points:
        - {value: 2, label: "2", color: red}

:::
<!-- {dibu} -->

::::
<!-- {solution} ej-c-orden-elif -->

::::{exercise}
:label: ej-c-flujo-a-python

Escribí en Python el algoritmo de este diagrama de flujo. Después armá en
hijitus el mismo programa con bloques.

:::{dibu}

type: flowchart
start: INICIO
end: FIN
steps:
  - {io: "LEER n"}
  - if: "n % 2 == 0"
    then:
      - {io: "MOSTRAR \"par\""}
    else:
      - {io: "MOSTRAR \"impar\""}

:::
<!-- {dibu} -->

::::
<!-- {exercise} -->

::::{solution} ej-c-flujo-a-python
:class: dropdown

Cada símbolo se traduce a una instrucción. El rombo es el `if`, sus dos salidas
son las dos ramas y el punto donde se vuelven a juntar es el fin de la sangría
(ver {ref}`flujo-bloques`).

% hijitus: entrada 7
``` python
n = int(input("Número: "))
if n % 2 == 0:
    print("par")
else:
    print("impar")
```
<!-- python -->

:::{dibu}

type: flowchart
style: blockly
steps:
  - "n = int(input(\"Número: \"))"
  - if: "n % 2 == 0"
    then:
      - {io: "print(\"par\")"}
    else:
      - {io: "print(\"impar\")"}

:::
<!-- {dibu} -->

::::
<!-- {solution} ej-c-flujo-a-python -->

---

(ejemplos-condicionales)=
## Ejemplos Prácticos con Condicionales

A continuación, unos ejemplos de uso de condicionales `if-elif` para
clasificación.

### Ejemplo 1: Calculadora de Descuento



En este ejemplo, mostramos cómo aplicar diferentes niveles de descuento
basándonos en el monto total de una compra. Usamos una estructura `if-elif-else`
para verificar los rangos de precios, empezando por el monto más alto para
asegurar que se aplique el mejor descuento posible.



% hijitus: entrada 15000
```{code-block} python
:linenos:

"""Programa que calcula descuento según el monto de compra."""

DESCUENTO_BASICO = 0.05      # 5%
DESCUENTO_INTERMEDIO = 0.10  # 10%
DESCUENTO_PREMIUM = 0.15     # 15%

monto = float(input("Ingrese el monto de compra: $"))

if monto >= 10000:
    descuento = monto * DESCUENTO_PREMIUM
    print(f"Descuento Premium: {DESCUENTO_PREMIUM * 100}%")
elif monto >= 5000:
    descuento = monto * DESCUENTO_INTERMEDIO
    print(f"Descuento Intermedio: {DESCUENTO_INTERMEDIO * 100}%")
elif monto >= 1000:
    descuento = monto * DESCUENTO_BASICO
    print(f"Descuento Básico: {DESCUENTO_BASICO * 100}%")
else:
    descuento = 0
    print("No hay descuento para este monto")

total = monto - descuento
print(f"Monto original: ${monto}")
print(f"Descuento: ${descuento}")
print(f"Total a pagar: ${total}")

```
<!-- {code-block} python -->

:::{dibu}

type: number_line
range: [0, 12000]
step: 2000
guides: true
lines:
  - label: "monto >= 10000"
    intervals:
      - {from: 10000, to: inf, label: "Premium (15%)", color: green}
  - label: "elif >= 5000"
    intervals:
      - {from: 5000, to: 10000, rightOpen: true, label: "Intermedio (10%)",
        color: blue}
  - label: "elif >= 1000"
    intervals:
      - {from: 1000, to: 5000, rightOpen: true, label: "Básico (5%)", color:
        amber}
  - label: "else"
    intervals:
      - {from: 0, to: 1000, rightOpen: true, label: "Sin descuento (0%)", color:
        gray}

:::
<!-- {dibu} -->

### Ejemplo 2: Clasificación de Temperatura

Este es un ejemplo de clasificación tradicional en el que se muestra un mensaje
diferente por rango de temperatura.

% hijitus: entrada 22
```{code-block} python
:linenos:
"""Clasifica la temperatura y da recomendaciones."""

temperatura = float(input("Ingrese la temperatura en °C: "))

if temperatura >= 35:
    print("Extremadamente caluroso - Evitá la exposición al sol")
elif temperatura >= 25:
    print("Caluroso - Mantenete hidratado")
elif temperatura >= 15:
    print("Agradable - Clima óptimo")
elif temperatura >= 5:
    print("Fresco - Llevá una campera")
else:
    print("Frío - Abrigate bien")

```
<!-- {code-block} python -->

:::{dibu}

type: number_line
range: [-5, 45]
step: 5
guides: true
lines:
  - label: ">= 35"
    intervals:
      - {from: 35, to: inf, label: "Extremadamente caluroso", color: red}
  - label: "elif >= 25"
    intervals:
      - {from: 25, to: 35, rightOpen: true, label: "Caluroso", color: orange}
  - label: "elif >= 15"
    intervals:
      - {from: 15, to: 25, rightOpen: true, label: "Agradable", color: green}
  - label: "elif >= 5"
    intervals:
      - {from: 5, to: 15, rightOpen: true, label: "Fresco", color: blue}
  - label: "else"
    intervals:
      - {from: -inf, to: 5, rightOpen: true, label: "Frío", color: purple}

:::
<!-- {dibu} -->

### Ejemplo 3: Segmentación por Edad

En este ejemplo, también usamos condicionales compuestos con operadores lógicos,
que nos ayudan a descartar los valores que sabemos que son imposibles primero.

% hijitus: entrada 20 s
```{code-block} python
:linenos:
"""Valida si una persona puede acceder a cierto contenido."""

edad = int(input("Ingrese su edad: "))

if edad < 0 or edad > 120:
    print("Error: Edad inválida")
elif edad < 13:
    print("Contenido no disponible para menores de 13 años")
elif edad < 18:
    print("Acceso permitido con supervisión de un adulto")
else:
    print("Acceso completo permitido")

```
<!-- {code-block} python -->

:::{dibu}

type: number_line
range: [-20, 140]
step: 20
guides: true
lines:
  - label: "< 0 o > 120"
    intervals:
      - {from: -inf, to: 0, rightOpen: true, label: "Inválida", color: red}
      - {from: 120, to: inf, leftOpen: true, label: "Inválida", color: red}
  - label: "elif < 13"
    intervals:
      - {from: 0, to: 13, rightOpen: true, label: "No disponible", color:
        orange}
  - label: "elif < 18"
    intervals:
      - {from: 13, to: 18, rightOpen: true, label: "Con supervisión", color:
        amber}
  - label: "else"
    intervals:
      - {from: 18, to: 120, label: "Acceso completo", color: green}

:::
<!-- {dibu} -->

---

(errores-comunes-control)=
## Errores Comunes

Cuando un error tiene mensaje, empezá por su última línea: dice qué tipo de
error es y por qué. Si no recordás cómo se lee, está en {ref}`leer-errores`. Los
errores de lógica no dan mensaje: se encuentran probando con casos cuyo
resultado conocés.

### 1. Olvidar la indentación

El error más frecuente al empezar con Python es olvidar los espacios al inicio
de las líneas dentro de un bloque. Recordá que Python usa la indentación para
saber qué código pertenece al `if` o al lazo.

% hijitus: no
```{code-block} python
:linenos:
# ✗ Error de sintaxis
if edad >= 18:
print("Mayor de edad")  # IndentationError

# ✓ Correcto
if edad >= 18:
    print("Mayor de edad")

```
<!-- {code-block} python -->

### 2. Usar `=` en lugar de `==`

Es fácil confundir el operador de asignación (`=`) con el de comparación (`==`).
Si usás un solo igual en una condición `if` o `while`, Python te dará un error
de sintaxis porque estás intentando guardar un valor en lugar de comparar.

% hijitus: no
```{code-block} python
:linenos:
# ✗ Asignación en lugar de comparación
if edad = 18:  # SyntaxError
    print("Tiene 18")

# ✓ Correcto
if edad == 18:
    print("Tiene 18")

```
<!-- {code-block} python -->

### 3. Condiciones incorrectas en rangos

Cuando clasificamos valores en rangos (como notas o edades), el orden importa
mucho. Si chequeamos rangos intermedios antes que los extremos, o si usamos
operadores incorrectos, podemos dejar casos sin cubrir o clasificarlos mal.
Siempre ordená de más específico a más general.

```{code-block} python
:linenos:
# ✗ Lógica incorrecta
nota = 85
if nota >= 60 and nota < 90:  # No captura 60-69
    print("Bueno")
elif nota >= 70 and nota < 90:  # Nunca se alcanza
    print("Muy Bueno")

# ✓ Correcto - orden de más específico a general
if nota >= 90:
    print("Excelente")
elif nota >= 70:
    print("Muy Bueno")
elif nota >= 60:
    print("Bueno")

```
<!-- {code-block} python -->

:::{dibu}

- type: number_line
  title: "✗ Lógica incorrecta ([60, 90) tapa a [70, 90) y falta >= 90)"
  range: [50, 100]
  step: 10
  guides: true
  lines:
    - label: "if 60 <= nota < 90"
      intervals:
        - {from: 60, to: 90, rightOpen: true, label: "Bueno (atrapa 60..89)",
          color: red}
      points:
        - {value: 85, label: "85", color: red}
    - label: "elif 70 <= nota < 90"
      intervals:
        - {from: 70, to: 90, rightOpen: true, style: hatch, label: "Nunca se
          alcanza", color: gray}
- type: number_line
  title: "✓ Orden correcto (más específico a general)"
  range: [50, 100]
  step: 10
  guides: true
  lines:
    - label: "if >= 90"
      intervals:
        - {from: 90, to: 100, label: "Excelente", color: green}
    - label: "elif >= 70"
      intervals:
        - {from: 70, to: 90, rightOpen: true, label: "Muy Bueno", color: blue}
      points:
        - {value: 85, label: "85", color: blue}
    - label: "elif >= 60"
      intervals:
        - {from: 60, to: 70, rightOpen: true, label: "Bueno", color: amber}

:::
<!-- {dibu} -->

---

(buenas-practicas-control)=
## Buenas Prácticas

### 1. Condiciones Legibles

Si tenés un `if` con muchas condiciones unidas por `and` u `or`, es difícil de
leer y entender. Es mejor asignar esas condiciones a variables booleanas con
nombres explicativos antes del `if`.

% hijitus: no
:::{code-cell} ipython3

# ✗ Difícil de leer
if a > 18 and b == True and c != 0 and (d == "admin" or d == "superuser"):
    hacer_algo()

# ✓ Más claro: asignar condiciones a variables explicativas
es_mayor_edad = a > 18
esta_activo = b == True
tiene_saldo = c != 0
es_administrador = d == "admin" or d == "superuser"

if es_mayor_edad and esta_activo and tiene_saldo and es_administrador:
    hacer_algo()

:::
<!-- {code-cell} ipython3 -->

### 2. Evitar Anidación Excesiva

Tener muchos `if` dentro de otros `if` (código “flecha”) hace que el programa
sea difícil de seguir. A menudo podés simplificar combinando condiciones con
`and`.

% hijitus: no
:::{code-cell} ipython3

# ✗ Muy anidado (Spaghetti code)
if condicion1:
    if condicion2:
        if condicion3:
            if condicion4:
                hacer_algo()

# ✓ Utilizá condiciones combinadas
if condicion1 and condicion2 and condicion3 and condicion4:
    hacer_algo()

:::
<!-- {code-cell} ipython3 -->

### 3. Constantes para Valores Mágicos

Evitá usar números sueltos en tus condiciones (como `18` o `65`) porque nadie
sabrá qué significan si leen tu código después. Definí constantes con nombres
claros en mayúsculas al principio de tu programa.

% hijitus: no
:::{code-cell} ipython3

# ✗ "Números mágicos" (18 y 65 aparecen de la nada)
if edad >= 18 and edad <= 65:
    calcular_descuento()

# ✓ Constantes descriptivas
EDAD_MINIMA = 18
EDAD_MAXIMA = 65

if edad >= EDAD_MINIMA and edad <= EDAD_MAXIMA:
    calcular_descuento()

:::
<!-- {code-cell} ipython3 -->

:::{dibu}

type: number_line
label: "edad"
range: [0, 80]
step: 10
intervals:
  - {from: 18, to: 65, label: "EDAD_MINIMA .. EDAD_MAXIMA (descuento)", color:
    green}

:::
<!-- {dibu} -->

---

## Ejercicios

Del [banco de enunciados](https://ingcom-unrn.github.io/enunciados-python/):

1. [Los ejercicios del capítulo
   2](https://ingcom-unrn.github.io/enunciados-python/guias/capitulo-2.html),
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

Si usás IA para practicar, diseñá vos las condiciones: decidir qué comparar y en
qué orden es justamente lo que estás aprendiendo. En el {ref}`Apéndice Z <uso-ia-control-flujo>` hay ejemplos de pedidos útiles para este capítulo, y la
guía [Uso responsable de la
IA](https://ingcom-unrn.github.io/enunciados-python/guias/uso-ia.html) tiene
ejercicios para practicarlo.

:::
<!-- {tip} Con IA -->

---

## Resumen

:::{mermaid}

mindmap
  root((Condicionales))
    if simple
      Una decisión
      Puede no ejecutarse
    if-else
      Dos caminos
      Siempre uno se ejecuta
    if-elif-else
      Múltiples opciones
      Solo una se ejecuta
    Anidadas
      if dentro de if
      Simplificar con and/or

:::
<!-- {mermaid} -->

| Estructura | Cuándo usarla | Qué se ejecuta |
|:--|:--|:--|
| **if** | Una acción que a veces corresponde | El bloque, o nada |
| **if-else** | Dos caminos | Siempre uno de los dos |
| **if-elif-else** | Tres o más opciones | Sólo el primero cuya condición es verdadera |

:::{tip} Checklist de lo aprendido

Marcá lo que ya dominás:

- [ ] Usar `if`, `elif` y `else` para tomar decisiones.
- [ ] Combinar condiciones con `and`, `or` y `not`.
- [ ] Ordenar las condiciones de un `elif` para no dejar rangos sin cubrir.
- [ ] Indentar los bloques para que Python sepa qué depende de cada condición.

:::
<!-- {tip} Checklist de lo aprendido -->

### ¿Qué sigue?

Tus programas ya pueden elegir, pero todavía hacen cada cosa una sola vez. En el
{ref}`capítulo 3 <lazos-capitulo>` vas a ver cómo **repetir** instrucciones con
`while` y `for`, y cómo se combinan los lazos con las decisiones de este
capítulo.

---

(glosario-control-flujo)=
## Glosario

:::{glossary}

Control de flujo
: Capacidad de un programa para tomar decisiones y repetir acciones según condiciones. Permite que el código no solo ejecute instrucciones secuencialmente, sino que "piense" y se adapte.

Condicional
: Instrucción que ejecuta código diferente según si una condición es verdadera o falsa. Las principales son {term}`if`, {term}`if-else` y {term}`if-elif-else`.

Condición
: Expresión lógica que se evalúa como `True` o `False` y determina el camino que sigue el programa.

if
: Estructura {term}`condicional` básica que ejecuta un bloque de código solo si una condición es `True`. Sintaxis: `if condicion:`. Si la condición es `False`, el bloque se salta.

if-else
: Estructura {term}`condicional` con dos caminos: uno si la condición es `True` (bloque `if`) y otro si es `False` (bloque `else`). Siempre ejecuta exactamente uno de los dos bloques.

if-elif-else
: Estructura {term}`condicional` con múltiples opciones. Evalúa condiciones en orden y ejecuta el bloque del primer `True` encontrado. El `else` final es opcional y captura todos los casos no contemplados.

Condición anidada
: Estructura {term}`condicional` dentro de otra. Se usa para verificar múltiples condiciones en secuencia. Puede simplificarse usando {term}`operadores lógicos <operador lógico>`.

Anidamiento
: Práctica de colocar una estructura de control (como un `if` o un `while`) dentro de otra.

Bloque
: Conjunto de instrucciones agrupadas por indentación (4 espacios). En Python, la indentación define qué código pertenece a una estructura de control.

Indentación
: Espacios al inicio de una línea que definen la estructura del código. Python requiere indentación consistente (4 espacios es el estándar). Errores de indentación causan `IndentationError`.

Operador lógico
: Operador que combina o modifica expresiones booleanas. Los tres principales son `and` (ambos True), `or` (al menos uno True), `not` (invierte el valor).

Cortocircuito
: Optimización donde Python deja de evaluar una expresión con {term}`operadores lógicos <operador lógico>` cuando ya conoce el resultado. En `and`, si el primero es `False`, no evalúa el segundo. (Conocido en inglés como "Short-circuit")

Números mágicos
: Valores literales numéricos en el código sin explicación de su significado. Dificultan la lectura y el mantenimiento. Ejemplo: `if edad >= 18` (¿por qué 18?). Mejor usar constantes descriptivas: `EDAD_MINIMA = 18`.

:::
<!-- {glossary} -->

% deckard export apunte: inicio (generado: no editar a mano)
:::{seealso} Ejercicios para practicar

-
  **[Condicionales](https://ingcom-unrn.github.io/enunciados-python/consignas/condicionales/tema-condicionales.html)**:
  11 ejercicios en el banco de enunciados.
  - [Clasificación de
    nota](https://ingcom-unrn.github.io/enunciados-python/consignas/condicionales/escritorio-clasificacion-de-nota.html)
    · B3 · ~10 min
  - [Número
    mayor](https://ingcom-unrn.github.io/enunciados-python/consignas/condicionales/escritorio-numero-mayor.html)
    · B3 · ~10 min
  - [Mayoría de
    edad](https://ingcom-unrn.github.io/enunciados-python/consignas/condicionales/mayoria-de-edad.html)
    · B3 · ~10 min
  - [Par o
    impar](https://ingcom-unrn.github.io/enunciados-python/consignas/condicionales/par-o-impar.html)
    · B3 · ~10 min
  -
    [Calificación](https://ingcom-unrn.github.io/enunciados-python/consignas/condicionales/parsons-calificacion.html)
    · B3 · ~10 min

Desde la página de cada ejercicio, «▶ Abrir en hijitus» lo abre en
[hijitus](https://ingcom-unrn.github.io/hijitus/), el entorno del curso:
ahí lo resolvés en texto o con bloques, y lo ejecutás y depurás paso a paso.

:::
<!-- {seealso} Ejercicios para practicar -->
% deckard export apunte: fin
