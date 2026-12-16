#!/usr/bin/env python3
"""Lista las construcciones de Python que el apunte usa antes de enseñarlas.

Recorre los capítulos en el orden de lectura (el de la tabla de contenidos de
myst.yml), analiza cada bloque de código Python con `ast` y compara la posición
de cada construcción con la sección donde se enseña (tabla ENSENANZA).

Un bloque precedido por el comentario MyST `% chequeo: omitir` no se analiza.
Sirve para los adelantos explícitos («un vistazo a lo que viene»).

Uso:
    python3 herramientas/chequeo_orden.py            # informe
    python3 herramientas/chequeo_orden.py --resumen  # sólo los totales
    python3 herramientas/chequeo_orden.py --estricto # termina con 1 si hay hallazgos
"""

from __future__ import annotations

import argparse
import ast
import re
import sys
import tokenize
import io
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

CAPITULOS = [
    "apunte/0_primeros_pasos.md",
    "apunte/1_fundamentos.md",
    "apunte/2_condicionales.md",
    "apunte/3_lazos.md",
    "apunte/4_estructuras.md",
    "apunte/5_funciones.md",
    "apunte/6_como_pensar.md",
]

# Dónde se enseña cada construcción: (archivo, expresión regular del título).
# None: no se enseña en los capítulos (está en un apéndice o en ningún lado).
ENSENANZA: dict[str, tuple[str, str] | None] = {
    "print": ("apunte/1_fundamentos.md", r"^## Tu Primer Programa"),
    "variables": ("apunte/1_fundamentos.md", r"^## Variables"),
    "len": ("apunte/1_fundamentos.md", r"^### Cadenas de Texto"),
    "type": ("apunte/1_fundamentos.md", r"^### Verificar el Tipo"),
    "operadores lógicos": ("apunte/1_fundamentos.md", r"^## Operadores Lógicos"),
    "f-string": ("apunte/1_fundamentos.md", r"^#### Construyendo cadenas con F-strings"),
    "input": ("apunte/1_fundamentos.md", r"^### Entrada: `input\(\)`"),
    "conversión (int/float/str)": ("apunte/1_fundamentos.md", r"^\*\*Conversión de tipos:\*\*"),
    "if/else": ("apunte/2_condicionales.md", r"^## Estructuras Condicionales"),
    "elif": ("apunte/2_condicionales.md", r"^### La Estructura `if-elif-else`"),
    "while": ("apunte/3_lazos.md", r"^## Lazos indefinidos"),
    "asignación aumentada (+=)": ("apunte/3_lazos.md", r"^## Lazos indefinidos"),
    "índice ([i])": ("apunte/3_lazos.md", r"^## Cadenas como secuencias"),
    "for": ("apunte/3_lazos.md", r"^## Lazos definidos"),
    "range": ("apunte/3_lazos.md", r"^### Iterando sobre un Rango"),
    "enumerate": ("apunte/3_lazos.md", r"^:+\{note\} Para profundizar: `enumerate\(\)`"),
    "break/continue": ("apunte/3_lazos.md", r"^## Manipulación de lazos"),
    "listas": ("apunte/4_estructuras.md", r"^# Estructuras de Datos"),
    "in (pertenencia)": ("apunte/3_lazos.md", r"^### Ejemplo: Contar Vocales"),
    "print con end o sep": ("apunte/3_lazos.md", r"^### Iterando sobre Strings"),
    "slicing": ("apunte/4_estructuras.md", r"^### Slicing"),
    "métodos de listas": ("apunte/4_estructuras.md", r"^### Métodos de Listas"),
    "sorted": ("apunte/4_estructuras.md", r"^##### `sorted\(\)`"),
    "sum/max/min": ("apunte/4_estructuras.md", r"^### Longitud y Operaciones Básicas"),
    "sets": ("apunte/4_estructuras.md", r"^## Sets"),
    "métodos de cadenas": ("apunte/4_estructuras.md", r"^## Cadenas: Otra Secuencia"),
    "def": ("apunte/5_funciones.md", r"^## Definir y Llamar Funciones"),
    "return": ("apunte/5_funciones.md", r"^## Definir y Llamar Funciones"),
    "parámetros por defecto": ("apunte/5_funciones.md", r"^## Parámetros por Defecto"),
    "argumentos con nombre": ("apunte/5_funciones.md", r"^### Tipo 2:"),
    "docstrings": ("apunte/5_funciones.md", r"^## Definir y Llamar Funciones"),
    "global": ("apunte/5_funciones.md", r"^### Variables Globales"),
    "recursión": ("apunte/5_funciones.md", r"^:+\{note\} Para profundizar: recursión"),
    # Una nota presenta la tupla al devolver varios valores; el resto, en el Apéndice C.
    "tuplas": ("apunte/5_funciones.md", r"^### Retornar Múltiples Valores"),
    # Fuera de los capítulos
    "formato en f-string (:.2f)": None,
    "diccionarios": None,
    "try/except": None,
    "import": None,
    "lambda": None,
    "comprensiones": None,
    "operador ternario": None,
    "with": None,
    "clases": None,
}

