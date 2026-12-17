---
title: Primeros Pasos - Cómo Plantear Algoritmos
short_title: Primeros Pasos
subtitle: Guía práctica paso a paso para diseñar soluciones antes de programar
---

(primeros-pasos-algoritmos)=
# Primeros Pasos: Cómo Plantear Algoritmos

¡Bienvenido! Esta es probablemente la guía más importante que vas a leer en todo
el curso. ¿Por qué? Porque te va a enseñar a **pensar** antes de programar.

:::{note} En este capítulo

**Vas a poder:**
- Explicar qué es un algoritmo y por qué se diseña antes de programar.
- Encarar un problema con el método de Pólya y las 5 preguntas.
- Dibujar diagramas de flujo y traducirlos a bloques.
- Escribir pseudocódigo.
- Verificar un algoritmo con una prueba de escritorio, **antes** de escribir
  código.
- Reconocer los patrones que vuelven en todo el curso.

**Antes de empezar:** nada. Este capítulo no usa Python.

**Tiempo estimado:** 4 a 6 horas.

:::
<!-- {note} En este capítulo -->

---

## ¿Por qué Empezar sin Python?

Un error muy común es abrir el editor y empezar a escribir código directamente.
El resultado suele ser un programa que no funciona, horas buscando errores y la
sensación de estar perdido en medio del problema.

Pasa lo mismo que al construir una casa: nadie compra ladrillos y empieza a
apilarlos sin un plano. Primero se diseña, después se construye. En
programación, el plano es el **algoritmo**: lo diseñás, lo probás en papel y
recién después lo escribís en Python.

---

## 1. ¿Qué es un Algoritmo?

::::{tip} Conceptos Clave

**TL;DR:** Un algoritmo es una **receta** que tiene pasos claros y ordenados
para resolver un problema.

**Analogía:** Es como una receta de cocina, pero para computadoras.

**Vocabulario:**
1. **Algoritmo:** Secuencia de pasos precisos que resuelven un problema.
2. **Paso:** Una acción única y clara ("mezclar harina", "leer un número").
3. **Entrada:** Los datos que necesitás al inicio (ingredientes).
4. **Salida:** El resultado que obtenés al final (la comida lista).
5. **Proceso:** Lo que hacés con las entradas para obtener las salidas
   (cocinar).

::::
<!-- {tip} Conceptos Clave -->

### Ejemplo: Receta vs Algoritmo

:::::{grid} 1 1 2 2

::::{grid-item-card} Receta de Panqueques

**Ingredientes (Entrada):**
- 2 huevos
- 1 taza de harina
- 1 taza de leche

**Pasos (Proceso):**
1. Batir los huevos.
2. Agregar harina y leche.
3. Mezclar hasta que esté suave.
4. Calentar la sartén.
5. Verter mezcla y cocinar 2 min cada lado.

**Resultado (Salida):**
- Panqueques listos.

::::
<!-- {grid-item-card} Receta de Panqueques -->

::::{grid-item-card} Algoritmo: Promedio de 2 Números

**Entrada:**
- Primer número
- Segundo número

**Proceso:**
1. Leer el primer número.
2. Leer el segundo número.
3. Sumar ambos números.
4. Dividir la suma entre 2.

**Salida:**
- El promedio.

::::
<!-- {grid-item-card} Algoritmo: Promedio de 2 Números -->

:::::
<!-- {grid} 1 1 2 2 -->

### Características de un BUEN Algoritmo

Un algoritmo debe ser:

1. **Preciso:** Cada paso debe ser super claro.
   - ✗ "Mezclar"
   - ✓ "Mezclar con batidora eléctrica durante 2 minutos u 8 minutos con
     batidora manual"

2. **Finito:** Debe terminar en algún momento.
   - ✗ "Seguí cocinando"
   - ✓ "Cocinar hasta que esté dorado (aprox. 2 min)"

3. **Efectivo:** Debe ser posible realizarlo.
   - ✗ "Volar hasta la luna"
   - ✓ "Caminar hasta la panadería"

4. **Ordenado:** Los pasos deben seguir un orden lógico.
   - ✗ "Servir la sopa, calentar el agua, cortar verduras"
   - ✓ "Cortar verduras, calentar el agua, servir la sopa"

::::{note} Quiz Rápido

¿Cuál es un buen algoritmo para hacer un sándwich?

**Opción A:**
1. Agarrar pan.
2. Poner jamón.
3. Fin.

**Opción B:**
1. Agarrar 2 rebanadas de pan.
2. Ponerlas sobre un plato.
3. Colocar 2 fetas de jamón sobre una rebanada.
4. Cubrir con la otra rebanada.
5. Cortar por la mitad (opcional).

**Respuesta:** B es mejor porque es más preciso y claro.

::::
<!-- {note} Quiz Rápido -->

---

(metodo-polya)=
## 2. Cómo Encarar un Problema: el Método de Pólya

El matemático George Pólya (1887-1985) estudió cómo resolvemos problemas y lo
resumió en un libro, *Cómo plantear y resolver problemas* (1945). Su propuesta
es separar el trabajo en cuatro etapas, y no pasar a la siguiente hasta terminar
la anterior. Aunque la pensó para la matemática, sirve igual para programar, y
es la forma de trabajo que vamos a usar en todo el apunte.

| Etapa | La pregunta de fondo | Con qué herramienta, en este capítulo |
|:--|:--|:--|
| **1. Comprender el problema** | ¿Qué me piden? ¿Con qué datos cuento? | Las 5 preguntas (1, 2 y 4) |
| **2. Concebir un plan** | ¿Qué pasos llevan de los datos al resultado? | Las 5 preguntas (3 y 5) |
| **3. Ejecutar el plan** | ¿Cómo escribo esos pasos sin ambigüedad? | Diagrama de flujo o pseudocódigo (y, más adelante, Python) |
| **4. Examinar la solución** | ¿Funciona? ¿Para todos los casos? | Prueba de escritorio (y, más adelante, ejecutar en hijitus) |

:::{important} El error más común

Saltar directo a la etapa 3: empezar a escribir sin haber entendido el problema
ni tener un plan. Casi siempre termina en una solución que resuelve otro
problema, o en horas buscando un error que en realidad es un malentendido.

:::
<!-- {important} El error más común -->

En el {ref}`capítulo 6 <polya-comprender>` vas a aplicar las cuatro etapas a
problemas completos, con todo lo que aprendiste de Python.

(las-cinco-preguntas)=
### Las 5 Preguntas Mágicas

Las dos primeras etapas son las más difíciles de empezar, porque no hay nada
escrito todavía. Para eso sirven estas 5 preguntas: respondelas antes de diseñar
cualquier algoritmo. **No te saltes este paso.**

:::{figure} 0_primeros_pasos/cinco_preguntas.svg
:label: fig-cinco-preguntas
:align: center
:width: 95%

Las 5 Preguntas Mágicas para analizar cualquier problema algorítmico

:::
<!-- {figure} 0_primeros_pasos/cinco_preguntas.svg -->

::::{tip} Las 5 Preguntas Mágicas

1. **¿Qué datos necesito?** (Entrada)
2. **¿Qué resultado quiero?** (Salida)
3. **¿Qué pasos debo seguir?** (Proceso)
4. **¿Hay situaciones especiales?** (Casos especiales)
5. **¿Necesito repetir algo?** (Repeticiones)

::::
<!-- {tip} Las 5 Preguntas Mágicas -->

### Ejemplo Completo: Promedio de 3 Números

**Problema:** Necesito un programa que calcule el promedio de 3 números.

**Aplicando las 5 preguntas:**

**1. ¿Qué datos necesito?**
- Tres números.
- Pueden ser decimales (ej: 7.5, 8.2, 9.0).
- Los llamo: `numero1`, `numero2`, `numero3`.

**2. ¿Qué resultado quiero?**
- El promedio de los tres números.
- Es un número decimal.
- Lo llamo: `promedio`.

**3. ¿Qué pasos debo seguir?**
- Pedir el primer número.
- Pedir el segundo número.
- Pedir el tercer número.
- Sumar los tres números.
- Dividir la suma entre 3.
- Mostrar el resultado.

**4. ¿Hay situaciones especiales?**
- No, siempre son 3 números.
- No hay restricciones especiales.

**5. ¿Necesito repetir algo?**
- No, solo calculo un promedio.

### Para practicar

:::{exercise}
:label: ej-p-preguntas

Respondé las 5 preguntas para este problema, sin escribir todavía ningún
algoritmo:

*Un comercio hace un 10 % de descuento en las compras de más de $10000. Hay que
calcular cuánto paga el cliente.*

Agregá dos ejemplos concretos de entrada y salida, uno con descuento y otro sin.

:::
<!-- {exercise} -->

::::{solution} ej-p-preguntas
:class: dropdown

1. **¿Qué datos entran?** El monto de la compra.
2. **¿Qué resultado sale?** El monto a pagar.
3. **¿Qué pasos hay en el medio?** Fijarse si el monto supera $10000. Si lo
   supera, restarle el 10 %; si no, queda igual.
4. **¿Qué casos especiales hay?** Una compra de exactamente $10000: «más de»
   quiere decir que **no** tiene descuento. También, un monto negativo, que no
   tiene sentido.
