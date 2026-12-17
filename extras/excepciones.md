---
title: Manejo de Excepciones
short_title: Excepciones
subtitle: Aprende a manejar errores como un profesional
---

Este tema no es fundamental para aprobar el curso de ingreso, está para
ayudarlos a lograr el mejor código.

(excepciones-capitulo)=
# Manejo de Excepciones

::::{grid} 1 1 2 2

:::{grid-item-card} ¿Qué aprenderás?

Dominarás el arte de manejar errores en Python para crear programas robustos y
confiables.

:::
<!-- {grid-item-card} ¿Qué aprenderás? -->

:::{grid-item-card} Tiempo estimado

60-90 minutos de lectura y práctica.

:::
<!-- {grid-item-card} Tiempo estimado -->

::::
<!-- {grid} 1 1 2 2 -->

## Introducción: Los errores son parte del juego

::::{margin}

:::{tip}

Los errores no son tus enemigos, ¡son oportunidades para hacer tu código más
robusto!

:::
<!-- {tip} -->

::::
<!-- {margin} -->

Imaginá que estás construyendo un puente. ¿Qué pasa si viene un terremoto? ¿Una
inundación? ¿Mucho tráfico? Un buen ingeniero no solo construye el puente, sino
que también planifica qué hacer cuando las cosas salen mal.

En programación es igual. Tu código puede enfrentar:
- Usuarios que ingresan datos incorrectos.
- Archivos que no existen.
- Conexiones de red que fallan.
- Memoria que se agota.

Las **excepciones** son la forma de Python de decir: ”¡¡Che!, algo salió mal!”.
Y con `try-except` podemos decir: “No te preocupes, yo me encargo”.

::::{grid} 1 1 2 2

:::{grid-item-card} Sin manejo de excepciones

% hijitus: entrada 20
``` python
edad = int(input("Edad: "))
# Usuario escribe "abc"
# ¡Boom! Programa sale directamente.
```
<!-- python -->
**Resultado:** Programa terminado abruptamente.

:::
<!-- {grid-item-card} Sin manejo de excepciones -->

:::{grid-item-card} ✓ Con manejo de excepciones

% hijitus: entrada 20
```{code-block} python
:linenos:
try:
    edad = int(input("Edad: "))
except ValueError:
    print("Eso no es un número")
    edad = 0
#  ¡Programa sigue funcionando!

```
<!-- {code-block} python -->
**Resultado:** Usuario puede reintentar.

:::
<!-- {grid-item-card} ✓ Con manejo de excepciones -->

::::
<!-- {grid} 1 1 2 2 -->

---

(que-son-excepciones)=
## ¿Qué es una Excepción?

:::{figure} ./excepciones/try_except_flujo.svg
:name: fig-flujo-excepciones
:align: center
:width: 90%

Flujo de ejecución cuando usamos try-except

:::
<!-- {figure} ./excepciones/try_except_flujo.svg -->

### Analogía: Alarma de Seguridad

**Excepción = Alarma de seguridad**

Imaginá que tu casa tiene una alarma de seguridad:
1. **Try** = Intentar hacer algo (entrar a casa).
2. **Excepción** = Alarma que se dispara si algo sale mal.
3. **Except** = Protocolo de qué hacer si suena la alarma.

```{code-block} python
:linenos:
# Veamos una excepción en acción
def dividir_pizza(porciones, personas):
    """Divide la pizza entre personas"""
    return porciones / personas

# ¡Ups! No hay personas
# resultado = dividir_pizza(8, 0)  # Esto lanzaría ZeroDivisionError

```
<!-- {code-block} python -->

:::{error}

ZeroDivisionError: division by zero

¡Python nos está diciendo que algo imposible pasó!

:::
<!-- {error} -->

### Excepciones versus Errores de Sintaxis

::::{tab-set}

:::{tab-item} Error de Sintaxis

% hijitus: no
``` python
# ✗ Python ni siquiera puede leer esto
if x = 5:  # SyntaxError
    print(x)
```
<!-- python -->
Es como escribir una oración con palabras incorrectas.
Python dice: “No entiendo lo que escribiste”.

:::
<!-- {tab-item} Error de Sintaxis -->

:::{tab-item} Excepción

``` python
# ✓ Python entiende el código...
x = 5
y = 0
# resultado = x / y  # ZeroDivisionError
# ...pero la operación es imposible
```
<!-- python -->
Es como pedir una receta válida pero con ingredientes imposibles.
Python dice: “Entiendo, pero no puedo hacer eso”.

:::
<!-- {tab-item} Excepción -->

::::
<!-- {tab-set} -->

:::{note} Diferencia clave

- **Error de sintaxis**: Python no puede ni empezar.
- **Excepción**: Python intenta, pero algo sale mal durante la ejecución.

:::
<!-- {note} Diferencia clave -->

### Anatomía de una Excepción (el Traceback)

Cuando ocurre una {term}`excepción`, Python nos da un **traceback** (rastreo).
Es como una pista de cómo llegamos al error:

```{code-block} python
:linenos:
def hacer_cafe():
    return moler_granos()

def moler_granos():
    return usar_molino(0)

def usar_molino(velocidad):
    return 100 / velocidad  # 

# Intentemos hacer café (descomentar para ver el error)
# hacer_cafe()

```
<!-- {code-block} python -->

::::{dropdown} Ver el Traceback completo

```
Traceback (most recent call last):          ← Empieza aquí
  File "cafe.py", line 10, in <module>      
    hacer_cafe()                            ← 1° llamada
  File "cafe.py", line 2, in hacer_cafe    
    return moler_granos()                   ← 2° llamada  
  File "cafe.py", line 5, in moler_granos  
    return usar_molino(0)                   ← 3° llamada
  File "cafe.py", line 8, in usar_molino   
    return 100 / velocidad                  ← ¡AQUÍ está el problema!
ZeroDivisionError: division by zero         ← Tipo de error + mensaje
```

