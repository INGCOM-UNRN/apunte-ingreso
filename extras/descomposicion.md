---
title: Descomposición en Profundidad
short_title: Descomposición
subtitle: Casos de estudio para dividir programas grandes en funciones.
---

(descomposicion-profundidad)=
# Descomposición en Profundidad

Este apéndice continúa la sección de {ref}`descomposición funcional <descomposicion-funcional>` del capítulo 5 con programas más grandes.

:::{note} Antes de empezar

Los ejemplos usan herramientas que no están en los capítulos, sino en los
apéndices:
- formato de números en f-strings, como `:.2f`, en el {ref}`Apéndice B <fstrings>`;
- diccionarios, en el {ref}`Apéndice C <diccionarios>`;
- excepciones (`try`/`except`), en el {ref}`Apéndice D <excepciones-capitulo>`;
- métodos de cadenas, como `isupper()`, en el {ref}`Apéndice F <referencia-str>`.

Si todavía no los leíste, podés seguir la idea de cada caso igual: lo importante
es **cómo** se divide el programa, no cada línea.

:::
<!-- {note} Antes de empezar -->

## Niveles de Descomposición

La descomposición suele tener varios niveles de abstracción:

:::{figure} ./descomposicion/niveles_descomposicion.svg
:label: fig-niveles-descomposicion
:align: center
:width: 100%

Niveles de descomposición: desde la función principal hasta las funciones
auxiliares

:::
<!-- {figure} ./descomposicion/niveles_descomposicion.svg -->

:::{dibu}
:label: fig-arbol-descomposicion
:caption: Árbol de llamadas de `procesar_ventas_mensuales()`: la función principal coordina subfunciones de nivel medio.
:align: center
type: call_tree
root:
  call: "procesar_ventas_mensuales()"
  children:
    - call: "cargar_ventas()"
    - call: "generar_reporte(ventas)"
      children:
        - call: "calcular_resumen(ventas)"
    - call: "guardar_reporte(reporte)"

:::
<!-- {dibu} -->

```{code-block} python
:linenos:
# NIVEL 1: Función de máximo nivel (orquestación)
def procesar_ventas_mensuales():
    """Función principal que coordina todo el proceso."""
    ventas = cargar_ventas()
    reporte = generar_reporte(ventas)
    guardar_reporte(reporte)

# NIVEL 2: Funciones de nivel medio (operaciones principales)
def generar_reporte(ventas):
    """Genera reporte de ventas."""
    resumen = calcular_resumen(ventas)
    grafico = crear_grafico(ventas)
    return formatear_reporte(resumen, grafico)

# NIVEL 3: Funciones de bajo nivel (operaciones básicas)
def calcular_resumen(ventas):
    """Calcula estadísticas de ventas."""
    total = calcular_total(ventas)
    promedio = calcular_promedio(ventas)
    maximo = encontrar_maximo(ventas)
    return {"total": total, "promedio": promedio, "max": maximo}

# NIVEL 4: Funciones auxiliares (operaciones atómicas)
def calcular_total(valores):
    """Suma todos los valores."""
    return sum(valores)

```
<!-- {code-block} python -->

**Principio:** Las funciones de nivel superior **usan** las de nivel inferior,
creando una jerarquía clara.

## Caso de Estudio 1: Validador de Contraseñas

Vamos a descomponer un programa que valida contraseñas.

**Requerimientos:**
- Longitud mínima de 8 caracteres.
- Al menos una mayúscula.
- Al menos una minúscula.
- Al menos un número.
- Al menos un carácter especial.
- Dar feedback específico de qué falta.

### Solución Sin Descomponer (Monolítica)