5. **¿Hay algo que se repite?** No: se calcula una sola compra.

**Ejemplos:** una compra de $20000 paga $18000; una de $5000 paga $5000.

::::
<!-- {solution} ej-p-preguntas -->

---

## 3. Herramientas para Diseñar: Diagramas de Flujo

::::{tip} Conceptos Clave

**TL;DR:** Los diagramas de flujo son **esquemas** con formas que representan
cada paso de tu algoritmo.

**Analogía:** Es como el mapa del tesoro o las instrucciones para armar un
mueble: en vez de leer texto, seguís las flechas y formas.

**Vocabulario:**
1. **Símbolo:** Cada forma geométrica (óvalo, rectángulo, etc.).
2. **Flujo:** El camino que sigue el algoritmo (las flechas).
3. **Decisión:** Un punto donde el camino se divide (rombo).

::::
<!-- {tip} Conceptos Clave -->

### Los Símbolos Básicos

Estos son los símbolos fundamentales. Cada uno tiene una forma distinta, así
que, de un vistazo, se sabe qué clase de paso es:

(fig-simbolos-flujo)=
:::::{grid} 1 2 2 2

::::{grid-item-card} Óvalo: inicio y fin

Marcan dónde empieza y dónde termina el algoritmo. Hay un solo inicio y un solo
fin.

:::{dibu}

type: flowchart
start: INICIO
end: FIN
steps:
  - "..."

:::
<!-- {dibu} -->

::::
<!-- {grid-item-card} Óvalo: inicio y fin -->

::::{grid-item-card} Rectángulo: proceso

Un cálculo o una asignación: guarda un valor en una variable.

:::{dibu}

type: flowchart
start: "..."
end: "..."
steps:
  - "suma ⟸ a + b"

:::
<!-- {dibu} -->

::::
<!-- {grid-item-card} Rectángulo: proceso -->

::::{grid-item-card} Paralelogramo: entrada y salida

Lee un dato del usuario (`LEER`) o le muestra un resultado (`MOSTRAR`).

:::{dibu}

type: flowchart
start: "..."
end: "..."
steps:
  - {io: "LEER numero"}
  - {io: "MOSTRAR numero"}

:::
<!-- {dibu} -->

::::
<!-- {grid-item-card} Paralelogramo: entrada y salida -->

::::{grid-item-card} Rombo: decisión

Una pregunta por sí o por no. El camino se divide en dos y las ramas se vuelven
a juntar.

:::{dibu}

type: flowchart
start: "..."
end: "..."
steps:
  - if: "¿edad >= 18?"
    then:
      - {io: "MOSTRAR \"Mayor\""}
    else:
      - {io: "MOSTRAR \"Menor\""}

:::
<!-- {dibu} -->

::::
<!-- {grid-item-card} Rombo: decisión -->

::::{grid-item-card} Rombo: lazo

La misma pregunta, pero con una flecha que vuelve: mientras la respuesta sea sí,
los pasos del lazo se repiten.

:::{dibu}

type: flowchart
start: "..."
end: "..."
steps:
  - while: "¿contador <= 5?"
    do:
      - "..."

:::
<!-- {dibu} -->

::::
<!-- {grid-item-card} Rombo: lazo -->

:::::
<!-- {grid} 1 2 2 2 -->

**Resumen de símbolos:**

| Símbolo | Significado | Pseudocódigo |
|:--------|:------------|:--------|
| **Óvalo** |  Comienzo | `INICIO` |
| **Rectángulo** | Proceso | `suma ⟸ a + b` |
| **Paralelogramo** | Entrada o Salida | `LEER numero`, `MOSTRAR numero` |
| **Rombo** | Decisión (Sí/No) | `SI edad >= 18 ENTONCES ... SINO ... FIN_SI` |
| **Rombo** | {term}`Lazo` | `MIENTRAS contador <= 5 HACER ... FIN_MIENTRAS` |
| **Óvalo** | Fin | `FIN` |

Al guardar un valor, o resultado de expresión, utilizaremos `⟸` para
distinguirlo del uso en las comparaciones.

:::{important} Elipsis (`...`) y delimitadores

1. **Elipsis (`...`):** Los puntos suspensivos actúan como un *placeholder* o
   guardaespacio en dos casos:
   - **Dentro de una estructura o bloque:** indican que ahí van una o más
     instrucciones que omitimos para enfocarnos en el símbolo o la estructura
     (no forman parte del pseudocódigo).
   - **En el inicio o el fin de un diagrama de flujo:** cuando mostramos solo un
     **fragmento** de un algoritmo, los óvalos con `...` indican que hay pasos
     antes o después de ese tramo, sin necesidad de dibujar el programa completo
     desde `INICIO` hasta `FIN`.

2. **Delimitadores de Alcance (`FIN`, `SINO`):** En pseudocódigo lineal,
   cláusulas como `FIN_SI` o `FIN_MIENTRAS` son obligatorias para definir el
   alcance (*scope*) léxico de la estructura. A diferencia de los diagramas de
   flujo (donde las flechas indican el cierre) o lenguajes como Python (que usan
   indentación), estos delimitadores evitan la ambigüedad sintáctica,
   especialmente al anidar múltiples estructuras de decisión o iteración.

:::
<!-- {important} Elipsis (`...`) y delimitadores -->

### Reglas de Diagramas

1. **Siempre se empieza con INICIO.**
2. **Siempre se termina con FIN.**
3. **Las flechas muestran el orden.**
4. **Los rombos tienen 2 salidas: Sí y No.**
5. **Escribir claro dentro de cada símbolo.**
6. **No cruzar flechas.**

(flujo-bloques)=
### Del Diagrama de Flujo a los Bloques

El mismo algoritmo se puede dibujar de otra forma: como una pila de bloques que
encastran, al estilo de [Blockly](https://developers.google.com/blockly) y de
[Hijitus](https://ingcom-unrn.github.io/hijitus). No reemplaza al diagrama de
flujo, lo complementa: el diagrama de flujo muestra **por dónde pasa la
ejecución**, mientras que los bloques muestran **qué instrucción contiene a
cuál**, que es lo que después se escribe en Python con la {term}`indentación`.

Por eso, en los ejemplos del apunte vas a encontrar dos pestañas, "Diagrama de
flujo" y "Bloques", con el mismo algoritmo.

| Diagrama de flujo | Bloques | Pseudocódigo | Python |
|:--|:--|:--|:--|
| Óvalo | Bloque gris de inicio o fin | `INICIO` / `FIN` | (no se escribe) |
| Paralelogramo | Bloque marrón | `LEER` / `MOSTRAR` | `input()` / `print()` |
| Rectángulo | Bloque de instrucción (violeta si es una {term}`asignación`, escrita `suma = a + b`) | `suma ⟸ a + b` | `suma = a + b` |
| Flecha hacia el paso siguiente | Encastre con el bloque de abajo | Renglón siguiente | Línea siguiente |
| Rombo con una o dos ramas | Bloque azul `if` / `else` que abraza a sus instrucciones | `SI` ... `SINO` ... `FIN_SI` | `if` / `else` |
| Rombo con una flecha que vuelve | Bloque azul `while` que abraza al cuerpo | `MIENTRAS` ... `FIN_MIENTRAS` | `while` |

Los bloques usan la sintaxis de Python para las estructuras (`if`, `else`,
`while`) y para la asignación (`=`), igual que en hijitus, aunque la entrada y
la salida sigan en pseudocódigo (`LEER`, `MOSTRAR`). En el diagrama de flujo y
en el pseudocódigo, la asignación se escribe con `⟸`. Los colores ayudan a leer,
pero lo que define a la estructura es la forma.

#### Secuencia

Cada flecha se convierte en un encastre: los bloques se ejecutan de arriba hacia
abajo.

::::{grid} 1 1 2 2

:::{dibu}

type: flowchart
start: "..."
end: "..."
steps:
  - {io: "LEER a"}
  - "doble ⟸ a * 2"
  - {io: "MOSTRAR doble"}

:::
<!-- {dibu} -->

:::{dibu}

type: flowchart
start: "..."
end: "..."
style: blockly
steps:
  - {io: "LEER a"}
  - "doble = a * 2"
  - {io: "MOSTRAR doble"}

:::
<!-- {dibu} -->

::::
<!-- {grid} 1 1 2 2 -->

#### Decisión simple

La rama "Sí" queda dentro del bloque `if`. Lo que viene después de la unión de
las flechas va debajo, fuera del bloque.

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}

- type: flowchart
  start: "..."
  end: "..."
  steps:
    - if: "nota >= 4"
      then:
        - {io: "MOSTRAR Aprobado"}
    - {io: "MOSTRAR Fin del examen"}
- type: number_line
  label: "nota"
  range: [0, 10]
  step: 1
  intervals:
    - {from: 4, to: 10, label: "Aprobado", color: green}

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}
- type: flowchart
  start: "..."
  end: "..."
  style: blockly
  steps:
    - if: "nota >= 4"
      then:
        - {io: "MOSTRAR Aprobado"}
    - {io: "MOSTRAR Fin del examen"}