**¿Cómo leerlo?**
1. Lee de **abajo hacia arriba** para encontrar el error.
2. La última línea dice **qué** pasó.
3. Las líneas superiores dicen **dónde** pasó.

::::
<!-- {dropdown} Ver el Traceback completo -->

---

(tipos-excepciones)=
## Tipos Comunes de Excepciones

Python tiene una familia de excepciones. Conocerlas es como conocer las señales
de tránsito.

:::{figure} ./excepciones/jerarquia_excepciones.svg
:name: fig-jerarquia-excepciones
:align: center
:width: 95%

Jerarquía de excepciones en Python

:::
<!-- {figure} ./excepciones/jerarquia_excepciones.svg -->

### Las “Top 10” Excepciones

::::{tab-set}

:::{tab-item} `ValueError`

**Problema:** El valor es del tipo correcto, pero no tiene sentido.

% hijitus: no
``` python
# Ejemplos de ValueError
numero = int("abc")  # ✗ "abc" no es un número
edad = int("25.5")   # ✗ tiene punto decimal
```
<!-- python -->

**Analogía:** Es como pedirle a alguien un número entre `1` y `10`, y te dicen
`"banana"`.

:::
<!-- {tab-item} `ValueError` -->

:::{tab-item} `TypeError`

**Problema:** Usaste el {term}`tipo de dato` equivocado.

% hijitus: no
``` python
# Ejemplos de TypeError
resultado = "5" + 3        # ✗ texto + número
longitud = len(42)         # ✗ los números no tienen longitud
lista[1.5]                 # ✗ índice debe ser entero
```
<!-- python -->

**Analogía:** Es como intentar usar un destornillador para clavar un clavo.

:::
<!-- {tab-item} `TypeError` -->

:::{tab-item} `KeyError`

**Problema:** Buscaste una clave que no existe en un diccionario.

% hijitus: no
``` python
persona = {"nombre": "Ana", "edad": 20}
ciudad = persona["ciudad"]  # ✗ no existe "ciudad"
```
<!-- python -->

**Analogía:** Buscás la llave de un cuarto que no existe en tu casa.

:::
<!-- {tab-item} `KeyError` -->

:::{tab-item} `IndexError`

**Problema:** Intentaste acceder a una posición que no existe en una lista.

% hijitus: no
``` python
frutas = ["manzana", "banana", "naranja"]
fruta = frutas[10]  # ✗ solo hay 3 elementos (0, 1, 2)
```
<!-- python -->

**Analogía:** Intentás ir al piso 20 de un edificio de 5 pisos.

:::
<!-- {tab-item} `IndexError` -->

:::{tab-item} `FileNotFoundError`

**Problema:** El archivo que buscás no existe.

% hijitus: no
``` python
archivo = open("datos_secretos.txt")  # ✗ archivo no existe
```
<!-- python -->

**Analogía:** Buscás un libro en la biblioteca que nunca fue comprado.

:::
<!-- {tab-item} `FileNotFoundError` -->

:::{tab-item} `ZeroDivisionError`

**Problema:** Intentaste dividir por cero (¡matemáticamente imposible!).

% hijitus: no
``` python
resultado = 10 / 0   # ✗ división por cero
resto = 10 % 0       # ✗ módulo por cero
```
<!-- python -->

**Analogía:** Intentás repartir `10` pizzas entre `0` personas.

:::
<!-- {tab-item} `ZeroDivisionError` -->

:::{tab-item} `AttributeError`

**Problema:** El objeto no tiene ese atributo o método.

% hijitus: no
``` python
texto = "hola"
texto.append("!")  # ✗ strings no tienen .append()

numero = 42
numero.upper()     # ✗ números no tienen .upper()
```
<!-- python -->

**Analogía:** Le pedís a un gato que ladre.

:::
<!-- {tab-item} `AttributeError` -->

:::{tab-item} `ImportError`

**Problema:** No se puede importar el módulo.

% hijitus: no
``` python
import modulo_magico  # ✗ ese módulo no existe
from math import funcion_secreta  # ✗ no está en math
```
<!-- python -->

**Analogía:** Intentás usar una herramienta que no está en tu caja.

:::
<!-- {tab-item} `ImportError` -->

::::
<!-- {tab-set} -->

### La Familia de Excepciones

Las excepciones están organizadas en una jerarquía (familia):

:::{dibu}
:label: fig-familia-excepciones
:caption: Jerarquía simplificada de excepciones estándar de Python.
:align: center
type: tree
root:
  value: "BaseException"
  children:
    - value: "SystemExit"
    - value: "KeyboardInterrupt"
    - value: "Exception"
      children:
        - value: "ValueError"
        - value: "TypeError"
        - value: "LookupError"
          children:
            - value: "KeyError"
            - value: "IndexError"
        - value: "ArithmeticError"
          children:
            - value: "ZeroDivisionError"

:::
<!-- {dibu} -->

:::{tip}

¿Por qué importa la jerarquía? Porque podés capturar "familias" completas:
- `except LookupError` captura `IndexError` y `KeyError`.
- `except ArithmeticError` captura `ZeroDivisionError`, `OverflowError`, etc.

:::
<!-- {tip} -->

---

(try-except)=
## Try-Except: Tu Escudo Protector

`try-except` es como un paracaídas: esperás no necesitarlo, pero te salva cuando
las cosas salen mal.

### Sintaxis Básica

```{code-block} python
:linenos:
try:
    # Código que PUEDE fallar (zona de riesgo)
    numero = int(input("Número: "))
    resultado = 10 / numero
except:
    # Código que se ejecuta SI falla
    print("¡Algo salió mal!")

```
<!-- {code-block} python -->

