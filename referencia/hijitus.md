---
title: Hijitus IDE
short_title: Hijitus IDE
subtitle: El entorno de trabajo.
---

(hijitus)=
# Hijitus

[Hijitus](https://ingcom-unrn.github.io/hijitus/) es el entorno en el que se
escriben, ejecutan y depuran los programas del curso. Funciona dentro del
navegador, así que no hace falta instalar Python ni ningún otro programa. Sirve
cualquier dispositivo con un navegador moderno, pero conviene usar un teclado
físico, porque se escribe mucho código.

Este apéndice cubre lo necesario para empezar. El resto de las opciones está en
el menú **Ayuda** de hijitus.

## Abrirlo

Entrá a <https://ingcom-unrn.github.io/hijitus/>. La primera vez tarda un poco
más, porque el navegador descarga el intérprete de Python. Las siguientes veces
abre más rápido.

La pantalla se divide en paneles. Los que vas a usar desde el principio son:

- **Código:** donde se escribe el programa, como texto.
- **Bloques:** el mismo programa, dibujado como bloques que encastran.
- **Terminal:** donde aparece lo que el programa muestra con `print()` y donde
  se escribe lo que pide `input()`.

## Tu primer programa

1. Escribí en el panel de código:

   ```python
   print("¡Hola Mundo!")
   ```

2. Ejecutalo con el botón **Ejecutar** o con la tecla `F5`.
3. Mirá la terminal: tiene que aparecer `¡Hola Mundo!`.

Si el programa usa `input()`, la ejecución se detiene en la terminal hasta que
escribas un valor y presiones `Enter`.

## Texto y bloques

Las vistas de código y de bloques están sincronizadas: lo que cambiás en una
aparece en la otra. Los bloques muestran Python real (`if`, `while`, `for x in
range(...)`), no frases en castellano, porque el objetivo es que al terminar el
curso escribas Python sin necesitarlos.

Los bloques son la misma representación que aparece en el apunte junto a los
diagramas de flujo. La traducción entre ambos está en {ref}`flujo-bloques`.

Si un bloque tiene un hueco sin completar, en el texto aparece como `___` y
hijitus no ejecuta el programa hasta que lo completes.

## Cuando aparece un error

Equivocarse es parte de programar. Cuando el programa falla, hijitus:

- resalta la parte exacta de la línea que produjo el error;
- explica en castellano qué pasó y sugiere qué revisar, con los nombres y
  valores de tu programa;
- muestra debajo el mensaje original de Python, que es el que vas a ver en
  cualquier otro entorno.

Leé primero la explicación y después el mensaje original: así aprendés a
reconocer los errores de Python por su nombre (`NameError`, `TypeError`,
`ValueError`).

Si el programa no termina nunca, por ejemplo por un {term}`lazo` infinito,
cortalo con **Terminar** (`Shift+F5`). Además, hijitus corta solo un programa
que corre sin parar durante demasiado tiempo.

## Ejecutar paso a paso

**Depurar paso a paso** (menú **Ejecutar**) corre el programa de a una
instrucción. Es una prueba de escritorio hecha por la computadora:

- **Paso** (`F10`) ejecuta la instrucción resaltada y se detiene en la
  siguiente.
- El panel de **Variables** muestra el valor de cada variable en ese momento.
- Un **breakpoint** (`F9`, o un clic en el margen) detiene la ejecución en esa
  línea.
- **Continuar** (`F5`) sigue hasta el próximo breakpoint o hasta el final.

La instrucción que está por ejecutarse se resalta a la vez en el texto y en los
bloques.

## La terminal interactiva

Debajo de la salida hay una terminal con el indicador `>>>`. Ahí se puede
escribir una instrucción suelta y ver el resultado al instante, por ejemplo `7
// 2` o `type(3.0)`. Después de ejecutar un programa, la terminal conoce sus
variables, así que sirve para revisar cómo quedaron.

## Los ejercicios del curso

Los ejercicios están en el [banco de
enunciados](https://ingcom-unrn.github.io/enunciados-python/):

- En la página de cada ejercicio, **▶ Abrir en hijitus** lo abre con la consigna
  y el código inicial.
- En la página de una guía, **▶ Trabajar en hijitus** abre la guía completa, con
  la lista de ejercicios y su estado.
- **Probar casos** corre los casos de prueba del ejercicio y muestra la salida
  esperada al lado de la tuya.

## Dónde queda guardado tu trabajo

Hijitus guarda el código solo, a los pocos segundos de cada cambio, **en el
navegador que estás usando**. Si cambiás de computadora o de navegador, o borrás
los datos de navegación, no lo vas a encontrar. Para llevártelo, descargá el
archivo (`Ctrl+S`) o el proyecto completo como `.zip`, desde el menú
**Archivo**.

## Atajos de teclado

| Tecla | Acción |
| :-- | :-- |
| `F5` | Ejecutar, o continuar en una pausa |
| `Shift+F5` | Terminar la ejecución |
| `F10` | Paso |
| `F11` | Entrar en la función |
| `Shift+F11` | Salir de la función |
| `F9` | Poner o quitar un breakpoint |
| `Ctrl+S` | Descargar el archivo activo |

La lista completa está en **Ayuda › Atajos de teclado**.