- type: number_line
  label: "nota"
  range: [0, 10]
  step: 1
  intervals:
    - {from: 4, to: 10, label: "Aprobado", color: green}

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

#### Decisión con dos ramas

La rama "Sí" va en el hueco del `if` y la rama "No" en el del `else`.

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}

- type: flowchart
  start: "..."
  end: "..."
  steps:
    - if: "n > 0"
      then:
        - {io: "MOSTRAR Positivo"}
      else:
        - {io: "MOSTRAR No positivo"}
- type: number_line
  range: [-5, 5]
  step: 1
  guides: true
  lines:
    - label: "n > 0"
      intervals:
        - {from: 0, to: inf, leftOpen: true, label: "Positivo", color: green}
    - label: "else (n <= 0)"
      intervals:
        - {from: -inf, to: 0, label: "No positivo", color: red}

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}

- type: flowchart
  start: "..."
  end: "..."
  style: blockly
  steps:
    - if: "n > 0"
      then:
        - {io: "MOSTRAR Positivo"}
      else:
        - {io: "MOSTRAR No positivo"}
- type: number_line
  range: [-5, 5]
  step: 1
  guides: true
  lines:
    - label: "n > 0"
      intervals:
        - {from: 0, to: inf, leftOpen: true, label: "Positivo", color: green}
    - label: "else (n <= 0)"
      intervals:
        - {from: -inf, to: 0, label: "No positivo", color: red}

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

#### Lazo

La flecha que vuelve al rombo no se dibuja: el bloque `while` ya indica que su
contenido se repite.

::::{grid} 1 1 2 2

:::{dibu}

type: flowchart
start: "..."
end: "..."
steps:
  - while: "n > 0"
    do:
      - {io: "MOSTRAR n"}
      - "n ⟸ n - 1"

:::
<!-- {dibu} -->

:::{dibu}

type: flowchart
start: "..."
end: "..."
style: blockly
steps:
  - while: "n > 0"
    do:
      - {io: "MOSTRAR n"}
      - "n = n - 1"

:::
<!-- {dibu} -->

::::
<!-- {grid} 1 1 2 2 -->

#### Cómo traducir en cada sentido

**De diagrama de flujo a bloques:**

1. Apilá los símbolos que están en secuencia, en el mismo orden.
2. En cada rombo, fijate si alguna flecha vuelve a él. Si vuelve, es un `while`;
   si no, es un `if`.
3. Meté dentro del bloque todo lo que está entre el rombo y el punto donde las
   flechas se unen o regresan.

**De bloques a diagrama de flujo:**

1. Cada bloque de instrucción es un rectángulo o un paralelogramo.
2. Cada bloque `if` o `while` es un rombo, y lo que abraza va por la salida
   "Sí".
3. En un `if`, las ramas se vuelven a unir al terminar; en un `while`, el final
   del cuerpo vuelve con una flecha al rombo.

### Ejemplo 1: Sumar Dos Números

**Problema:** Pedir dos números, sumarlos y mostrar el resultado.

Este es un diagrama de flujo simple que sigue una secuencia lineal (sin
decisiones ni lazos). Muestra claramente el flujo de entrada (leer números),
proceso (sumar) y salida (mostrar resultado).

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}
type: flowchart
steps:
  - {io: "LEER numero1"}
  - {io: "LEER numero2"}
  - "suma ⟸ numero1 + numero2"
  - {io: "MOSTRAR suma"}
:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}
type: flowchart
steps:
  - {io: "LEER numero1"}
  - {io: "LEER numero2"}
  - "suma = numero1 + numero2"
  - {io: "MOSTRAR suma"}
style: blockly
:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

**Explicación paso a paso:** (Que también es el pseudocódigo)

1. `INICIO` Arrancamos acá.
2. `LEER numero1` Le pedimos al usuario el primer número.
3. `LEER numero2` Le pedimos el segundo número.
4. `suma ⟸ numero1 + numero2` Hacemos la cuenta.
5. `MOSTRAR suma` Le mostramos el resultado al usuario.
6. `FIN` Terminó el programa.


### Ejemplo 2: ¿Es Mayor de Edad?

**Problema:** Preguntar la edad y decir si es mayor o menor de edad.

Aquí introducimos una **decisión**. El rombo evalúa una {term}`condición` (¿edad
>= 18?) y divide el flujo en dos caminos posibles: uno si la condición es
verdadera ("Sí") y otro si es falsa ("No"). Solo se ejecuta uno de los dos
caminos.

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}
- type: flowchart
  steps:
    - {io: "LEER edad"}
    - if: "edad >= 18"
      then:
        - {io: "MOSTRAR Sos mayor de edad"}
      else:
        - {io: "MOSTRAR Sos menor de edad"}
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
    - {io: "LEER edad"}
    - if: "edad >= 18"
      then:
        - {io: "MOSTRAR Sos mayor de edad"}
      else:
        - {io: "MOSTRAR Sos menor de edad"}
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

**Explicación paso a paso:**

1. `INICIO` Arrancamos.
2. `LEER edad` Pedimos la edad.
3. `SI edad >= 18 ENTONCES` **DECISIÓN** Acá el camino se divide.
  - **4 Si** `MOSTRAR "Sos mayor de edad"` cuando la respuesta es `Sí` (edad es
    18 o más).
  - `SINO` pasamos a las instrucciones cuando la condición es falsa.
  - **4 No** `MOSTRAR "Sos menor de edad"` cuando la respuesta es `No` (edad es
    menos de 18).
  - `FIN_SI` finalizamos el bloque de instrucciones del `SI`.
5. `FIN` Los dos caminos se juntan y termina.

Es importante destacar que, como la respuesta depende del valor de `edad`, el
resultado va a ser único, en función de si cumple o no la condición lógica del
rombo.

::::{tip} Tip

En un rombo (decisión), **siempre** hay DOS caminos de salida. Si tu pregunta
tiene más de dos respuestas, necesitás más rombos.

Ejemplo: ¿El semáforo está en rojo, amarillo o verde?
- Necesitás 2 rombos: primero preguntar "¿es rojo?", si no, "¿es amarillo?", si
  no, "es verde".

_Vamos a ver ejemplos más adelante de esto._

::::
<!-- {tip} Tip -->

### Ejemplo 3: Contar del 1 al 5

**Problema:** Mostrar los números del 1 al 5.

Este diagrama muestra un {term}`lazo`. Observá cómo la flecha vuelve hacia atrás
después de incrementar el {term}`contador`, creando un ciclo que se repite hasta
que la condición (`contador <= 5`) deja de cumplirse.

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}

type: flowchart
steps:
  - "contador ⟸ 1"
  - while: "contador <= 5"
    do:
      - {io: "MOSTRAR contador"}
      - "contador ⟸ contador + 1"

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
      - {io: "MOSTRAR contador"}
      - "contador = contador + 1"
style: blockly

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

**Explicación paso a paso:**

1. `INICIO` Arrancamos.
2. `contador ⟸ 1` Empezamos a contar desde 1.
3. `MIENTRAS contador <= 5 HACER` Preguntamos: "¿El contador es 5 o menos?".
     - 3.1. `MOSTRAR contador` Imprimimos el número actual.
     - 3.2. `contador ⟸ contador + 1` Le sumamos 1 al contador.
     - 3.3. `FIN_MIENTRAS` Volvemos al condicional.
4. `FIN`

::::{warning} ¡Atención!

Este es un {term}`lazo` o {term}`bucle`. Es cuando una parte del diagrama se
repite. La flecha hace una curva para volver al condicional.

**¿Cómo sé que no va a ser infinito?**
- Porque el `contador` aumenta en cada vuelta.
- _Eventualmente_ `contador` será 6.
- En ese momento, la pregunta "`¿contador <= 5?`" será **No**.
- Y sale del {term}`lazo`.

::::
<!-- {warning} ¡Atención! -->

### Para practicar

:::{exercise}
:label: ej-p-simbolos

¿Con qué símbolo se dibuja cada paso?

1. `LEER edad`
2. `total ⟸ precio * cantidad`
3. ¿`saldo < 0`?
4. `MOSTRAR total`
5. El comienzo del algoritmo

:::
<!-- {exercise} -->

::::{solution} ej-p-simbolos
:class: dropdown

1. Paralelogramo: entrada.
2. Rectángulo: proceso.
3. Rombo: decisión.
4. Paralelogramo: salida.
5. Óvalo.

::::
<!-- {solution} ej-p-simbolos -->

::::{exercise}
:label: ej-p-flujo-bloques

Este diagrama muestra el mayor de dos números. Dibujá los bloques equivalentes,
con la traducción de {ref}`flujo-bloques`.

:::{dibu}

type: flowchart
start: INICIO
end: FIN
steps:
  - {io: "LEER a, b"}
  - if: "a > b"
    then:
      - "mayor ⟸ a"
    else:
      - "mayor ⟸ b"
  - {io: "MOSTRAR mayor"}

:::
<!-- {dibu} -->

::::
<!-- {exercise} -->

::::{solution} ej-p-flujo-bloques
:class: dropdown

El rombo y sus dos ramas son un solo bloque `if` con dos huecos. `MOSTRAR mayor`
va **debajo** del bloque, fuera de él, porque en el diagrama está después de que
se juntan las flechas.