```{code-block} python
:linenos:
# ✗ Todo en una función
def validar_password(password):
    """Valida una contraseña según criterios."""
    if len(password) < 8:
        return False, "Muy corta"
    
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_numero = False
    tiene_especial = False
    
    for char in password:
        if char.isupper():
            tiene_mayuscula = True
        elif char.islower():
            tiene_minuscula = True
        elif char.isdigit():
            tiene_numero = True
        elif char in "!@#$%^&*()_+-=[]{}|;:,.<>?":
            tiene_especial = True
    
    errores = []
    if not tiene_mayuscula:
        errores.append("Falta mayúscula")
    if not tiene_minuscula:
        errores.append("Falta minúscula")
    if not tiene_numero:
        errores.append("Falta número")
    if not tiene_especial:
        errores.append("Falta carácter especial")
    
    if errores:
        return False, ", ".join(errores)
    return True, "Contraseña válida"

# Difícil de entender, modificar y testear

```
<!-- {code-block} python -->

### Solución Descompuesta (Modular)

% hijitus: no
```{code-block} python
:linenos:
# ✓ Descompuesto en funciones especializadas

def tiene_longitud_minima(password, minimo=8):
    """Verifica si la contraseña tiene la longitud mínima.
    
    Args:
        password: Contraseña a validar.
        minimo: Longitud mínima requerida.
    
    Returns:
        bool: True si cumple, False si no.
    """
    return len(password) >= minimo


def tiene_mayuscula(password):
    """Verifica si la contraseña tiene al menos una mayúscula.
    
    Args:
        password: Contraseña a validar.
    
    Returns:
        bool: True si tiene mayúscula, False si no.
    """
    return any(char.isupper() for char in password)


def tiene_minuscula(password):
    """Verifica si la contraseña tiene al menos una minúscula.
    
    Args:
        password: Contraseña a validar.
    
    Returns:
        bool: True si tiene minúscula, False si no.
    """
    return any(char.islower() for char in password)


def tiene_numero(password):
    """Verifica si la contraseña tiene al menos un número.
    
    Args:
        password: Contraseña a validar.
    
    Returns:
        bool: True si tiene número, False si no.
    """
    return any(char.isdigit() for char in password)


def tiene_caracter_especial(password):
    """Verifica si la contraseña tiene al menos un carácter especial.
    
    Args:
        password: Contraseña a validar.
    
    Returns:
        bool: True si tiene carácter especial, False si no.
    """
    caracteres_especiales = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    return any(char in caracteres_especiales for char in password)


def obtener_errores_validacion(password):
    """Obtiene lista de errores de validación.
    
    Args:
        password: Contraseña a validar.
    
    Returns:
        list: Lista de mensajes de error.
    """
    errores = []
    
    if not tiene_longitud_minima(password):
        errores.append("Debe tener al menos 8 caracteres")
    if not tiene_mayuscula(password):
        errores.append("Debe tener al menos una mayúscula")
    if not tiene_minuscula(password):
        errores.append("Debe tener al menos una minúscula")
    if not tiene_numero(password):
        errores.append("Debe tener al menos un número")
    if not tiene_caracter_especial(password):
        errores.append("Debe tener al menos un carácter especial")
    
    return errores


def validar_password(password):
    """Valida una contraseña según todos los criterios.
    
    Args:
        password: Contraseña a validar.
    
    Returns:
        tuple: (es_valida, mensaje)
    """
    errores = obtener_errores_validacion(password)
    
    if errores:
        return False, " | ".join(errores)
    return True, "✓ Contraseña válida"


def solicitar_password():
    """Solicita contraseña al usuario hasta que sea válida.
    
    Returns:
        str: Contraseña válida ingresada.
    """
    while True:
        password = input("Ingresá una contraseña: ")
        valida, mensaje = validar_password(password)
        
        print(mensaje)
        
        if valida:
            return password
        print("Intentá de nuevo.\n")


def main():
    """Función principal del programa."""
    print("=== Creación de Contraseña Segura ===\n")
    print("Requisitos:")
    print("  • Mínimo 8 caracteres")
    print("  • Al menos una mayúscula")
    print("  • Al menos una minúscula")
    print("  • Al menos un número")
    print("  • Al menos un carácter especial (!@#$...)\n")
    
    password = solicitar_password()
    print(f"\n✓ Contraseña creada exitosamente!")


if __name__ == "__main__":
    main()

```
<!-- {code-block} python -->

**Ventajas de esta descomposición:**