::::{warning} ¡No captures TODO!

Usar `except` sin especificar el tipo es como poner una red para capturar
cualquier cosa:

% hijitus: no
```{code-block} python
:linenos:
# ✗ MAL: Oculta todos los errores
try:
    codigo_peligroso()
except:
    pass  # ¿Qué pasó? ¡No sabemos!

# ✓ BIEN: Específico y claro
try:
    codigo_peligroso()
except ValueError:
    print("Error de valor específico")

```
<!-- {code-block} python -->

::::
<!-- {warning} ¡No captures TODO! -->

### Capturar Excepciones Específicas

:::::{tab-set}

::::{tab-item} Un tipo de error

```{code-block} python
:linenos:
try:
    # Simulamos input para el ejemplo
    entrada = "veinte" # entrada = input("¿Cuántos años tienes? ")
    edad = int(entrada)
    print(f"En 10 años tendrás {edad + 10}")
except ValueError:
    print("✗ Eso no parece un número")
    print("Intenta escribir solo dígitos: 25")

```
<!-- {code-block} python -->

**¿Cuándo se ejecuta `except`?**
- ✓ Si el usuario escribe “veinte” → `ValueError`.
- ✗ Si el usuario escribe “20” → No hay error, salta el except.

::::
<!-- {tab-item} Un tipo de error -->

::::{tab-item} Múltiples errores (separados)

```{code-block} python
:linenos:
try:
    # Simulamos input
    entrada = "0" # entrada = input("Número: ")
    numero = int(entrada)
    resultado = 10 / numero
except ValueError:
    print("✗ Número inválido")
except ZeroDivisionError:
    print("✗ No podés dividir por cero")

```
<!-- {code-block} python -->

Python prueba cada `except` en orden hasta encontrar el correcto.

::::
<!-- {tab-item} Múltiples errores (separados) -->

::::{tab-item} Múltiples errores (agrupados)

```{code-block} python
:linenos:
try:
    entrada = "abc"
    numero = int(entrada)
    resultado = 10 / numero
except (ValueError, ZeroDivisionError) as error:
    print(f"✗ Error en el cálculo: {error}")

```
<!-- {code-block} python -->

Útil cuando querés manejar varios errores de la misma forma.

::::
<!-- {tab-item} Múltiples errores (agrupados) -->

:::::
<!-- {tab-set} -->

### Capturar el Objeto Excepción

Podés “atrapar” la excepción en una variable para obtener más información:

```{code-block} python
:linenos:
try:
    numero = int("abc")
except ValueError as error:
    print(f" Mensaje del error: {error}")
    print(f" Tipo de error: {type(error)}")
    print(f" Argumentos: {error.args}")

```
<!-- {code-block} python -->

::::{dropdown} Ver ejemplo de salida

Si el usuario escribe "abc":
```
 Mensaje del error: invalid literal for int() with base 10: 'abc'
 Tipo de error: <class 'ValueError'>
 Argumentos: ("invalid literal for int() with base 10: 'abc'",)
```

::::
<!-- {dropdown} Ver ejemplo de salida -->

### Ejemplo Práctico: Calculadora Robusta

```{code-block} python
:linenos:
def calculadora_segura():
    """Una calculadora que no se rompe nunca."""
    print(" Calculadora Super Segura")
    print("=" * 30)
    
    while True:
        try:
            entrada1 = input("\n1° número (o 'salir'): ")
            if entrada1.lower() == 'salir':
                break
                
            num1 = float(entrada1)
            num2 = float(input("2° número: "))
            
            # Solicitar operación
            op = input("Operación (+, -, *, /): ")
            
            # Calcular
            if op == '+':
                resultado = num1 + num2
            elif op == '-':
                resultado = num1 - num2
            elif op == '*':
                resultado = num1 * num2
            elif op == '/':
                resultado = num1 / num2
            else:
                print("✗ Operación no válida")
                continue
            
            # Mostrar resultado
            print(f"✓ Resultado: {num1} {op} {num2} = {resultado}")
            
        except ValueError:
            # Usuario escribió texto en vez de número
            print("✗ Por favor ingresá números válidos")
            
        except ZeroDivisionError:
            # Intentó dividir por cero
            print("✗ ¡No podés dividir por cero!")
            print("En matemáticas, esto es indefinido")
            
        except KeyboardInterrupt:
            # Usuario presionó Ctrl+C
            print("\n¡Hasta luego!")
            break

# Para probarla, descomentá la siguiente línea:
# calculadora_segura()

```
<!-- {code-block} python -->

---

(try-except-else-finally)=
## Try-Except-Else-Finally: El Combo Completo

Python ofrece 4 cláusulas para control total. Es como tener un plan A, B, C y D:

### Las 4 Cláusulas

::::{grid} 1 1 2 2

:::{grid-item-card} try

**Siempre se ejecuta primero**

Intenta ejecutar código que puede fallar.

:::
<!-- {grid-item-card} try -->

:::{grid-item-card} except

**Solo si hay error**

Maneja el error específico.

:::
<!-- {grid-item-card} except -->

:::{grid-item-card} else

**Solo si NO hay error**

Código para cuando todo salió bien.

:::
<!-- {grid-item-card} else -->

:::{grid-item-card} finally

**SIEMPRE se ejecuta**

Limpieza, cerrar archivos, etc.

:::
<!-- {grid-item-card} finally -->

::::
<!-- {grid} 1 1 2 2 -->

### Seguir el recorrido de una conversión