:::{dibu}

type: flowchart
start: "..."
end: "..."
style: blockly
steps:
  - {io: "LEER a, b"}
  - if: "a > b"
    then:
      - "mayor = a"
    else:
      - "mayor = b"
  - {io: "MOSTRAR mayor"}

:::
<!-- {dibu} -->

::::
<!-- {solution} ej-p-flujo-bloques -->

---

## 4. Herramientas para Diseñar: Pseudocódigo

::::{tip} Conceptos Clave

**TL;DR:** El pseudocódigo es escribir tu algoritmo en "español estructurado" -
no es código real, pero se parece.

**Analogía:** Es como escribir la letra de una canción antes de componerla. No
es la música final, pero tiene la estructura.

**Vocabulario:**
1. **Pseudocódigo:** Código que se parece a un lenguaje de programación, pero
   está en español.
2. **Palabra clave:** Palabras especiales que usamos (`LEER`, `SI`, `MIENTRAS`).
3. **{term}`Indentación`:** Espacios al inicio de una línea para mostrar
   explícitamente a qué instrucción pertenece.

::::
<!-- {tip} Conceptos Clave -->

### ¿Por Qué Usar Pseudocódigo?

**Ventajas:**
- No te distraés con la {term}`sintaxis` de Python.
- Podés pensar en la lógica pura.
- Es fácil de leer para cualquiera.
- Rápido de escribir y modificar.
- Sirve como "plano" para programar.

### Las Palabras Clave que Vamos a Usar

Además de las instrucciones traducidas de forma 'directa' de los diagramas de
flujo, agregaremos algunas más.

| Palabra | Significado | Ejemplo |
|:--------|:------------|:--------|
| `INICIO` | Comienza el algoritmo | `INICIO NombreDelAlgoritmo` |
| `FIN` | Termina el algoritmo | `FIN` |
| `LEER` | Pedir entrada del usuario | `LEER edad` |
| `MOSTRAR` | Mostrar algo en pantalla | `MOSTRAR "Hola"` |
| `⟸` | {term}`Asignación` | `suma ⟸ a + b` |
| `SI ... ENTONCES` | {term}`Condicional` | `SI edad >= 18 ENTONCES` |
| `SINO` | Camino NO del `SI` | `SINO` |
| `SINO SI ... ENTONCES` | Otra condición, si la anterior fue falsa | `SINO SI edad >= 13 ENTONCES` |
| `FIN_SI` | Fin de condición | `FIN_SI` |
| `Y`, `O`, `NO` | Combinar condiciones | `SI edad >= 18 Y edad < 65 ENTONCES` |
| `#` | Comentario | `# Esto es un comentario` |

Y vamos a usar tres tipos de lazos que veremos a continuación.

| Palabra | Significado | Ejemplo |
|:--------|:------------|:--------|
| `MIENTRAS ... HACER` | Lazo mientras | `MIENTRAS contador <= 5 HACER` |
| `FIN_MIENTRAS` | Fin del lazo | `FIN_MIENTRAS` |
| `PARA ... HACER` | Lazo para | `PARA i DESDE 1 HASTA 10 HACER`, `PARA cada numero HACER` |
| `FIN_PARA` | Fin del lazo para | `FIN_PARA` |
| `REPETIR` | Lazo que se ejecuta al menos una vez | `REPETIR` |
| `HASTA QUE` | Fin del lazo: termina cuando la condición se cumple | `HASTA QUE edad >= 1` |

### Plantilla Básica

Todo algoritmo en pseudocódigo sigue una estructura estándar. Comienza con
`INICIO` seguido del nombre del algoritmo, contiene los pasos a seguir en el
medio, y termina con `FIN`. Esta estructura clara ayuda a organizar el
pensamiento y facilita la traducción posterior a código real de cualquier
lenguaje de programación.

```
INICIO NombreDelAlgoritmo
    # Acá van los pasos
FIN
```

### Ejemplo 1: Sumar Dos Números

Este es el ejemplo más simple de un algoritmo: sumar dos números ingresados por
el usuario. Ilustra los conceptos básicos de entrada (LEER), procesamiento
(operación aritmética con ⟸), y salida (MOSTRAR). Es el "Hola Mundo" de los
algoritmos: simple pero completo.

```
INICIO SumarDosNumeros
    # Pedir los números
    MOSTRAR "Ingrese el primer número:"
    LEER numero1
    
    MOSTRAR "Ingrese el segundo número:"
    LEER numero2
    
    # Hacer la suma
    suma ⟸ numero1 + numero2
    
    # Mostrar el resultado
    MOSTRAR "La suma es:", suma
FIN
```

**Leelo en voz alta como si fuera español:**
- "Algoritmo para sumar dos números".
- "Mostrar 'Ingrese el primer número'".
- "Leer numero1".
- Y así...

### Ejemplo 2: Mayor de Edad

Este ejemplo introduce el concepto de decisión con la estructura
`SI-ENTONCES-SINO`. El algoritmo toma una decisión basándose en una condición
(edad >= 18) y ejecuta diferentes acciones según el resultado. Es fundamental
para entender cómo los programas pueden tomar diferentes caminos según los
datos.

```
INICIO MayorDeEdad
    # Pedir edad
    MOSTRAR "Ingrese su edad:"
    LEER edad
    
    # Verificar
    SI edad >= 18 ENTONCES
        MOSTRAR "Sos mayor de edad"
    SINO
        MOSTRAR "Sos menor de edad"
    FIN_SI
FIN
```

**Fijate:**
- El `SI` tiene un `ENTONCES` al final.
- Lo que está dentro del SI está **indentado** (con espacios).
- Hay un `SINO` para el caso contrario.
- Cierra con `FIN_SI`.

### Ejemplo 3: Contar del 1 al 5

Este ejemplo muestra cómo repetir acciones con la estructura `MIENTRAS`. Los
lazos o bucles son esenciales en programación: permiten repetir un bloque de
código mientras se cumpla una condición. Observá cómo el contador se incrementa
en cada iteración, y cómo eventualmente la condición se vuelve falsa para
terminar el lazo.

```
INICIO ContarHastaCinco
    # Empezar desde 1
    contador ⟸ 1
    
    # Repetir mientras sea menor o igual a 5
    MIENTRAS contador <= 5 HACER
        MOSTRAR contador
        contador ⟸ contador + 1
    FIN_MIENTRAS
    
    MOSTRAR "¡Terminé de contar!"
FIN
```

**Notá:**
- `MIENTRAS ... HACER` es un {term}`lazo`.
- Todo lo que está dentro (indentado) se repite.
- `contador ⟸ contador + 1` es muy importante; si no, el {term}`lazo` sería
  infinito (contador debe 'dirigirse' hacia el valor del condicional).
- Cierra con `FIN_MIENTRAS`.

### Ejemplo 4: Promedio de 3 Números

Este ejemplo combina múltiples conceptos: entrada de datos (leer tres números),
procesamiento (sumar y dividir), y salida (mostrar el resultado). El diagrama de
flujo que lo acompaña ilustra visualmente cómo se ejecuta el algoritmo paso a
paso, mostrando las cajas de entrada, proceso y salida. Es un ejemplo completo
de un algoritmo práctico.

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}

type: flowchart
steps:
  - {io: "LEER num1"}
  - {io: "LEER num2"}
  - {io: "LEER num3"}
  - "suma ⟸ num1 + num2 + num3"
  - "promedio ⟸ suma / 3"
  - {io: "MOSTRAR promedio"}

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}

type: flowchart
steps:
  - {io: "LEER num1"}
  - {io: "LEER num2"}
  - {io: "LEER num3"}
  - "suma = num1 + num2 + num3"
  - "promedio = suma / 3"
  - {io: "MOSTRAR promedio"}
style: blockly

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

**Pseudocódigo correspondiente:**

```
INICIO CalcularPromedio
    suma ⟸ 0
    # Entrada de datos
    MOSTRAR "Ingrese el primer número:"
    LEER num1
    
    MOSTRAR "Ingrese el segundo número:"
    LEER num2
    
    MOSTRAR "Ingrese el tercer número:"
    LEER num3
    
    # Procesamiento
    suma ⟸ num1 + num2 + num3
    promedio ⟸ suma / 3
    
    # Salida
    MOSTRAR "El promedio es:", promedio
FIN
```

::::{tip} Tip de Organización

Fijate que organizamos el pseudocódigo en 3 secciones:
1. **Entrada de datos:** Todo lo que pedimos al usuario.
2. **Procesamiento:** Los cálculos y operaciones.
3. **Salida:** Lo que mostramos.

Esto hace que sea mucho más fácil de leer y entender.

::::
<!-- {tip} Tip de Organización -->

### Para practicar

:::{exercise}
:label: ej-p-pseudo

Escribí el pseudocódigo del problema del descuento del ejercicio
{ref}`ej-p-preguntas`, con la plantilla `INICIO ... FIN`.

:::
<!-- {exercise} -->

::::{solution} ej-p-pseudo
:class: dropdown