METODOS_LISTA = {"append", "insert", "extend", "remove", "pop", "clear", "index",
                 "count", "sort", "reverse", "copy"}
METODOS_SET = {"add", "discard", "union", "intersection", "difference",
               "symmetric_difference", "issubset", "issuperset", "isdisjoint", "update"}
METODOS_STR = {"upper", "lower", "strip", "lstrip", "rstrip", "split", "join", "replace",
               "find", "startswith", "endswith", "isdigit", "isalpha", "isalnum",
               "isspace", "title", "capitalize", "format", "center", "ljust", "rjust",
               "zfill", "isupper", "islower", "splitlines", "partition", "swapcase",
               "casefold", "isnumeric", "isdecimal", "keys", "values", "items", "get"}
CONVERSIONES = {"int", "float", "str", "bool"}
AGREGADOS = {"sum", "max", "min"}

APERTURA = re.compile(r"^(\s*)(`{3,}|~{3,})\s*(\{code-cell\}\s*(ipython3|python)|python|py)\s*$")


def bloques(ruta: Path):
    """Devuelve (línea, código) de cada bloque Python, salvo los omitidos."""
    lineas = ruta.read_text(encoding="utf-8").split("\n")
    i = 0
    while i < len(lineas):
        m = APERTURA.match(lineas[i])
        if m:
            cerco = m.group(2)
            j = i + 1
            while j < len(lineas) and not re.match(rf"^\s*{re.escape(cerco[0])}{{{len(cerco)},}}\s*$", lineas[j]):
                j += 1
            previa = next((l for l in reversed(lineas[max(0, i - 3):i]) if l.strip()), "")
            if "chequeo: omitir" not in previa:
                cuerpo = [l for l in lineas[i + 1:j] if not re.match(r"^\s*:\w[\w-]*:", l)]
                sangria = len(m.group(1))
                yield i + 1, "\n".join(l[sangria:] for l in cuerpo)
            i = j
        i += 1