```{code-block} python
:linenos:
texto = "42"

try:
    numero = int(texto)
except ValueError:
    print("Entrada inválida")
else:
    print(numero)
finally:
    print("Intento registrado")

```
<!-- {code-block} python -->

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}
:label: fig-try-except-else-finally
:caption: Con `"42"`, se ejecuta `else`. Con `"hola"`, la conversión lanza `ValueError` y se ejecuta `except`. Con `None`, la conversión lanza `TypeError`. Python ejecuta `finally` y después propaga ese error.
:alt: La conversión exitosa pasa por else. ValueError va a except. Una excepción de otro tipo va a finally y se propaga. Los tres caminos pasan por finally.
:align: center
type: flowchart
steps:
  - try:
      - step: 'numero = int(texto)'
    except:
      - matches: ValueError
        do:
          - io: 'print("Entrada inválida")'
    else:
      - io: 'print(numero)'
    finally:
      - io: 'print("Intento registrado")'
    propagate: true

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}

type: flowchart
steps:
  - try:
      - step: 'numero = int(texto)'
    except:
      - matches: ValueError
        do:
          - io: 'print("Entrada inválida")'
    else:
      - io: 'print(numero)'
    finally:
      - io: 'print("Intento registrado")'
    propagate: true
style: blockly

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->
<!-- {dibu} fig-try-except-else-finally -->

### Ejemplo Completo

```{code-block} python
:linenos:
def procesar_archivo(nombre):
    """Procesa un archivo con manejo completo de errores."""
    print(f"Procesando: {nombre}")
    print("-" * 40)
    
    archivo = None  # Importante inicializar
    
    try:
        print("1. Intentando abrir archivo...")
        archivo = open(nombre, 'r')
        
        print("2. Leyendo contenido...")
        contenido = archivo.read()
        
        print("3. Procesando datos...")
        lineas = contenido.split('\n')
        
    except FileNotFoundError:
        print("✗ ERROR: El archivo no existe")
        return None
        
    except PermissionError:
        print("✗ ERROR: Sin permisos para leer")
        return None
        
    else:
        # Solo se ejecuta si TODO salió bien
        print(f"✓ ÉXITO: {len(lineas)} líneas procesadas")
        return lineas
        
    finally:
        # SIEMPRE se ejecuta (haya error o no)
        if archivo:
            archivo.close()
            print("Archivo cerrado correctamente")
        print("4. Limpieza completada")

# Prueba (fallará si no existe el archivo, pero controladamente)
resultado = procesar_archivo("datos_inexistentes.txt")

```
<!-- {code-block} python -->

::::{dropdown} Ver flujo de ejecución

**Caso 1: Archivo existe y todo sale bien**
```
1. Intentando abrir archivo...
2. Leyendo contenido...
3. Procesando datos...
✓ ÉXITO: 10 líneas procesadas
Archivo cerrado correctamente
4. Limpieza completada
```

**Caso 2: Archivo no existe**
```
1. Intentando abrir archivo...
✗ ERROR: El archivo no existe
4. Limpieza completada
```

Nota: `finally` siempre se ejecuta.

::::
<!-- {dropdown} Ver flujo de ejecución -->

Así se recorre `procesar_archivo` en cada caso: si la apertura falla, el control
va al `except` correspondiente; si todo sale bien, pasa por `else`; y el
`finally` se ejecuta en todos los caminos.

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}
:label: fig-procesar-archivo
:caption: Recorrido de procesar_archivo. Un error de apertura va a su except y devuelve None. Si no hay error, pasa por else. El finally corre siempre.
:align: center
type: flowchart
start: "procesar_archivo(nombre)"
steps:
  - try:
      - "archivo = open(nombre)"
      - "contenido = archivo.read()"
      - "lineas = líneas de contenido"
    except:
      - matches: FileNotFoundError
        do:
          - {io: 'print("ERROR: El archivo no existe")'}
          - "devolver None"
      - matches: PermissionError
        do:
          - {io: 'print("ERROR: Sin permisos para leer")'}
          - "devolver None"
    else:
      - {io: 'print(f"ÉXITO: {len(lineas)} líneas procesadas")'}
      - "devolver lineas"
    finally:
      - "si archivo: archivo.close()"
      - {io: 'print("Limpieza completada")'}
    propagate: true

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}

type: flowchart
start: "procesar_archivo(nombre)"
steps:
  - try:
      - "archivo = open(nombre)"
      - "contenido = archivo.read()"
      - "lineas = líneas de contenido"
    except:
      - matches: FileNotFoundError
        do:
          - {io: 'print("ERROR: El archivo no existe")'}
          - "devolver None"
      - matches: PermissionError
        do:
          - {io: 'print("ERROR: Sin permisos para leer")'}
          - "devolver None"
    else:
      - {io: 'print(f"ÉXITO: {len(lineas)} líneas procesadas")'}
      - "devolver lineas"
    finally:
      - "si archivo: archivo.close()"
      - {io: 'print("Limpieza completada")'}
    propagate: true
style: blockly

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

### ¿Cuándo usar cada uno?

:::{list-table}
:header-rows: 1

* - Cláusula
  - ¿Cuándo?
  - Ejemplo de uso
* - `try`
  - Siempre (es obligatorio)
  - Código que puede fallar
* - `except`
  - Cuando esperás errores
  - Validar entrada de usuario
* - `else`
  - Código que solo corre si todo salió bien
  - Guardar resultados exitosos
* - `finally`
  - Limpieza que DEBE ocurrir siempre
  - Cerrar archivos, conexiones

:::
<!-- {list-table} -->

---

(raise-excepciones)=
## Raise: Lanzar Tus Propias Excepciones

A veces VOS querés lanzar una excepción. Es como decir: ”¡Alto! Esto no debería
pasar”.

:::{figure} ./excepciones/raise_excepcion.svg
:name: fig-raise-excepcion
:align: center
:width: 90%

Cómo funciona raise para validar datos

:::
<!-- {figure} ./excepciones/raise_excepcion.svg -->

### ¿Por qué lanzar excepciones?