```{code-block} text
:linenos:
INICIO PrecioConDescuento
    LEER monto
    SI monto > 10000 ENTONCES
        a_pagar ⟸ monto - monto * 10 / 100
    SINO
        a_pagar ⟸ monto
    FIN_SI
    MOSTRAR a_pagar
FIN

```
<!-- {code-block} text -->

Una variante igual de válida es `a_pagar ⟸ monto * 0.9`. Lo importante es que la
comparación sea `>` y no `>=`: así lo decidimos en la pregunta 4.

::::
<!-- {solution} ej-p-pseudo -->

---

(pruebas-escritorio)=
## 5. Pruebas de Escritorio: Verificar que Funciona

::::{tip} Conceptos Clave

**TL;DR:** Las pruebas de escritorio son "ejecutar" tu algoritmo **en papel**
para verificar que funciona ANTES de programar.

**Analogía:** Es como cuando revisás tu tarea de matemáticas antes de
entregarla. Verificás cada paso con valores de ejemplo.

**Vocabulario:**
1. **Traza:** El seguimiento paso a paso de la ejecución.
2. **Tabla de traza:** Tabla donde anotamos los valores de las variables.
3. **Caso de prueba:** Un ejemplo con valores específicos.
4. **Verificación:** Comprobar que el resultado es correcto.

::::
<!-- {tip} Conceptos Clave -->

### ¿Por Qué Hacer Pruebas de Escritorio?

**Razones importantes:**

1. **Encontrar errores de lógica** antes de programar.
2. **Entender cómo funciona** tu algoritmo.
3. **Ahorrar tiempo:** es más fácil corregir el pseudocódigo que código Python.
4. **Ganar confianza:** sabés que va a funcionar.
5. **Practicar** el pensamiento algorítmico.

::::{note} Historia Real

**Estudiante A:** No hace pruebas de escritorio
- Escribe 50 líneas de código Python.
- No funciona.
- Pasa 2 horas buscando el error.
- Se frustra.

**Estudiante B:** Hace pruebas de escritorio
- Encuentra un error en el pseudocódigo en 5 minutos.
- Lo corrige.
- Programa en Python.
- Funciona a la primera.

**¿Cuál preferís ser?**

::::
<!-- {note} Historia Real -->

### Cómo Hacer Pruebas de Escritorio

**Paso 1: Preparar la Tabla**

Crear una tabla con:
- Una columna por cada **{term}`variable`**.
- Filas para cada **paso**.
- Columna extra para **salida** (si hay print).

**Paso 2: Elegir Valores de Prueba**

Elegir números que:
- Sean fáciles de calcular mentalmente.
- Cubran diferentes casos (positivos, negativos, cero).
- No sean muy grandes.

**Paso 3: Ejecutar Paso a Paso**

- Ir línea por línea del pseudocódigo.
- Actualizar la tabla en cada {term}`asignación`.
- Marcar cuando hay salida.
- Seguir las condiciones (SI/MIENTRAS).

**Paso 4: Verificar**

- ¿El resultado final es correcto?
- ¿Tiene sentido?
- ¿Probamos casos diferentes?

### Ejemplo Completo: Promedio de 2 Números

**Pseudocódigo:**

```
LEER num1
LEER num2
suma ⟸ num1 + num2
promedio ⟸ suma / 2
MOSTRAR promedio
```

**Caso de prueba:** `num1 = 8`, `num2 = 12`

**Tabla de traza:**

| Paso | Línea | num1 | num2 | suma | promedio | Salida |
|:-----|:------|:-----|:-----|:-----|:---------|:-------|
| 1 | LEER num1 | 8 | - | - | - | - |
| 2 | LEER num2 | 8 | 12 | - | - | - |
| 3 | suma ⟸ num1 + num2 | 8 | 12 | 20 | - | - |
| 4 | promedio ⟸ suma / 2 | 8 | 12 | 20 | 10 | - |
| 5 | MOSTRAR promedio | 8 | 12 | 20 | 10 | "El promedio es: 10" |

**Verificación:**
- ¿20 / 2 = 10? ✓ Sí.
- ¿El promedio de 8 y 12 es 10? ✓ Sí.
- **¡Funciona!**

### Ejemplo con Decisión: Par o Impar

Este ejemplo combina el uso del {term}`operador` módulo (%) con una estructura
de decisión. El operador módulo retorna el resto de una división, y es
fundamental para determinar si un número es par o impar. El diagrama de flujo
muestra claramente cómo la decisión divide el flujo del algoritmo en dos caminos
posibles, uno para cada resultado.

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}

type: flowchart
steps:
  - {io: "LEER numero"}
  - if: "numero % 2 == 0"
    then:
      - {io: "MOSTRAR Es par"}
    else:
      - {io: "MOSTRAR Es impar"}

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}

type: flowchart
steps:
  - {io: "LEER numero"}
  - if: "numero % 2 == 0"
    then:
      - {io: "MOSTRAR Es par"}
    else:
      - {io: "MOSTRAR Es impar"}
style: blockly

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

**Pseudocódigo:**

```
LEER numero
SI numero % 2 == 0 ENTONCES
    MOSTRAR "Es par"
SINO
    MOSTRAR "Es impar"
FIN_SI
```

**Caso de prueba 1:** `numero = 6`

| Paso | número | numero % 2 | {term}`Condición` | Salida |
|:-----|:-------|:-----------|:----------|:-------|
| 1 | 6 | - | - | - |
| 2 | 6 | 0 | 0 == 0 → Verdadero | - |
| 3 | 6 | 0 | Entra al SI | "Es par" |

**Caso de prueba 2:** `numero = 7`

| Paso | número | numero % 2 | Condición | Salida |
|:-----|:-------|:-----------|:----------|:-------|
| 1 | 7 | - | - | - |
| 2 | 7 | 1 | 1 == 0 → Falso | - |
| 3 | 7 | 1 | Entra al SINO | "Es impar" |

**Verificación:**
- 6 es par ✓
- 7 es impar ✓
- **¡Funciona para ambos casos!**

::::{note} Recordatorio del Operador %

El operador `%` (módulo) te da el **resto** de una división:
- `6 % 2 = 0` (6 dividido 2 es 3, resto 0).
- `7 % 2 = 1` (7 dividido 2 es 3, resto 1).
- `10 % 3 = 1` (10 dividido 3 es 3, resto 1).

**Truco para par/impar:**
- Si `numero % 2 == 0`, el número es par.
- Si `numero % 2 == 1`, el número es impar.

::::
<!-- {note} Recordatorio del Operador % -->

### Ejemplo con Lazo: Suma de 1 al 5

**Pseudocódigo:**

```
suma ⟸ 0
i ⟸ 1
MIENTRAS i <= 5 HACER
    suma ⟸ suma + i
    i ⟸ i + 1
FIN_MIENTRAS
MOSTRAR suma
```

**Tabla de traza:**

| Paso | i | suma | i <= 5 | Acción | Salida |
|:-----|:--|:-----|:-------|:-------|:-------|
| 1 | - | 0 | - | Inicializar suma | - |
| 2 | 1 | 0 | - | Inicializar i | - |
| 3 | 1 | 0 | Verdadero | Entra al lazo | - |
| 4 | 1 | 1 | - | suma = 0 + 1 | - |
| 5 | 2 | 1 | - | i = 1 + 1 | - |
| 6 | 2 | 1 | Verdadero | Vuelve al MIENTRAS | - |
| 7 | 2 | 3 | - | suma = 1 + 2 | - |
| 8 | 3 | 3 | - | i = 2 + 1 | - |
| 9 | 3 | 3 | Verdadero | Vuelve al MIENTRAS | - |
| 10 | 3 | 6 | - | suma = 3 + 3 | - |
| 11 | 4 | 6 | - | i = 3 + 1 | - |
| 12 | 4 | 6 | Verdadero | Vuelve al MIENTRAS | - |
| 13 | 4 | 10 | - | suma = 6 + 4 | - |
| 14 | 5 | 10 | - | i = 4 + 1 | - |
| 15 | 5 | 10 | Verdadero | Vuelve al MIENTRAS | - |
| 16 | 5 | 15 | - | suma = 10 + 5 | - |
| 17 | 6 | 15 | - | i = 5 + 1 | - |
| 18 | 6 | 15 | Falso | Sale del lazo | - |
| 19 | 6 | 15 | - | - | "La suma es: 15" |

**Verificación:**
- 1 + 2 + 3 + 4 + 5 = 15 ✓
- El lazo se ejecutó 5 veces ✓
- **¡Funciona!**

::::{warning} Observación Importante

Fijate que en cada vuelta del {term}`lazo`:
1. Sumamos el valor actual de `i` a `suma`.
2. Aumentamos `i` en 1.

Si nos olvidamos de `i ⟸ i + 1`, el lazo sería **infinito** porque `i` siempre
sería 1.

::::
<!-- {warning} Observación Importante -->

### Para practicar

::::{exercise}
:label: ej-p-traza

Hacé la prueba de escritorio de este algoritmo. ¿Qué muestra?

```{code-block} text
:linenos:
INICIO Misterio
    x ⟸ 1
    MIENTRAS x < 20 HACER
        x ⟸ x * 3
    FIN_MIENTRAS
    MOSTRAR x
FIN

```
<!-- {code-block} text -->