1. **Testeable:** Cada función se puede testear individualmente
   % hijitus: no
   ```python
   assert tiene_mayuscula("Hola123!") == True
   assert tiene_numero("Hola!") == False
   ```

2. **Reutilizable:** Podés usar `tiene_numero()` en otros contextos
   % hijitus: no
   ```python
   if tiene_numero(codigo_postal):
       print("El código postal contiene números")
   ```

3. **Modificable:** Cambiar un requisito es fácil
   ```python
   # Solo modificar una función
   def tiene_longitud_minima(password, minimo=12):  # Cambio aquí
       return len(password) >= minimo
   ```

4. **Legible:** El código se lee como una historia
   % hijitus: no
   ```python
   # Se lee naturalmente:
   if not tiene_mayuscula(password):
       errores.append("Falta mayúscula")
   ```

## Caso de Estudio 2: Calculadora de IMC Completa

Vamos a construir una calculadora de Índice de Masa Corporal (IMC) profesional.

**Requerimientos:**
- Pedir peso y altura
- Validar que sean valores positivos
- Calcular IMC
- Clasificar según estándares OMS
- Mostrar reporte formateado
- Dar recomendación personalizada

### Análisis y Descomposición

% hijitus: entrada 70 1.75 n
```{code-block} python
:linenos:
# PASO 1: Identificar responsabilidades
# - Obtener datos (input)
# - Validar datos (validación)
# - Calcular IMC (cálculo)
# - Clasificar IMC (clasificación)
# - Generar recomendación (lógica de negocio)
# - Mostrar resultado (output)

# PASO 2: Diseñar funciones

def solicitar_numero_positivo(mensaje, nombre_campo):
    """Solicita un número positivo al usuario con validación.
    
    Args:
        mensaje: Mensaje a mostrar al usuario.
        nombre_campo: Nombre del campo para mensajes de error.
    
    Returns:
        float: Número positivo ingresado.
    """
    while True:
        try:
            valor = float(input(mensaje))
            if valor <= 0:
                print(f"✗ {nombre_campo} debe ser positivo")
                continue
            return valor
        except ValueError:
            print(f"✗ Ingresá un número válido para {nombre_campo}")


def calcular_imc(peso, altura):
    """Calcula el Índice de Masa Corporal.
    
    Args:
        peso: Peso en kilogramos.
        altura: Altura en metros.
    
    Returns:
        float: IMC calculado.
    
    Formula:
        IMC = peso / (altura^2)
    """
    return peso / (altura ** 2)


def clasificar_imc(imc):
    """Clasifica el IMC según estándares de la OMS.
    
    Args:
        imc: Índice de masa corporal.
    
    Returns:
        str: Clasificación del IMC.
    """
    if imc < 18.5:
        return "Bajo peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    elif imc < 35:
        return "Obesidad I"
    elif imc < 40:
        return "Obesidad II"
    else:
        return "Obesidad III"


def obtener_marca_clasificacion(clasificacion):
    """Obtiene una marca según la clasificación.
    
    Args:
        clasificacion: Clasificación del IMC.
    
    Returns:
        str: Marca que acompaña a la clasificación.
    """
    marcas = {
        "Bajo peso": "!",
        "Peso normal": "✓",
        "Sobrepeso": "!",
        "Obesidad I": "✗",
        "Obesidad II": "✗",
        "Obesidad III": "✗✗"
    }
    return marcas.get(clasificacion, "")


def generar_recomendacion(clasificacion):
    """Genera recomendación personalizada según clasificación.
    
    Args:
        clasificacion: Clasificación del IMC.
    
    Returns:
        str: Recomendación personalizada.
    """
    recomendaciones = {
        "Bajo peso": "Considerá consultar a un nutricionista para aumentar tu masa muscular de forma saludable.",
        "Peso normal": "¡Excelente! Mantené tus hábitos saludables de alimentación y ejercicio.",
        "Sobrepeso": "Considerá incorporar más actividad física y mejorar tu alimentación.",
        "Obesidad I": "Te recomendamos consultar a un profesional de la salud para un plan personalizado.",
        "Obesidad II": "Es importante que consultes con un médico para evaluación y tratamiento.",
        "Obesidad III": "Te recomendamos urgente consulta médica para prevenir complicaciones."
    }
    return recomendaciones.get(clasificacion, "Consultá con un profesional de la salud.")


def calcular_peso_ideal(altura):
    """Calcula rango de peso ideal para una altura.
    
    Args:
        altura: Altura en metros.
    
    Returns:
        tuple: (peso_minimo, peso_maximo) para IMC normal (18.5-25).
    """
    peso_minimo = 18.5 * (altura ** 2)
    peso_maximo = 25 * (altura ** 2)
    return peso_minimo, peso_maximo


def mostrar_reporte(peso, altura, imc, clasificacion):
    """Muestra reporte completo formateado.
    
    Args:
        peso: Peso en kg.
        altura: Altura en m.
        imc: IMC calculado.
        clasificacion: Clasificación del IMC.
    """
    marca = obtener_marca_clasificacion(clasificacion)
    recomendacion = generar_recomendacion(clasificacion)
    peso_min, peso_max = calcular_peso_ideal(altura)
    
    print("\n" + "="*50)
    print("         REPORTE DE ÍNDICE DE MASA CORPORAL")
    print("="*50)
    print(f"\nDatos ingresados:")
    print(f"   • Peso: {peso:.1f} kg")
    print(f"   • Altura: {altura:.2f} m")
    print(f"\nResultados:")
    print(f"   • IMC: {imc:.2f}")
    print(f"   • Clasificación: {marca} {clasificacion}")
    print(f"\nRecomendación:")
    print(f"   {recomendacion}")
    print(f"\nRango de peso saludable para tu altura:")
    print(f"   {peso_min:.1f} kg - {peso_max:.1f} kg")
    print("="*50)


def ejecutar_calculadora_imc():
    """Función principal que ejecuta la calculadora de IMC."""
    print("╔" + "="*48 + "╗")
    print("║     CALCULADORA DE ÍNDICE DE MASA CORPORAL    ║")
    print("╚" + "="*48 + "╝\n")
    
    # Obtener datos
    peso = solicitar_numero_positivo("Ingresá tu peso (kg): ", "peso")
    altura = solicitar_numero_positivo("Ingresá tu altura (m): ", "altura")
    
    # Procesar
    imc = calcular_imc(peso, altura)
    clasificacion = clasificar_imc(imc)
    
    # Mostrar resultado
    mostrar_reporte(peso, altura, imc, clasificacion)


def main():
    """Función principal con manejo de reinicio."""
    while True:
        ejecutar_calculadora_imc()
        
        respuesta = input("\n¿Calcular otro IMC? (s/n): ").lower()
        if respuesta != 's':
            print("\n¡Hasta luego! Cuidá tu salud.")
            break
        print("\n")


if __name__ == "__main__":
    main()

```
<!-- {code-block} python -->