class Detector(ast.NodeVisitor):
    def __init__(self):
        self.usos: dict[str, int] = {}

    def marcar(self, clave: str, nodo: ast.AST):
        linea = getattr(nodo, "lineno", 1)
        self.usos.setdefault(clave, linea)

    def visit_If(self, n):
        self.marcar("if/else", n)
        if len(n.orelse) == 1 and isinstance(n.orelse[0], ast.If):
            self.marcar("elif", n.orelse[0])
        self.generic_visit(n)

    def visit_IfExp(self, n):
        self.marcar("operador ternario", n); self.generic_visit(n)

    def visit_While(self, n):
        self.marcar("while", n); self.generic_visit(n)

    def visit_For(self, n):
        self.marcar("for", n); self.generic_visit(n)

    def visit_Break(self, n):
        self.marcar("break/continue", n)

    visit_Continue = visit_Break

    def visit_AugAssign(self, n):
        self.marcar("asignación aumentada (+=)", n); self.generic_visit(n)

    def visit_FunctionDef(self, n):
        self.marcar("def", n)
        if n.args.defaults or n.args.kw_defaults:
            self.marcar("parámetros por defecto", n)
        if (n.body and isinstance(n.body[0], ast.Expr)
                and isinstance(n.body[0].value, ast.Constant)
                and isinstance(n.body[0].value.value, str)):
            self.marcar("docstrings", n)
        if any(isinstance(c, ast.Call) and isinstance(c.func, ast.Name) and c.func.id == n.name
               for c in ast.walk(n)):
            self.marcar("recursión", n)
        self.generic_visit(n)

    def visit_Return(self, n):
        self.marcar("return", n)
        if isinstance(n.value, ast.Tuple):
            self.marcar("tuplas", n)
        self.generic_visit(n)

    def visit_Global(self, n):
        self.marcar("global", n)

    def visit_Try(self, n):
        self.marcar("try/except", n); self.generic_visit(n)

    visit_TryStar = visit_Try

    def visit_Import(self, n):
        self.marcar("import", n)

    visit_ImportFrom = visit_Import

    def visit_Lambda(self, n):
        self.marcar("lambda", n); self.generic_visit(n)

    def visit_ListComp(self, n):
        self.marcar("comprensiones", n); self.generic_visit(n)

    visit_SetComp = visit_DictComp = visit_GeneratorExp = visit_ListComp

    def visit_With(self, n):
        self.marcar("with", n); self.generic_visit(n)

    def visit_ClassDef(self, n):
        self.marcar("clases", n); self.generic_visit(n)

    def visit_JoinedStr(self, n):
        self.marcar("f-string", n)
        for v in n.values:
            if isinstance(v, ast.FormattedValue) and v.format_spec is not None:
                self.marcar("formato en f-string (:.2f)", n)
        self.generic_visit(n)

    def visit_BoolOp(self, n):
        self.marcar("operadores lógicos", n); self.generic_visit(n)

    def visit_UnaryOp(self, n):
        if isinstance(n.op, ast.Not):
            self.marcar("operadores lógicos", n)
        self.generic_visit(n)

    def visit_Compare(self, n):
        if any(isinstance(o, (ast.In, ast.NotIn)) for o in n.ops):
            self.marcar("in (pertenencia)", n)
        self.generic_visit(n)

    def visit_List(self, n):
        self.marcar("listas", n); self.generic_visit(n)

    def visit_Set(self, n):
        self.marcar("sets", n); self.generic_visit(n)

    def visit_Dict(self, n):
        self.marcar("diccionarios", n); self.generic_visit(n)

    def visit_Tuple(self, n):
        # Una tupla explícita: entre paréntesis, fuera de una asignación múltiple.
        if isinstance(getattr(n, "ctx", None), ast.Load) and getattr(n, "_explicita", False):
            self.marcar("tuplas", n)
        self.generic_visit(n)

    def visit_Assign(self, n):
        self.marcar("variables", n)
        if isinstance(n.value, ast.Tuple) and not any(isinstance(t, ast.Tuple) for t in n.targets):
            self.marcar("tuplas", n)
        self.generic_visit(n)

    def visit_Subscript(self, n):
        if isinstance(n.slice, ast.Slice):
            self.marcar("slicing", n)
        else:
            self.marcar("índice ([i])", n)
        self.generic_visit(n)

    def visit_Call(self, n):
        f = n.func
        if isinstance(f, ast.Name):
            nombre = f.id
            if nombre in ("print", "input", "len", "type", "range", "enumerate"):
                self.marcar(nombre, n)
            elif nombre in CONVERSIONES:
                self.marcar("conversión (int/float/str)", n)
            elif nombre in AGREGADOS:
                self.marcar("sum/max/min", n)
            elif nombre == "sorted":
                self.marcar("sorted", n)
            elif nombre == "set":
                self.marcar("sets", n)
            elif nombre == "list":
                self.marcar("listas", n)
            elif nombre == "tuple":
                self.marcar("tuplas", n)
            elif nombre == "dict":
                self.marcar("diccionarios", n)
        elif isinstance(f, ast.Attribute):
            if f.attr in METODOS_LISTA:
                self.marcar("métodos de listas", n)
            elif f.attr in METODOS_SET:
                self.marcar("sets", n)
            elif f.attr in METODOS_STR:
                self.marcar("diccionarios" if f.attr in {"keys", "values", "items", "get"}
                            else "métodos de cadenas", n)
        if n.keywords and isinstance(f, ast.Name) and f.id == "print":
            self.marcar("print con end o sep", n)
        elif n.keywords and isinstance(f, ast.Name) and f.id != "sorted":
            self.marcar("argumentos con nombre", n)
        self.generic_visit(n)