:::{dibu}

type: trace_table
variant: program
condition: 'x < 20'
columns: [x]
rows:
  - {stage: initial, step: 'x ⟸ 1', values: [1]}
  - {stage: iteration, step: 'Vuelta 1', check: null, values: [null]}
  - {stage: iteration, step: 'Vuelta 2', check: null, values: [null]}
  - {stage: iteration, step: 'Vuelta 3', check: null, values: [null]}
  - {stage: iteration, step: 'Evaluar', check: null, values: [null]}
  - {stage: output, step: 'MOSTRAR x', values: [null], output: null}

:::
<!-- {dibu} -->

::::
<!-- {exercise} -->

::::{solution} ej-p-traza
:class: dropdown

:::{dibu}

type: trace_table
variant: program
condition: 'x < 20'
columns: [x]
rows:
  - {stage: initial, step: 'x ⟸ 1', values: [1]}
  - {stage: iteration, step: 'Vuelta 1', check: true, values: [3]}
  - {stage: iteration, step: 'Vuelta 2', check: true, values: [9]}
  - {stage: iteration, step: 'Vuelta 3', check: true, values: [27]}
  - {stage: iteration, step: 'Evaluar', check: false, values: [27]}
  - {stage: output, step: 'MOSTRAR x', values: [27], output: 27}

:::
<!-- {dibu} -->

Muestra `27`, que **no** es menor que 20. La condición se revisa al comienzo de
cada vuelta, así que el lazo termina recién cuando `x` ya se pasó.

::::
<!-- {solution} ej-p-traza -->

---

## 6. Ejercicios Resueltos Paso a Paso

Ahora vamos a resolver problemas completos, siguiendo TODOS los pasos que
aprendimos.

### Ejercicio 1: Calculadora Simple

**Problema:** Hacer una calculadora que pida dos números y una operación (+, -,
*, /) y muestre el resultado.

#### Paso 1: Las 5 Preguntas

1. **¿Qué datos necesito?**
   - Dos números (pueden ser decimales).
   - Una operación: "+", "-", "*" o "/".

2. **¿Qué resultado quiero?**
   - El resultado de la operación.

3. **¿Qué pasos debo seguir?**
   - Pedir el primer número.
   - Pedir la operación.
   - Pedir el segundo número.
   - Según la operación, hacer el cálculo correspondiente.
   - Mostrar el resultado.

4. **¿Hay situaciones especiales?**
   - División por cero (no se puede).
   - Operación inválida (que no sea +, -, *, /).

5. **¿Necesito repetir algo?**
   - No.

#### Paso 2: Pseudocódigo

```
INICIO Calculadora
    # Entrada
    MOSTRAR "Ingrese el primer número:"
    LEER num1
    
    MOSTRAR "Ingrese la operación (+, -, *, /):"
    LEER operacion
    
    MOSTRAR "Ingrese el segundo número:"
    LEER num2
    
    # Procesamiento
    SI operacion == "+" ENTONCES
        resultado ⟸ num1 + num2
    SINO SI operacion == "-" ENTONCES
        resultado ⟸ num1 - num2
    SINO SI operacion == "*" ENTONCES
        resultado ⟸ num1 * num2
    SINO SI operacion == "/" ENTONCES
        SI num2 != 0 ENTONCES
            resultado ⟸ num1 / num2
        SINO
            MOSTRAR "Error: No se puede dividir por cero"
            FIN
        FIN_SI
    SINO
        MOSTRAR "Operación inválida"
        FIN
    FIN_SI
    
    # Salida
    MOSTRAR "El resultado es:", resultado
FIN
```

#### Paso 3: Prueba de Escritorio

**Caso 1:** `num1 = 10`, `operacion = "+"`, `num2 = 5`

| Paso | num1 | operacion | num2 | resultado | Salida |
|:-----|:-----|:----------|:-----|:----------|:-------|
| 1 | 10 | - | - | - | - |
| 2 | 10 | "+" | - | - | - |
| 3 | 10 | "+" | 5 | - | - |
| 4 | 10 | "+" | 5 | 15 | - |
| 5 | 10 | "+" | 5 | 15 | "El resultado es: 15" |

**Verificación:** 10 + 5 = 15 ✓

**Caso 2:** `num1 = 10`, `operacion = "/"`, `num2 = 0`

| Paso | num1 | operacion | num2 | Condición | Salida |
|:-----|:-----|:----------|:-----|:----------|:-------|
| 1 | 10 | - | - | - | - |
| 2 | 10 | "/" | - | - | - |
| 3 | 10 | "/" | 0 | - | - |
| 4 | 10 | "/" | 0 | operacion == "/" → Sí | - |
| 5 | 10 | "/" | 0 | num2 != 0 → No | "Error: No se puede dividir por cero" |

**Verificación:** Detecta el error ✓

#### Paso 4: Un vistazo a Python

:::{note} Todavía no hace falta entenderlo
:class: dropdown

Así queda este algoritmo escrito en Python. Las instrucciones se ven en el
{ref}`capítulo 1 <fundamentos>` (`input`, `print`) y en los capítulos {ref}`2 <control-flujo>` (`if`) y {ref}`3 <lazos-capitulo>` (`while`, `for`). Cuando
llegues ahí, volvé a este ejemplo y compará cada línea con el pseudocódigo.

% chequeo: omitir
% hijitus: entrada 10 + 5
```{code-block} python
:linenos:
# Calculadora simple
num1 = float(input("Ingrese el primer número: "))
operacion = input("Ingrese la operación (+, -, *, /): ")
num2 = float(input("Ingrese el segundo número: "))

if operacion == "+":
    resultado = num1 + num2
    print(f"El resultado es: {resultado}")
elif operacion == "-":
    resultado = num1 - num2
    print(f"El resultado es: {resultado}")
elif operacion == "*":
    resultado = num1 * num2
    print(f"El resultado es: {resultado}")
elif operacion == "/":
    if num2 != 0:
        resultado = num1 / num2
        print(f"El resultado es: {resultado}")
    else:
        print("Error: No se puede dividir por cero")
else:
    print("Operación inválida")

```
<!-- {code-block} python -->

:::
<!-- {note} Todavía no hace falta entenderlo -->

### Ejercicio 2: Suma de Números Hasta que el Usuario Diga "Basta"

**Problema:** Pedir números al usuario, sumarlos, y parar cuando ingrese 0.

#### Paso 1: Las 5 Preguntas

1. **Entrada:** Números (cantidad desconocida), hasta que ingrese 0.
2. **Salida:** La suma de todos los números.
3. **Pasos:** Inicializar suma en 0, pedir número, mientras no sea 0, sumarlo y
   pedir otro.
4. **Casos especiales:** Si el primer número es 0, la suma es 0.
5. **Repeticiones:** Sí, pero no sabemos cuántas (depende del usuario).

#### Paso 2: Pseudocódigo

```
INICIO SumaHastaCero
    suma ⟸ 0
    
    MOSTRAR "Ingrese un número (0 para terminar):"
    LEER numero
    
    MIENTRAS numero != 0 HACER
        suma ⟸ suma + numero
        MOSTRAR "Ingrese otro número (0 para terminar):"
        LEER numero
    FIN_MIENTRAS
    
    MOSTRAR "La suma total es:", suma
FIN
```

#### Paso 3: Prueba de Escritorio

**Caso:** Usuario ingresa: 5, 10, 15, 0

| Paso | numero | suma | Condición | Salida |
|:-----|:-------|:-----|:----------|:-------|
| 1 | - | 0 | - | - |
| 2 | 5 | 0 | - | - |
| 3 | 5 | 0 | 5 != 0 → Verdadero | - |
| 4 | 5 | 5 | - | - |
| 5 | 10 | 5 | - | - |
| 6 | 10 | 5 | 10 != 0 → Verdadero | - |
| 7 | 10 | 15 | - | - |
| 8 | 15 | 15 | - | - |
| 9 | 15 | 15 | 15 != 0 → Verdadero | - |
| 10 | 15 | 30 | - | - |
| 11 | 0 | 30 | - | - |
| 12 | 0 | 30 | 0 != 0 → Falso | - |
| 13 | 0 | 30 | Sale del lazo | "La suma total es: 30" |

**Verificación:** 5 + 10 + 15 = 30 ✓

#### Paso 4: Un vistazo a Python

:::{note} Todavía no hace falta entenderlo
:class: dropdown

Así queda este algoritmo escrito en Python. Las instrucciones se ven en el
{ref}`capítulo 1 <fundamentos>` (`input`, `print`) y en los capítulos {ref}`2 <control-flujo>` (`if`) y {ref}`3 <lazos-capitulo>` (`while`, `for`). Cuando
llegues ahí, volvé a este ejemplo y compará cada línea con el pseudocódigo.

% chequeo: omitir
% hijitus: entrada 5 10 0
```{code-block} python
:linenos:
suma = 0

numero = float(input("Ingrese un número (0 para terminar): "))

while numero != 0:
    suma = suma + numero
    numero = float(input("Ingrese otro número (0 para terminar): "))

print(f"La suma total es: {suma}")

```
<!-- {code-block} python -->