**Analogía:** Eres un guardia de seguridad. Si alguien intenta entrar sin
credenciales, ¡activás la alarma!

```{code-block} python
:linenos:
def validar_edad(edad):
    """Valida que la edad sea razonable."""
    if edad < 0:
        raise ValueError("La edad no puede ser negativa")
    if edad > 150:
        raise ValueError("Edad demasiado alta")
    if not isinstance(edad, int):
        raise TypeError("La edad debe ser un número entero")
    
    return edad

# Uso
try:
    edad = validar_edad(-5)
except ValueError as e:
    print(f"✗ Error de validación: {e}")

```
<!-- {code-block} python -->

:::{dibu}
:label: fig-propagacion-raise
:caption: `validar_edad(-5)` lanza `ValueError`; la excepción sube por la pila hasta el `except ValueError` del módulo principal.
:align: center
type: exception_flow
exception: "ValueError"
frames:
  - {name: "<módulo>", catches: "ValueError"}
  - {name: "validar_edad(-5)", raises: "ValueError"}

:::
<!-- {dibu} -->

### Ejemplos Prácticos

:::::{tab-set}

::::{tab-item} Validar parámetros

```{code-block} python
:linenos:
def calcular_raiz_cuadrada(numero):
    """Calcula la raíz cuadrada."""
    if numero < 0:
        raise ValueError(
            f"No puedo calcular √{numero}. "
            "Los números negativos no tienen raíz real."
        )
    
    return numero ** 0.5

# Uso seguro
try:
    resultado = calcular_raiz_cuadrada(-25)
except ValueError as e:
    print(f"✗ {e}")
    print("Usá números positivos")

```
<!-- {code-block} python -->

::::
<!-- {tab-item} Validar parámetros -->

::::{tab-item} Validar precondiciones

```{code-block} python
:linenos:
def dividir_pizza(porciones, personas):
    """Divide pizza entre personas."""
    # Validar precondiciones
    if personas <= 0:
        raise ValueError("Debe haber al menos 1 persona")
    if porciones <= 0:
        raise ValueError("Debe haber al menos 1 porción")
    if personas > porciones:
        raise ValueError(
            f"No hay suficiente pizza: "
            f"{porciones} porciones para {personas} personas"
        )
    
    return porciones / personas

# Uso
try:
    por_persona = dividir_pizza(8, 0)
except ValueError as e:
    print(f"✗ {e}")

```
<!-- {code-block} python -->

::::
<!-- {tab-item} Validar precondiciones -->

::::{tab-item} Validar estado

```{code-block} python
:linenos:
class CuentaBancaria:
    def __init__(self, saldo_inicial):
        self.saldo = saldo_inicial
    
    def retirar(self, monto):
        """Retira dinero de la cuenta."""
        if monto <= 0:
            raise ValueError("El monto debe ser positivo")
        
        if monto > self.saldo:
            raise ValueError(
                f"Fondos insuficientes. "
                f"Saldo: ${self.saldo}, Intentó retirar: ${monto}"
            )
        
        self.saldo -= monto
        return self.saldo

# Uso
cuenta = CuentaBancaria(100)
try:
    cuenta.retirar(150)
except ValueError as e:
    print(f"✗ {e}")

```
<!-- {code-block} python -->

::::
<!-- {tab-item} Validar estado -->

:::::
<!-- {tab-set} -->

### Re-lanzar Excepciones

A veces querés capturar, hacer algo (como registrar el error), y luego
re-lanzar:

```{code-block} python
:linenos:
def procesar_datos(datos):
    try:
        # Procesar
        resultado = calcular(datos)
        return resultado
    except ValueError as e:
        # Registrar el error
        print(f"Error registrado: {e}")
        # Re-lanzar para que el llamador también lo maneje
        raise

```
<!-- {code-block} python -->

Para re-lanzar, el `except` registra el problema y después `raise`, sin
argumentos, pasa la misma excepción al llamador. El flujo queda así:

:::::{tab-set}

::::{tab-item} Diagrama de flujo
:sync: flujo
:::{dibu}
:label: fig-relanzar-excepcion
:caption: Re-lanzar una excepción. El except registra el error y el raise sin argumentos lo pasa al llamador.
:align: center
type: flowchart
start: "procesar_datos(datos)"
steps:
  - try:
      - "resultado = calcular(datos)"
      - "devolver resultado"
    except:
      - matches: ValueError
        do:
          - {io: 'print(f"Error registrado: {e}")'}
          - "raise: re-lanzar el error"

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Diagrama de flujo -->
::::{tab-item} Bloques
:sync: bloques
:::{dibu}

type: flowchart
start: "procesar_datos(datos)"
steps:
  - try:
      - "resultado = calcular(datos)"
      - "devolver resultado"
    except:
      - matches: ValueError
        do:
          - {io: 'print(f"Error registrado: {e}")'}
          - "raise: re-lanzar el error"
style: blockly

:::
<!-- {dibu} -->

::::
<!-- {tab-item} Bloques -->

:::::
<!-- {tab-set} -->

---

(excepciones-personalizadas)=
## Excepciones Personalizadas

Podés crear tus propias excepciones para situaciones específicas de tu programa.

### Creando Excepciones Personalizadas

```{code-block} python
:linenos:
# Excepción básica
class EdadInvalidaError(Exception):
    """Se lanza cuando la edad no es válida"""
    pass

# Excepción con información adicional
class SaldoInsuficienteError(Exception):
    """Se lanza cuando no hay suficiente saldo"""
    def __init__(self, saldo, monto_requerido):
        self.saldo = saldo
        self.monto_requerido = monto_requerido
        self.faltante = monto_requerido - saldo
        super().__init__(
            f"Saldo insuficiente: tenés ${saldo}, "
            f"necesitás ${monto_requerido} "
            f"(faltan ${self.faltante})"
        )

# Excepción con contexto
class ErrorDeValidacion(Exception):
    """Error genérico de validación"""
    def __init__(self, campo, valor, mensaje):
        self.campo = campo
        self.valor = valor
        super().__init__(f"{campo}: {mensaje} (valor: {valor})")

```
<!-- {code-block} python -->