**Análisis de la Descomposición:**

| Función | Responsabilidad | Nivel | Reutilizable |
|---------|----------------|-------|--------------|
| `solicitar_numero_positivo` | Input validado | Bajo | ✓ Muy |
| `calcular_imc` | Cálculo puro | Bajo | ✓ Muy |
| `clasificar_imc` | Lógica de negocio | Medio | ✓ Sí |
| `obtener_marca_clasificacion` | Presentación | Bajo | ✓ Sí |
| `generar_recomendacion` | Lógica de negocio | Medio | ✓ Sí |
| `calcular_peso_ideal` | Cálculo derivado | Medio | ✓ Sí |
| `mostrar_reporte` | Output formateado | Medio | Parcial |
| `ejecutar_calculadora_imc` | Orquestación | Alto | ✗ No |
| `main` | Control flujo | Muy Alto | ✗ No |


## Ejercicios de Descomposición

### Ejercicio 1: Análisis de Código

Dado este código monolítico, identificá qué funciones crearías:

```{code-block} python
:linenos:
def procesar():
    # Pedir nombre
    nombre = input("Nombre: ")
    while len(nombre) < 2:
        print("Muy corto")
        nombre = input("Nombre: ")
    
    # Pedir edad
    edad = input("Edad: ")
    while not edad.isdigit():
        print("Debe ser número")
        edad = input("Edad: ")
    edad = int(edad)
    
    # Calcular categoría
    if edad < 18:
        categoria = "Menor"
        descuento = 0.2
    elif edad < 65:
        categoria = "Adulto"
        descuento = 0
    else:
        categoria = "Senior"
        descuento = 0.3
    
    # Calcular precio
    precio_base = 100
    precio_final = precio_base * (1 - descuento)
    
    # Mostrar resultado
    print(f"Hola {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio: ${precio_final}")

# ¿Qué funciones crearías? Lista al menos 5.

```
<!-- {code-block} python -->