def marcar_tuplas_explicitas(codigo: str, arbol: ast.AST):
    """Marca las tuplas escritas entre paréntesis, para no confundirlas con `a, b = ...`."""
    lineas = codigo.split("\n")
    for n in ast.walk(arbol):
        if isinstance(n, ast.Tuple) and n.elts:
            linea = lineas[n.lineno - 1] if n.lineno - 1 < len(lineas) else ""
            n._explicita = linea[n.col_offset:n.col_offset + 1] == "("


def construcciones(codigo: str) -> dict[str, int] | None:
    try:
        arbol = ast.parse(codigo)
    except SyntaxError:
        return construcciones_por_tokens(codigo)
    marcar_tuplas_explicitas(codigo, arbol)
    d = Detector()
    d.visit(arbol)
    return d.usos


PALABRAS = {"if": "if/else", "elif": "elif", "while": "while", "for": "for", "def": "def",
            "return": "return", "try": "try/except", "import": "import", "lambda": "lambda",
            "break": "break/continue", "continue": "break/continue", "global": "global",
            "print": "print", "input": "input", "range": "range", "len": "len"}


def construcciones_por_tokens(codigo: str) -> dict[str, int] | None:
    """Para los bloques que no parsean (ejemplos de errores): sólo palabras clave."""
    usos: dict[str, int] = {}
    try:
        for t in tokenize.generate_tokens(io.StringIO(codigo).readline):
            if t.type == tokenize.NAME and t.string in PALABRAS:
                usos.setdefault(PALABRAS[t.string], t.start[0])
            elif t.type == tokenize.STRING and re.match(r"(?i)^[rb]?f", t.string):
                usos.setdefault("f-string", t.start[0])
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return None
    return usos


def posiciones_de_ensenanza() -> dict[str, tuple[int, int] | None]:
    """Convierte cada sección de ENSENANZA en (índice de capítulo, línea)."""
    pos: dict[str, tuple[int, int] | None] = {}
    for clave, lugar in ENSENANZA.items():
        if lugar is None:
            pos[clave] = None
            continue
        archivo, patron = lugar
        lineas = (RAIZ / archivo).read_text(encoding="utf-8").split("\n")
        n = next((k + 1 for k, l in enumerate(lineas) if re.search(patron, l)), None)
        if n is None:
            sys.exit(f"chequeo_orden: no encuentro «{patron}» en {archivo}")
        pos[clave] = (CAPITULOS.index(archivo), n)
    return pos


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--resumen", action="store_true", help="sólo los totales por capítulo")
    ap.add_argument("--estricto", action="store_true", help="termina con 1 si hay hallazgos")
    args = ap.parse_args()

    ensenanza = posiciones_de_ensenanza()
    hallazgos: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    sin_parsear: dict[str, list[int]] = defaultdict(list)
    for indice, archivo in enumerate(CAPITULOS):
        for inicio, codigo in bloques(RAIZ / archivo):
            usos = construcciones(codigo)
            if usos is None:
                sin_parsear[archivo].append(inicio)
                continue
            for clave, rel in usos.items():
                linea = inicio + rel
                lugar = ensenanza.get(clave, None)
                if lugar is not None and (indice, linea) >= lugar:
                    continue
                hallazgos[archivo][clave].append(linea)

    total = 0
    for archivo in CAPITULOS:
        if not hallazgos[archivo]:
            continue
        n = sum(len(v) for v in hallazgos[archivo].values())
        total += n
        print(f"\n{archivo}: {n} usos antes de enseñarse")
        if args.resumen:
            continue
        for clave, lineas in sorted(hallazgos[archivo].items(), key=lambda kv: kv[1][0]):
            lugar = ENSENANZA[clave]
            donde = f"{Path(lugar[0]).stem}" if lugar else "fuera de los capítulos"
            muestra = ", ".join(str(l) for l in lineas[:8]) + (" …" if len(lineas) > 8 else "")
            print(f"  {clave:<28} se enseña en {donde:<22} líneas {muestra}")
    for archivo, lineas in sin_parsear.items():
        print(f"\n{archivo}: bloques que no se pudieron analizar: {', '.join(map(str, lineas))}")
    print(f"\nTotal: {total}")
    if args.estricto and total:
        sys.exit(1)


if __name__ == "__main__":
    main()