### Ejemplo Completo: Sistema de Usuarios

```{code-block} python
:linenos:
# Definir excepciones personalizadas
class UsuarioError(Exception):
    """Clase base para errores de usuario"""
    pass

class NombreInvalidoError(UsuarioError):
    """Nombre de usuario inválido"""
    pass

class EdadInvalidaError(UsuarioError):
    """Edad inválida"""
    pass

# Clase Usuario con validación
class Usuario:
    def __init__(self, nombre, edad):
        self.nombre = self._validar_nombre(nombre)
        self.edad = self._validar_edad(edad)
    
    def _validar_nombre(self, nombre):
        if not nombre:
            raise NombreInvalidoError("El nombre no puede estar vacío")
        if len(nombre) < 2:
            raise NombreInvalidoError("El nombre debe tener al menos 2 caracteres")
        return nombre.title()
    
    def _validar_edad(self, edad):
        if not isinstance(edad, int):
            raise EdadInvalidaError("La edad debe ser un número entero")
        if edad < 0:
            raise EdadInvalidaError("La edad no puede ser negativa")
        return edad
    
    def __str__(self):
        return f"Usuario({self.nombre}, {self.edad})"

# Función para crear usuario con manejo de errores
def crear_usuario_seguro(nombre, edad):
    """Crea un usuario con manejo completo de errores."""
    try:
        usuario = Usuario(nombre, edad)
        print(f"✓ Usuario creado: {usuario}")
        return usuario
        
    except NombreInvalidoError as e:
        print(f"✗ Error en el nombre: {e}")
        
    except EdadInvalidaError as e:
        print(f"✗ Error en la edad: {e}")
        
    except UsuarioError as e:
        # Captura cualquier otro error de usuario
        print(f"✗ Error de usuario: {e}")
        
    return None

# Pruebas
print("Prueba 1: Datos válidos")
crear_usuario_seguro("Juan Pérez", 25)

print("\nPrueba 2: Nombre inválido")
crear_usuario_seguro("A", 25)

print("\nPrueba 3: Edad inválida")
crear_usuario_seguro("Juan Pérez", -5)

```
<!-- {code-block} python -->

### Jerarquía de Excepciones Personalizadas

```{code-block} python
:linenos:
# Crear una jerarquía de excepciones
class AppError(Exception):
    """Clase base para todas las excepciones de la app"""
    pass

class ErrorDeBaseDatos(AppError):
    """Errores relacionados con la base de datos"""
    pass

class ErrorDeConexion(ErrorDeBaseDatos):
    """No se puede conectar a la base de datos"""
    pass

class ErrorDeAutenticacion(AppError):
    """Errores de autenticación"""
    pass

# Ahora podés capturar por categorías
try:
    # código que puede fallar
    pass
except ErrorDeBaseDatos:
    # Captura TODOS los errores de BD
    print("Error en la base de datos")
except ErrorDeAutenticacion:
    # Captura TODOS los errores de autenticación
    print("Error de autenticación")
except AppError:
    # Captura cualquier error de la app
    print("Error general de la aplicación")

```
<!-- {code-block} python -->

---

(debugging)=
## Debugging: Encontrar y Arreglar Errores

El {term}`debugging` es el arte de encontrar por qué tu código no funciona.

### Técnicas de Debugging

::::{tab-set}

:::{tab-item} 1. Print Debugging

```{code-block} python
:linenos:
def calcular_promedio(numeros):
    print(f"Debug: numeros = {numeros}")
    
    total = sum(numeros)
    print(f"Debug: total = {total}")
    
    cantidad = len(numeros)
    print(f"Debug: cantidad = {cantidad}")
    
    promedio = total / cantidad
    print(f"Debug: promedio = {promedio}")
    
    return promedio

# Usar
calcular_promedio([10, 20, 30])

```
<!-- {code-block} python -->

**Ventajas:** Simple y rápido.
**Desventajas:** Hay que borrar los prints después.

:::
<!-- {tab-item} 1. Print Debugging -->

:::{tab-item} 2. Assertions

```{code-block} python
:linenos:
def calcular_factorial(n):
    # Validar precondiciones
    assert n >= 0, "n debe ser no negativo"
    assert isinstance(n, int), "n debe ser entero"
    
    if n == 0:
        return 1
    
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
        # Validar invariantes
        assert resultado > 0, "El resultado debe ser positivo"
    
    return resultado

# Usar
try:
    calcular_factorial(-5)
except AssertionError as e:
    print(f"✗ Assertion falló: {e}")

```
<!-- {code-block} python -->

**Ventajas:** Documenta suposiciones en el código.
**Desventajas:** Se desactivan con `python -O`.

:::
<!-- {tab-item} 2. Assertions -->

:::{tab-item} 3. Traceback

```{code-block} python
:linenos:
import traceback

def funcion_problematica():
    try:
        # Código que puede fallar (simulado)
        raise ValueError("Error simulado")
    except Exception as e:
        # Obtener el traceback completo
        tb_string = traceback.format_exc()
        
        print("=" * 50)
        print("ERROR DETALLADO:")
        print("=" * 50)
        print(tb_string)
        print("=" * 50)

```
<!-- {code-block} python -->

**Ventajas:** Información completa del error.
**Desventajas:** Puede ser verboso.

:::
<!-- {tab-item} 3. Traceback -->

::::
<!-- {tab-set} -->

### Estrategia de Debugging

:::{dibu}