<details>
<summary>Ver Solución</summary>

```{code-block} python
:linenos:
def solicitar_nombre():
    """Solicita y valida el nombre."""
    pass

def solicitar_edad():
    """Solicita y valida la edad."""
    pass

def determinar_categoria(edad):
    """Determina categoría según edad."""
    pass

def calcular_descuento(categoria):
    """Calcula descuento según categoría."""
    pass

def calcular_precio_final(precio_base, descuento):
    """Calcula precio final aplicando descuento."""
    pass

def mostrar_resumen(nombre, categoria, precio):
    """Muestra resumen de la compra."""
    pass

def main():
    """Función principal."""
    nombre = solicitar_nombre()
    edad = solicitar_edad()
    categoria = determinar_categoria(edad)
    descuento = calcular_descuento(categoria)
    precio = calcular_precio_final(100, descuento)
    mostrar_resumen(nombre, categoria, precio)

```
<!-- {code-block} python -->
</details>

### Ejercicio 2: Sistema de Gestión de Tareas

**Problema:** Diseñá la descomposición funcional para un sistema de gestión de
tareas que debe:
- Agregar tareas nuevas
- Marcar tareas como completadas
- Listar tareas pendientes
- Listar tareas completadas
- Eliminar tareas
- Buscar tareas por palabra clave
- Guardar y cargar desde archivo

**Tu tarea:** Antes de escribir código, diseñá:
1. Lista de funciones necesarias
2. Qué parámetros recibe cada una
3. Qué retorna cada una
4. Cómo se relacionan entre sí

<details>
<summary>Ver Diseño Sugerido</summary>

```{code-block} python
:linenos:
# === OPERACIONES BÁSICAS (CRUD) ===
def agregar_tarea(tareas, descripcion, prioridad="normal"):
    """Agrega nueva tarea a la lista."""
    pass

def marcar_completada(tareas, indice):
    """Marca una tarea como completada."""
    pass

def eliminar_tarea(tareas, indice):
    """Elimina una tarea de la lista."""
    pass

# === CONSULTAS ===
def obtener_pendientes(tareas):
    """Retorna lista de tareas pendientes."""
    pass

def obtener_completadas(tareas):
    """Retorna lista de tareas completadas."""
    pass

def buscar_tareas(tareas, palabra_clave):
    """Busca tareas que contengan la palabra clave."""
    pass

# === PERSISTENCIA ===
def guardar_tareas(tareas, archivo="tareas.txt"):
    """Guarda tareas en archivo."""
    pass

def cargar_tareas(archivo="tareas.txt"):
    """Carga tareas desde archivo."""
    pass

# === INTERFAZ ===
def mostrar_menu():
    """Muestra menú de opciones."""
    pass

def obtener_opcion():
    """Obtiene opción válida del usuario."""
    pass

def mostrar_tareas(tareas, titulo="Tareas"):
    """Muestra lista de tareas formateada."""
    pass

# === ORQUESTACIÓN ===
def main():
    """Función principal."""
    pass

```
<!-- {code-block} python -->
</details>


## Recursos Adicionales

Para profundizar en descomposición funcional:

- **Libro:** “Clean Code” de Robert C. Martin (Capítulos 3-4)
- **Artículo:** [Function Design
  Principles](https://www.python.org/dev/peps/pep-0020/) (Zen of Python)
- **Video:** [Writing Clean
  Functions](https://www.youtube.com/watch?v=7EmboKQH8lM)

---
