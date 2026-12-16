# Apunte de Ingreso - Ingeniería en Computación

Bienvenidos a este apunte creado para el Curso de Ingreso a la carrera de Ingeniería en Computación. Este material introduce la programación desde cero utilizando Python como lenguaje de enseñanza.

## Contenido del material (y curso)

### [Capítulo 0: Primeros Pasos](apunte/0_primeros_pasos.md)

Pensar antes de programar, todavía sin Python.

- Qué es un algoritmo y el método de Pólya para encarar un problema, con las 5 preguntas.
- Diagramas de flujo y su traducción a bloques, como los de hijitus.
- Pseudocódigo y pruebas de escritorio.
- Los patrones que vuelven en todo el curso: acumulador, contador, máximo, bandera y validación de entrada.

### [Capítulo 1: Fundamentos de Python](apunte/1_fundamentos.md)

- El primer programa en hijitus: dónde se escribe, cómo se ejecuta línea por línea y cómo se lee un mensaje de error.
- Variables, tipos de datos (`int`, `float`, `str`, `bool`) y conversiones.
- Operadores aritméticos, de comparación y lógicos.
- Entrada y salida con `input()` y `print()`.

### [Capítulo 2: Condicionales](apunte/2_condicionales.md)

- Decisiones con `if`, `elif` y `else`.
- Condiciones compuestas y anidadas.

### [Capítulo 3: Lazos](apunte/3_lazos.md)

- Lazos `while` y `for`, con los patrones del capítulo 0 escritos en Python.
- Banderas, `break`, `continue` y lazos anidados.

### [Capítulo 4: Listas, Cadenas y Sets](apunte/4_estructuras.md)

- Listas: crear, acceder por índice, cortar, modificar, métodos y recorridos.
- Referencias y copias, con diagramas de memoria.
- Cadenas como secuencias: lo que comparten con las listas, por qué no se modifican y sus métodos más usados.
- Sets: elementos únicos y operaciones de conjuntos.

Los diccionarios están en el Apéndice C; las tuplas y la referencia completa de métodos, en el Apéndice F.

### [Capítulo 5: Funciones](apunte/5_funciones.md)

- Definir y llamar funciones, parámetros y argumentos.
- Devolver valores con `return`, y la diferencia con `print()`.
- Variables locales y constantes, parámetros por defecto y docstrings.
- Descomposición funcional: dividir un problema en funciones.

Los temas avanzados (recursión, funciones como objetos) quedan en desplegables «Para profundizar», y los casos de estudio de descomposición, en el Apéndice E.

### [Capítulo 6: Resolver Problemas](apunte/6_como_pensar.md)

El capítulo de integración: dos problemas completos resueltos con las cuatro etapas de Pólya, usando sólo lo visto en los capítulos anteriores, y estrategias para cuando no sale.

Cada capítulo tiene ejercicios para practicar al final de cada sección, con la solución en un desplegable.

## Ejercicios