type: flowchart
steps:
  - "Leer el traceback"
  - "Identificar la línea del error"
  - if: "¿Entendés el error?"
    then:
      - "Agregar prints"
    else:
      - "Buscar en Google"
      - "Agregar prints"
  - doWhile: "¿No se resolvió?"
    do:
      - "Ejecutar de nuevo"
      - "Simplificar el problema"
      - "Agregar prints"
  - "¡Listo!"

:::
<!-- {dibu} -->

---

(validacion-datos)=
## ✓ Validación de Datos

La validación es el arte de asegurarte de que los datos sean correctos ANTES de
usarlos.

### Principios de Validación

:::{tip}

**Nunca confíes en los datos de entrada**

- Los usuarios cometen errores.
- Las APIs pueden cambiar.
- Los archivos pueden corromperse.
- **Siempre validá** ✓.

:::
<!-- {tip} -->

### Validador Genérico

```{code-block} python
:linenos:
class Validador:
    """Clase helper para validaciones comunes."""
    
    @staticmethod
    def validar_entero(valor, nombre="valor", minimo=None, maximo=None):
        """Valida que sea un entero en rango."""
        if not isinstance(valor, int):
            raise TypeError(f"{nombre} debe ser entero, no {type(valor).__name__}")
        
        if minimo is not None and valor < minimo:
            raise ValueError(f"{nombre} debe ser >= {minimo}, es {valor}")
        
        if maximo is not None and valor > maximo:
            raise ValueError(f"{nombre} debe ser <= {maximo}, es {valor}")
        
        return valor
    
    @staticmethod
    def validar_texto(valor, nombre="texto", min_largo=None):
        """Valida que sea texto con largo apropiado."""
        if not isinstance(valor, str):
            raise TypeError(f"{nombre} debe ser texto")
        
        if min_largo is not None and len(valor) < min_largo:
            raise ValueError(f"{nombre} muy corto")
        
        return valor.strip()

# Ejemplos de uso
try:
    edad = Validador.validar_entero(150, "edad", minimo=0, maximo=120)
except ValueError as e:
    print(f"✗ {e}")

try:
    nombre = Validador.validar_texto("Ab", "nombre", min_largo=3)
except ValueError as e:
    print(f"✗ {e}")

```
<!-- {code-block} python -->

:::{note} Métodos Estáticos

Los métodos marcados con `@staticmethod` no necesitan una instancia de la clase
para ser usados (no usan `self`). Son como funciones normales agrupadas dentro
de una clase por organización.

:::
<!-- {note} Métodos Estáticos -->

---

(buenas-practicas-excepciones)=
## Buenas Prácticas

### Reglas de Oro

::::{grid} 1 1 2 2

:::{grid-item-card} 1. Específico, no genérico

% hijitus: no
```{code-block} python
:linenos:
# ✗ MAL
try:
    codigo()
except:
    pass

# ✓ BIEN
try:
    codigo()
except ValueError:
    manejar_error()

```
<!-- {code-block} python -->

:::
<!-- {grid-item-card} 1. Específico, no genérico -->

:::{grid-item-card} 2. No silencies errores

% hijitus: no
```{code-block} python
:linenos:
# ✗ MAL
except Exception:
    pass  # Oculta todo

# ✓ BIEN
except Exception as e:
    print(f"Error: {e}")
    raise  # Re-lanza si no podés manejarlo

```
<!-- {code-block} python -->

:::
<!-- {grid-item-card} 2. No silencies errores -->

:::{grid-item-card} 3. Capturá lo más específico primero

```{code-block} python
:linenos:
# ✓ BIEN: del más específico al más general
try:
    codigo()
except FileNotFoundError:
    ...
except OSError:
    ...
except Exception:
    ...

```
<!-- {code-block} python -->

:::
<!-- {grid-item-card} 3. Capturá lo más específico primero -->

:::{grid-item-card} 4. Usá context managers

% hijitus: no
``` python
# ✓ BIEN
with open("archivo.txt") as f:
    contenido = f.read()
# Se cierra automáticamente
```
<!-- python -->

:::
<!-- {grid-item-card} 4. Usá context managers -->

:::{grid-item-card} 5. Documentá excepciones

```{code-block} python
:linenos:
def dividir(a, b):
    """Divide a entre b.
    
    Raises:
        ZeroDivisionError: Si b es 0.
        TypeError: Si a o b no son números.
    """
    return a / b

```
<!-- {code-block} python -->

:::
<!-- {grid-item-card} 5. Documentá excepciones -->

:::{grid-item-card} 6. Validá temprano

``` python
# ✓ BIEN: Valida al inicio
def procesar(datos):
    if not datos:
        raise ValueError("datos no puede estar vacío")
    # ... resto del código
```
<!-- python -->

:::
<!-- {grid-item-card} 6. Validá temprano -->

::::
<!-- {grid} 1 1 2 2 -->

---

(lbyl-vs-eafp)=
## Filosofías: LBYL vs EAFP

En Python existen dos filosofías principales para manejar errores:

### 1. LBYL (Look Before You Leap)
**“Mira antes de saltar”**. Verificás las condiciones antes de realizar la
acción.

% hijitus: no
``` python
if "clave" in diccionario:
    valor = diccionario["clave"]
else:
    valor = None
```
<!-- python -->

### 2. EAFP (Easier to Ask Forgiveness than Permission)
**“Es más fácil pedir perdón que permiso”**. Intentás la acción y manejás el
error si ocurre. Es el **estilo Pythonic**.

% hijitus: no
``` python
try:
    valor = diccionario["clave"]
except KeyError:
    valor = None
```
<!-- python -->

---

## Resumen del Capítulo

::::{grid} 1

:::{grid-item-card} Conceptos Clave