:::
<!-- {note} Todavía no hace falta entenderlo -->

### Para practicar

Resolvé estos dos con los mismos pasos: las 5 preguntas, el pseudocódigo y la
prueba de escritorio.

::::{exercise}
:label: ej-p-signo

Leer un número y decir si es positivo, negativo o cero.

::::
<!-- {exercise} -->

::::{solution} ej-p-signo
:class: dropdown

1. **Entrada:** un número (puede ser decimal).
2. **Salida:** «Positivo», «Negativo» o «Cero».
3. **Pasos:** leer el número, compararlo con 0 y mostrar el mensaje.
4. **Casos especiales:** el cero no es ni positivo ni negativo: necesita su
   propia rama.
5. **Repeticiones:** no.

```{code-block} text
:linenos:
INICIO PositivoNegativoCero
    MOSTRAR "Ingrese un número:"
    LEER numero

    SI numero > 0 ENTONCES
        MOSTRAR "El número es positivo"
    SINO SI numero < 0 ENTONCES
        MOSTRAR "El número es negativo"
    SINO
        MOSTRAR "El número es cero"
    FIN_SI
FIN

```
<!-- {code-block} text -->

Para la prueba de escritorio alcanzan tres casos, uno por rama: `5`, `-3` y `0`.

::::
<!-- {solution} ej-p-signo -->

::::{exercise}
:label: ej-p-tabla

Mostrar la tabla de multiplicar de un número, del 1 al 10.

::::
<!-- {exercise} -->

::::{solution} ej-p-tabla
:class: dropdown

1. **Entrada:** un número.
2. **Salida:** 10 líneas con las multiplicaciones.
3. **Pasos:** leer el número y, del 1 al 10, multiplicar y mostrar.
4. **Casos especiales:** ninguno: funciona con cualquier número.
5. **Repeticiones:** sí, 10 veces, una cantidad conocida: es un `PARA`.

```{code-block} text
:linenos:
INICIO TablaMultiplicar
    MOSTRAR "Ingrese un número:"
    LEER numero

    PARA i DESDE 1 HASTA 10 HACER
        resultado ⟸ numero * i
        MOSTRAR numero, "x", i, "=", resultado
    FIN_PARA
FIN

```
<!-- {code-block} text -->

Prueba de escritorio con `numero = 5` (parcial):

| i | resultado | Salida |
|:--|:--|:--|
| 1 | 5 | `5 x 1 = 5` |
| 2 | 10 | `5 x 2 = 10` |
| … | … | … |
| 10 | 50 | `5 x 10 = 50` |

::::
<!-- {solution} ej-p-tabla -->

---

## 7. Patrones Comunes que Vas a Ver Siempre

Hay ciertos "patrones" que aparecen una y otra vez en programación. Si los
reconocés, programar es mucho más fácil: en lugar de inventar una solución desde
cero, reconocés qué patrón pide el problema y lo adaptás.

Acá los vas a ver en pseudocódigo. En el {ref}`capítulo 3 <lazos-capitulo>`
aparecen los mismos cinco, con los mismos nombres, escritos en Python.

(patron-acumulador)=
### Patrón 1: El Acumulador

El {term}`acumulador` es uno de los patrones más fundamentales en programación.
Consiste en una {term}`variable` que va "acumulando" o "juntando" valores a
medida que se procesan datos. Es especialmente útil para calcular sumas,
productos, o cualquier operación que necesite combinar múltiples valores en uno
solo. El concepto clave es mantener un total parcial que se actualiza en cada
iteración.

**¿Qué es?** Una variable que va "juntando" valores.

**Ejemplo:** Sumar números

```
suma ⟸ 0
PARA cada numero HACER
    suma ⟸ suma + numero
FIN_PARA
```

**Clave:** 
- Empezar en 0 (o 1 para multiplicación).
- En cada vuelta, sumar (o multiplicar) y guardar el resultado.

**En Python:** {ref}`capítulo 3 <while-acumulador>`.

(patron-contador)=
### Patrón 2: El Contador

El {term}`contador` es otro patrón esencial que aparece constantemente en
programación. A diferencia del acumulador que suma valores, el contador
simplemente cuenta cuántas veces ocurre algo. Es útil para estadísticas,
validaciones, o cualquier situación donde necesitás saber "cuántos" elementos
cumplen cierta condición. La clave es incrementar en 1 cada vez que se cumple la
condición.

**¿Qué es?** Una variable que cuenta cuántas veces pasa algo.

**Ejemplo:** Contar cuántos números son positivos.

```
contador ⟸ 0
PARA cada numero HACER
    SI numero > 0 ENTONCES
        contador ⟸ contador + 1
    FIN_SI
FIN_PARA
```

**Clave:**
- Empezar en 0.
- Cuando pasa lo que querés contar, sumar 1.

**En Python:** {ref}`capítulo 3 <py-patron-contador>`.

(patron-maximo)=
### Patrón 3: Buscar el Máximo (o Mínimo)

Encontrar el valor máximo o mínimo en un conjunto de datos es un problema
clásico en programación. Este patrón mantiene el "mejor" valor encontrado hasta
el momento y lo compara con cada nuevo valor. Si se encuentra uno mejor, se
reemplaza. Es fundamental para ordenamiento, búsquedas, y optimización. El truco
está en empezar con el primer valor como candidato inicial.

**¿Qué es?** Encontrar el número más grande (o más chico).

**Ejemplo:** Encontrar el número más grande.

```
maximo ⟸ primer_numero
PARA cada numero HACER
    SI numero > maximo ENTONCES
        maximo ⟸ numero
    FIN_SI
FIN_PARA
```

**Clave:**
- Empezar con el primer valor.
- Si encontrás uno más grande, reemplazarlo.

**En Python:** {ref}`capítulo 3 <py-patron-maximo>`.

(patron-bandera)=
### Patrón 4: La Bandera (Flag)

La {term}`bandera` o flag es una {term}`variable` {term}`booleana<Booleano>`
(Verdadero/Falso) que "recuerda" si algo ocurrió durante el procesamiento. Es
útil cuando necesitás verificar la presencia de algo sin importar cuántas veces
ocurra. Una vez que la bandera se activa (cambia a Verdadero), permanece así.
Este patrón es común en validaciones, búsquedas, y control de flujo.

**¿Qué es?** Una variable que "recuerda" si algo pasó.

**Ejemplo:** Ver si hay algún número negativo.

```
hay_negativo ⟸ Falso
PARA cada numero HACER
    SI numero < 0 ENTONCES
        hay_negativo ⟸ Verdadero
    FIN_SI
FIN_PARA

SI hay_negativo ENTONCES
    MOSTRAR "Hay al menos un negativo"
FIN_SI
```

**Clave:**
- Empezar en Falso.
- Cuando encontrás lo que buscás, cambiar a Verdadero.
- Al final, chequear el valor.

**En Python:** {ref}`capítulo 3 <banderas-control>`.

(patron-validacion)=
### Patrón 5: Validación de Entrada

La validación de entrada es crucial para crear programas robustos. Este patrón
usa un {term}`lazo` que se repite hasta que el usuario ingrese un dato válido.
Es esencial para prevenir errores y garantizar que el programa reciba datos
dentro del rango esperado. Combina lazos con condiciones para crear una
experiencia de usuario más amigable y programas más confiables.

**¿Qué es?** Seguir pidiendo un dato hasta que sea válido.

**Ejemplo:** Pedir una edad entre 1 y 120.

```
REPETIR
    MOSTRAR "Ingrese edad (1-120):"
    LEER edad
    SI edad < 1 O edad > 120 ENTONCES
        MOSTRAR "Edad inválida, intente de nuevo"
    FIN_SI
HASTA QUE edad >= 1 Y edad <= 120

# Acá ya tengo una edad válida
```

**Clave:**
- Usar un {term}`lazo` que repite hasta tener un valor válido.
- Dar feedback al usuario si se equivoca.

**En Python:** {ref}`capítulo 3 <while-compuesto>`. Python no tiene `REPETIR ...
HASTA QUE`: se escribe con un `while` que pregunta lo contrario («mientras sea
inválido»).

### Para practicar

:::{exercise}
:label: ej-p-patrones

¿Qué patrón resuelve cada problema?

1. El total recaudado por un comercio en el día.
2. Cuántos estudiantes aprobaron un parcial.
3. La temperatura más baja de la semana.
4. Saber si algún producto se quedó sin stock.
5. Pedir un número de mes hasta que esté entre 1 y 12.

:::
<!-- {exercise} -->

::::{solution} ej-p-patrones
:class: dropdown

1. {ref}`Acumulador <patron-acumulador>`: se suma cada venta.
2. {ref}`Contador <patron-contador>`: se suma 1 por cada nota aprobada.
3. {ref}`Mínimo <patron-maximo>`: el patrón del máximo, comparando con `<`.
4. {ref}`Bandera <patron-bandera>`: alcanza con saber si pasó, no cuántas veces.
5. {ref}`Validación de entrada <patron-validacion>`.

::::
<!-- {solution} ej-p-patrones -->

---


## 8. Ejercicios para Practicar