Siendo que la programación se aprende y desarrolla practicando, hemos creado un repositorio muy amplio de ejercicios. Pueden acceder al [Gimnasio](https://ingcom-unrn.github.io/enunciados-python/) para ver con qué pueden desarrollar sus habilidades de programación.

## Material Adicional

Estos apéndices complementan el material principal del curso con profundizaciones y herramientas prácticas. Aunque no son estrictamente necesarios para aprobar, proporcionan conocimientos valiosos que mejorarán significativamente la calidad del código y la comprensión de buenas prácticas profesionales.

### Herramientas

#### [Apéndice A: Hijitus](extras/A_hijitus.md)

Guía de hijitus, el entorno del curso para escribir, ejecutar y depurar Python en el navegador, sin instalar nada. Explica cómo ejecutar el primer programa, cómo se relacionan el código y los bloques, cómo leer los errores, cómo ejecutar paso a paso y cómo abrir los ejercicios del banco. Conviene leerlo antes del Capítulo 1.

### Para profundizar

#### [Apéndice B: F-Strings](extras/B_fstrings.md)

Guía completa sobre f-strings (formatted string literals), la forma moderna y elegante de trabajar con texto en Python desde la versión 3.6. Cubre desde sintaxis básica hasta formateo avanzado de números, alineación de texto y expresiones complejas dentro de cadenas. Este apéndice enseña a crear mensajes claros y bien formateados, reemplazando técnicas antiguas de concatenación y `.format()` con una sintaxis más legible y eficiente.

#### [Apéndice C: Diccionarios](extras/C_diccionarios.md)

Introducción paso a paso a los diccionarios, para guardar datos que se buscan por un nombre en lugar de por posición: crearlos, consultar, modificar y recorrer, los patrones de contador y acumulador por clave, y los errores más comunes. Incluye ejercicios con solución. Conviene leerlo después del Capítulo 4.

#### [Apéndice D: Excepciones](extras/D_excepciones.md)

Introducción al manejo profesional de errores en Python mediante excepciones. Explica cómo anticipar, capturar y gestionar errores de forma controlada usando bloques `try-except-finally`, mejorando la robustez y confiabilidad de los programas. Aunque no es fundamental para aprobar el curso de ingreso, dominar excepciones permite crear código más resiliente que maneja situaciones inesperadas sin fallar abruptamente.

#### [Apéndice E: Descomposición en Profundidad](extras/E_descomposicion.md)

Continuación de la descomposición funcional del Capítulo 5 con programas más grandes: los niveles de descomposición, dos casos de estudio completos (un validador de contraseñas y una calculadora de IMC) y ejercicios. Usa herramientas de los apéndices B, C, D y F.

### Referencia

#### [Apéndice F: Referencia de Tipos de Datos](extras/F_referencia.md)

Referencia completa de los métodos más importantes para los cinco tipos de datos fundamentales en Python: strings (`str`), listas (`list`), diccionarios (`dict`), conjuntos (`set`) y tuplas (`tuple`). Funciona como manual de consulta rápida para operaciones comunes, explicando características como mutabilidad, métodos disponibles y casos de uso típicos. Esencial para escribir código idiomático aprovechando las herramientas integradas del lenguaje.

#### [Apéndice G: Cuestiones de Estilo](extras/G_estilo.md)

Recopilación exhaustiva de reglas de estilo basadas en PEP 8 y buenas prácticas de la comunidad Python. Establece convenciones para nomenclatura, espaciado, estructura de código y documentación que hacen el código más legible y mantenible. Cada regla está numerada (con un número como 0x0000h) para facilitar el feedback y las preguntas. Aunque no se evalúan explícitamente en el exámen, aplicar estas reglas mejora significativamente la calidad profesional del código.

### El curso

#### [Apéndice H: Rúbrica de Evaluación](extras/H_rubrica.md)

Sistema detallado de evaluación por niveles (0 a 10) para entregas de código práctico. Define criterios transparentes que balancean corrección funcional (40%), legibilidad (30%), diseño (20%) y apropiación de herramientas (10%). Incluye ejemplos concretos de código para cada nivel, penalizaciones por uso de características avanzadas no enseñadas y checklist de autoevaluación. Fundamental para entender qué se espera en cada entrega y cómo mejorar sistemáticamente.

#### [Apéndice Z: Uso Responsable de la IA](extras/Z_ia.md)

Guía sobre el uso ético y efectivo de la Inteligencia Artificial en el aprendizaje de la programación. Explica cómo utilizar asistentes de código como herramientas de potenciación y no como reemplazos del pensamiento crítico. Incluye estrategias de prompting, advertencias sobre alucinaciones y consejos para mantener la integridad académica.

## ¿Cómo instalo Python?

Para el curso de ingreso no es necesario instalar nada: [hijitus](https://ingcom-unrn.github.io/hijitus/), el entorno del curso, tiene todo listo para programar desde el navegador. La guía de uso está en el [Apéndice A: Hijitus](extras/A_hijitus.md).

Funciona en cualquier dispositivo con un navegador moderno, incluyendo teléfonos y tablets, aunque es muy recomendable contar con un teclado físico, ya que es necesario escribir mucho código.

## Sobre Asistentes de Código e IA Generativa

Estamos ante un cambio de paradigma en el desarrollo de software. No obstante, al igual que una calculadora no sustituye la comprensión aritmética, un LLM no reemplaza la lógica algorítmica. Deben dominar la programación para instruir a la IA con precisión técnica y evaluar críticamente el output recibido.

Una advertencia: el “copy-paste” indiscriminado de consignas genera una ilusión de competencia. Si la IA resuelve el problema por ustedes sin su supervisión activa, quien practica es el modelo, mientras que su capacidad de resolución de problemas se atrofia.

Para profundizar en este tema, consulten el [Apéndice Z: Uso Responsable de la IA](extras/Z_ia.md).

## ¿Necesitás Ayuda?

¡No te quedes con dudas! Programar es un desafío y preguntar es parte indispensable del aprendizaje.

### Canales de Consulta
- **En las Clases:** Preguntá directamente a docentes y ayudantes.
- **Grupos de WhatsApp:** Consultas rápidas.

### ¿Cómo Hacer una Buena Pregunta?
1. **Describí el problema:** ¿Qué intentás hacer?
2. **Mostrá tu código:** Compartí el fragmento relevante.
3. **Explicá el error:** ¿Qué mensaje aparece? Copialo.
4. **Contá qué intentaste:** Qué soluciones probaste.

**¡Preguntar bien es una habilidad profesional para desarrollar!** ¡Y todas las preguntas son válidas!

## Consejos de Estudio

- Escribir código **todos los días** (aunque sea un ratito).
- Cometer errores y **aprender de ellos**.
- Repetir conceptos difíciles.
- Explicar lo aprendido a alguien más.
- Crear proyectos pequeños propios.
- Tomar notas con tus propias palabras.
- Planificar antes de programar.

- ***NO*** Leer sin ejecutar código.
- ***NO*** Saltar capítulos o secciones.
- ***NO*** Copiar código sin entenderlo.
- ***NO*** Ir muy rápido sin practicar.
- ***NO*** Frustrarse con los errores (son normales).

## ¡Éxitos!

**Recordá que:**

*“El código no se aprende leyendo, se aprende escribiendo”*

**La práctica constante es la clave del éxito**

**Estamos acá para ayudarte**