- Las **excepciones** son eventos que interrumpen el flujo normal.
- `try-except` permite capturar y manejar errores.
- `else` ejecuta si NO hay error, `finally` SIEMPRE.
- `raise` permite lanzar tus propias excepciones.
- Las **excepciones personalizadas** ayudan a organizar errores.
- Los **context managers** (`with`) garantizan limpieza de recursos.

:::
<!-- {grid-item-card} Conceptos Clave -->

:::{grid-item-card} ✓ Checklist de Buenas Prácticas

- [ ] Capturo excepciones específicas, no genéricas.
- [ ] No silencio errores con `pass`.
- [ ] Uso `with` para archivos y recursos.
- [ ] Valido datos de entrada.
- [ ] Documento qué excepciones puede lanzar mi código.
- [ ] Uso excepciones personalizadas para mi dominio.
- [ ] Limpio recursos en `finally` o `with`.

:::
<!-- {grid-item-card} ✓ Checklist de Buenas Prácticas -->

::::
<!-- {grid} 1 -->

---

## Ejercicios

### Ejercicio 1: Calculadora Segura
Creá una calculadora que maneje todos los errores posibles.

### Ejercicio 2: Validador de Formulario
Implementá un validador completo para un formulario de registro.

---

## Referencias

- [Documentación oficial de
  Excepciones](https://docs.python.org/3/tutorial/errors.html)
- [PEP 8 - Guía de estilo](https://pep8.org/)
- [Built-in Exceptions](https://docs.python.org/3/library/exceptions.html)

---

(glosario-excepciones)=
## Glosario de Terminología

:::{glossary}

Excepción
: Evento que interrumpe el flujo normal de ejecución cuando ocurre un error. Python crea un objeto de excepción con información del error. Si no se maneja, el programa termina. También conocida como **exception** en inglés.

Error
: Problema que impide la ejecución correcta del programa. Puede ser de {term}`sintaxis` (código mal escrito) o de {term}`tiempo de ejecución` (runtime). Las excepciones manejan errores de runtime.

Error de sintaxis
: Error en la escritura del código que Python detecta antes de ejecutar. Ejemplo: `if x = 5:` (debería ser `==`). Python no ejecuta código con errores de sintaxis.

Error de tiempo de ejecución
: Error que ocurre durante la ejecución del programa, no al escribirlo. Ejemplo: dividir por cero, archivo no encontrado. Estos generan {term}`excepciones <excepción>`.

try
: Bloque donde se coloca código que podría generar una {term}`excepción`. Python intenta ejecutarlo y si hay error, salta al bloque {term}`except` correspondiente.

except
: Bloque que captura y maneja {term}`excepciones<excepción>`. Se ejecuta solo si ocurre el tipo de error especificado en el `try`. Sintaxis: `except TipoError:`.

try-except
: Estructura para manejar excepciones. `try` contiene código riesgoso, `except` maneja el error. Evita que el programa termine abruptamente. Permite recuperación elegante de errores.

else (en try)
: Bloque opcional que se ejecuta solo si NO hubo ninguna **excepción** en `try`. Útil para código que solo debe ejecutarse tras éxito. Diferente del `else` en bucles.

finally
: Bloque que SIEMPRE se ejecuta después de `try-except`, haya o no excepción. Usado para limpieza: cerrar archivos, liberar recursos, desconectar BD. Garantiza ejecución.

raise
: Palabra clave para lanzar (generar) una {term}`excepción` manualmente. Sintaxis: `raise TipoError("mensaje")`. Útil para validación y reportar condiciones de error en funciones propias.

Traceback
: Informe detallado del error que muestra: tipo de excepción, mensaje, y la cadena de llamadas que llevó al error. Lee desde abajo hacia arriba. También conocido como **stack trace**.

ValueError
: Excepción lanzada cuando una función recibe argumento del tipo correcto pero valor inapropiado. Ejemplo: `int("abc")`.

TypeError
: Excepción lanzada cuando se usa un tipo de dato incorrecto. Ejemplo: `"texto" + 5`.

ZeroDivisionError
: Excepción lanzada al dividir o hacer módulo por cero.

FileNotFoundError
: Excepción lanzada cuando se intenta abrir archivo que no existe.

IndexError
: Excepción lanzada al acceder a índice que no existe en lista/tupla.

KeyError
: Excepción lanzada al acceder a clave que no existe en diccionario.

AttributeError
: Excepción lanzada al acceder a atributo/método inexistente de un objeto.

ImportError
: Excepción lanzada cuando falla un import.

NameError
: Excepción lanzada al usar variable no definida.

SyntaxError
: **Error de sintaxis**. `SyntaxError` por código mal escrito. Python no ejecuta código con estos errores.

Excepción personalizada
: Clase de excepción creada por el programador, heredando de `Exception`. Permite errores específicos del dominio.

assert
: Declaración que verifica una condición debe ser verdadera. Si es falsa, lanza `AssertionError`. Sintaxis: `assert condicion, "mensaje"`. Usado para debugging y validación.

LBYL
: "Look Before You Leap" (Mira antes de saltar). Estilo que verifica condiciones ANTES de actuar. Usa `if` para prevenir errores. Opuesto a {term}`EAFP`.

EAFP
: "Easier to Ask Forgiveness than Permission" (Más fácil pedir perdón que permiso). Estilo Python: intenta la acción, maneja error si ocurre. Usa {term}`try-except`.

Logging
: Registrar eventos y errores en archivos/consola para debugging y monitoreo. Usa módulo `logging`. Mejor que `print()` para producción. Niveles: DEBUG, INFO, WARNING, ERROR, CRITICAL.

Debugging
: Proceso de encontrar y corregir errores (bugs) en código. Técnicas: print(), debugger, logging, dividir y conquistar. También conocido como **depuración**.

:::
<!-- {glossary} -->