Para poner en práctica todo lo aprendido, hemos preparado una colección completa
de ejercicios organizados por nivel de dificultad y con distintos niveles de
ayuda (desde diagramas completos hasta solo enunciados).


Están en el [banco de
ejercicios](https://ingcom-unrn.github.io/enunciados-python/), organizados en
guías:

1. [Algoritmos en
   pseudocódigo](https://ingcom-unrn.github.io/enunciados-python/guias/pseudocodigo.html):
   problemas Parsons (_líneas de código mezcladas_) para reforzar la
   programación, y pruebas de escritorio para aprender a leer código y seguir su
   funcionamiento sin depender de la computadora.
2. [Primeros
   programas](https://ingcom-unrn.github.io/enunciados-python/guias/primeros-programas.html):
   enunciados con ayuda decreciente, del diagrama de flujo completo al enunciado
   solo. Cada uno se abre en [hijitus](https://ingcom-unrn.github.io/hijitus/),
   el entorno del curso.


Allí encontrarás ejercicios clásicos como sumas, promedios, tablas de
multiplicar, factoriales, series de Fibonacci y más. ¡Te recomendamos hacerlos
todos!

---

## 9. Resumen

:::{figure} 0_primeros_pasos/proceso_completo.svg
:label: fig-proceso-completo
:align: center
:width: 95%

Proceso completo de 4 pasos: de problema a código con tiempos estimados

:::
<!-- {figure} 0_primeros_pasos/proceso_completo.svg -->

::::{tip} El Proceso Completo

**Cuando te dan un problema, seguí estos pasos:**

1. **Leer y entender:** No empieces hasta entender completamente.
2. **Responder las 5 preguntas:** Entrada, salida, proceso, casos especiales,
   repeticiones.
3. **Hacer diagrama de flujo O pseudocódigo:** Elegí el que te resulte más
   fácil.
4. **Hacer prueba de escritorio:** Con al menos 2 casos diferentes.
5. **Si funciona en papel, programar en Python:** Traducir paso a paso.
6. **Probar el código:** Con los mismos casos de la prueba de escritorio.
7. **Si no funciona, volver al pseudocódigo:** Buscar el error en la lógica.

**¡NO salteés pasos!** Cada uno tiene su propósito.

::::
<!-- {tip} El Proceso Completo -->

### Conexión con el Método de Pólya

El proceso completo es el {ref}`método de Pólya <metodo-polya>`:

1. **Comprender** → Las 5 preguntas (entrada, salida, casos especiales).
2. **Planificar** → Las 5 preguntas (proceso, repeticiones).
3. **Ejecutar** → Diagrama de flujo o pseudocódigo, y después Python.
4. **Examinar** → Prueba de escritorio, y después ejecutar con los mismos casos.

### Mapa del capítulo

Repasemos los pasos fundamentales para plantear algoritmos:

:::{mermaid}

mindmap
  root((Algoritmos))
    Análisis
      Entrada
      Salida
      Proceso
      Casos especiales
    Diseño
      Diagrama de Flujo
        Visual
        Símbolos estándar
      Pseudocódigo
        Texto estructurado
        Palabras clave
    Verificación
      Prueba de Escritorio
        Tabla de traza
        Casos de prueba
        Corrección temprana

:::
<!-- {mermaid} -->

:::{tip} Checklist de lo aprendido

Marcá lo que ya dominás:

- [ ] Identificar entradas, salidas y procesos de un problema.
- [ ] Dibujar diagramas de flujo con los símbolos correctos.
- [ ] Escribir pseudocódigo claro y estructurado.
- [ ] Realizar una prueba de escritorio paso a paso.
- [ ] Detectar errores lógicos antes de programar.
- [ ] Reconocer los patrones acumulador, contador, máximo, bandera y validación.

Si marcaste todo, ¡estás listo para el próximo capítulo!

:::
<!-- {tip} Checklist de lo aprendido -->

### ¿Qué sigue?

Ahora que sabés cómo pensar y diseñar soluciones, es hora de aprender las
herramientas básicas del lenguaje Python.

:::{mermaid}

graph LR
    A[Capítulo 0<br/>Algoritmos] --> B[Capítulo 1<br/>Fundamentos]
    B --> C[Capítulo 2<br/>Condicionales]
    C --> D[Capítulo 3<br/>Lazos]

    style A fill:#c8e6c9,stroke:#2e7d32,stroke-width:3px
    style B fill:#fff9c4,stroke:#f57f17
    style C fill:#e1f5fe,stroke:#0277bd
    style D fill:#f3e5f5,stroke:#7b1fa2

:::
<!-- {mermaid} -->

:::{important} Practica, practica, practica

**La programación NO se aprende leyendo, se aprende HACIENDO.**

No pases al siguiente capítulo hasta que puedas:
1. Resolver un problema simple en papel (diseño y prueba).
2. Explicarle a alguien qué es un algoritmo.
3. Entender por qué es importante planificar antes de programar.

**Recordá:** Los mejores programadores del mundo no llegaron ahí por ser genios,
sino por **practicar constantemente**. Cada error que cometas hoy es una lección
que no olvidarás mañana.

¡Vamos Manaos!

:::
<!-- {important} Practica, practica, practica -->

---

(glosario-primeros-pasos)=
## Glosario

:::{glossary}

Algoritmo
: Secuencia finita de pasos precisos y ordenados para resolver un problema o realizar una tarea.

Diagrama de flujo
: Representación gráfica de un algoritmo usando símbolos estándar (óvalos, rectángulos, rombos) conectados por flechas.

Pseudocódigo
: Forma de escribir algoritmos utilizando un lenguaje cercano al humano (español estructurado) pero con la estructura de un lenguaje de programación.

Prueba de escritorio
: Técnica manual para verificar la lógica de un algoritmo siguiendo sus pasos con valores de prueba y registrando los cambios en las variables.

Entrada
: Datos o información que recibe un algoritmo para ser procesados.

Salida
: Resultados o información que produce un algoritmo después del procesamiento.

Proceso
: Conjunto de operaciones y cálculos que transforman las entradas en salidas.


Constante
: Valor que no cambia durante la ejecución del algoritmo.

Depuración
: Proceso de identificar y corregir errores en un algoritmo o programa.

:::
<!-- {glossary} -->

% deckard export apunte: inicio (generado: no editar a mano)
:::{seealso} Ejercicios para practicar

-
  **[Pseudocódigo](https://ingcom-unrn.github.io/enunciados-python/consignas/pseudocodigo/tema-pseudocodigo.html)**:
  23 ejercicios en el banco de enunciados.
  - [Aprobar o
    desaprobar](https://ingcom-unrn.github.io/enunciados-python/consignas/pseudocodigo/pseudo-parsons-aprobar-o-desaprobar.html)
    · B2 · ~10 min
  - [Calcular área de
    círculo](https://ingcom-unrn.github.io/enunciados-python/consignas/pseudocodigo/pseudo-parsons-calcular-area-de-circulo.html)
    · B2 · ~10 min
  - [Calcular
    doble](https://ingcom-unrn.github.io/enunciados-python/consignas/pseudocodigo/pseudo-parsons-calcular-doble.html)
    · B2 · ~10 min
  - [Convertir horas a
    minutos](https://ingcom-unrn.github.io/enunciados-python/consignas/pseudocodigo/pseudo-parsons-convertir-horas-a-minutos.html)
    · B2 · ~10 min
  - [Mayor de
    edad](https://ingcom-unrn.github.io/enunciados-python/consignas/pseudocodigo/pseudo-parsons-mayor-de-edad.html)
    · B2 · ~10 min
- **[Pruebas de
  escritorio](https://ingcom-unrn.github.io/enunciados-python/consignas/prueba_escritorio/tema-prueba_escritorio.html)**:
  10 ejercicios en el banco de enunciados.
  - [Área de
    rectángulo](https://ingcom-unrn.github.io/enunciados-python/consignas/prueba_escritorio/pseudo-escritorio-area-de-rectangulo.html)
    · B3 · ~15 min
  - [Descuento del
    10%](https://ingcom-unrn.github.io/enunciados-python/consignas/prueba_escritorio/pseudo-escritorio-descuento-del-10.html)
    · B3 · ~15 min
  - [Número positivo o
    negativo](https://ingcom-unrn.github.io/enunciados-python/consignas/prueba_escritorio/pseudo-escritorio-numero-positivo-o-negativo.html)
    · B3 · ~15 min
  - [Tabla del
    5](https://ingcom-unrn.github.io/enunciados-python/consignas/prueba_escritorio/pseudo-escritorio-tabla-del-5.html)
    · B3 · ~15 min
  - [Aprobar o
    desaprobar](https://ingcom-unrn.github.io/enunciados-python/consignas/prueba_escritorio/pseudo-escritorio-aprobar-o-desaprobar.html)
    · B3 · ~15 min

Desde la página de cada ejercicio, «▶ Abrir en hijitus» lo abre en
[hijitus](https://ingcom-unrn.github.io/hijitus/), el entorno del curso:
ahí lo resolvés en texto o con bloques, y lo ejecutás y depurás paso a paso.

:::
<!-- {seealso} Ejercicios para practicar -->
% deckard export apunte: fin
