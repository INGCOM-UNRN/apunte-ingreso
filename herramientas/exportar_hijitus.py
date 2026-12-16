#!/usr/bin/env python3
"""Exporta el build de MyST (_build/site/) al contrato versionado de hijitus.

Uso:
    python3 herramientas/exportar_hijitus.py
    python3 herramientas/exportar_hijitus.py --salida _build/html/hijitus-apunte --validar --verificar-ejemplos
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

CONTRATO_VERSION = "1.0"
GRUPOS_INCLUIDOS = {"Apunte", "Herramientas", "Para profundizar", "Referencia"}
LANGS_PYTHON = {"python", "py", "python3", "ipython3"}
BANCO_PREFIJO = "https://ingcom-unrn.github.io/enunciados-python/"

# Lista blanca exhaustiva de los tipos MDAST que MyST puede producir.
# Cualquier tipo fuera de este conjunto hace fallar la exportación.
TIPOS_MDAST_CONOCIDOS = {
    "root",
    "block",
    "heading",
    "paragraph",
    "text",
    "strong",
    "emphasis",
    "inlineCode",
    "inlineMath",
    "break",
    "link",
    "crossReference",
    "code",
    "outputs",
    "image",
    "container",
    "caption",
    "captionNumber",
    "list",
    "listItem",
    "blockquote",
    "thematicBreak",
    "table",
    "tableRow",
    "tableCell",
    "admonition",
    "admonitionTitle",
    "aside",
    "details",
    "summary",
    "exercise",
    "solution",
    "tabSet",
    "tabItem",
    "grid",
    "card",
    "cardTitle",
    "grid-item",
    "glossary",
    "definitionList",
    "definitionTerm",
    "definitionDescription",
    "mermaid",
    "comment",
    "footnoteReference",
    "footnoteDefinition",
}

TIPOS_INLINE_MDAST = {
    "text",
    "strong",
    "emphasis",
    "inlineCode",
    "inlineMath",
    "break",
    "link",
    "crossReference",
    "footnoteReference",
    "captionNumber",
}

RE_DIRECTIVA_HIJITUS = re.compile(r"^\s*hijitus\s*:\s*(.+?)\s*$", re.IGNORECASE)
RE_BANCO_EJERCICIO = re.compile(
    r"^https://ingcom-unrn\.github\.io/enunciados-python/(consignas/.+/([^/]+))\.html$"
)
RE_BANCO_GUIA = re.compile(
    r"^https://ingcom-unrn\.github\.io/enunciados-python/guias/([^/]+)\.html$"
)


def texto_plano_mdast(nodo: Any) -> str:
    """Extrae texto plano de un nodo MDAST."""
    if isinstance(nodo, list):
        return "".join(texto_plano_mdast(x) for x in nodo)
    if not isinstance(nodo, dict):
        return ""
    t = nodo.get("type")
    if t in ("text", "inlineCode", "inlineMath"):
        return str(nodo.get("value", ""))
    if t == "break":
        return "\n"
    if t == "code":
        return str(nodo.get("value", ""))
    partes = [texto_plano_mdast(c) for c in nodo.get("children", [])]
    if t in ("paragraph", "heading", "listItem", "admonition", "blockquote"):
        return "".join(partes) + "\n"
    return "".join(partes)


def texto_plano_contrato(nodos: list[dict[str, Any]]) -> str:
    """Extrae texto plano de nodos del contrato (inline o bloque)."""
    out: list[str] = []
    for n in nodos:
        t = n.get("tipo")
        if t in ("texto", "codigoInline", "mateInline", "codigo"):
            out.append(str(n.get("valor", "")))
        elif t == "salto":
            out.append(" ")
        elif "hijos" in n:
            out.append(texto_plano_contrato(n["hijos"]))
        elif t == "lista":
            for it in n.get("items", []):
                out.append(texto_plano_contrato(it))
        elif t == "tabla":
            for fila in n.get("filas", []):
                for celda in fila:
                    out.append(texto_plano_contrato(celda.get("hijos", [])))
        elif t == "pestanas":
            for p in n.get("pestanas", []):
                out.append(p.get("titulo", "") + " " + texto_plano_contrato(p.get("hijos", [])))
        elif t == "grilla":
            for tar in n.get("tarjetas", []):
                if "titulo" in tar:
                    out.append(texto_plano_contrato(tar["titulo"]))
                out.append(texto_plano_contrato(tar.get("hijos", [])))
        elif t == "definiciones":
            for ent in n.get("entradas", []):
                out.append(texto_plano_contrato(ent["termino"]))
                out.append(texto_plano_contrato(ent["descripcion"]))
        if t in ("parrafo", "encabezado", "aviso", "ejercicio", "solucion", "cita"):
            out.append(" ")
    return " ".join(" ".join(out).split())


def slug_seguro(texto: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9_-]+", "-", texto.strip().lower()).strip("-")
    return s or "item"


def parsear_directiva_hijitus(comentario: str) -> dict[str, Any] | None:
    """Parsea `% hijitus: no`, `% hijitus: si`, `% hijitus: entrada 5 10 0` (también en comentarios multilínea)."""
    for linea in comentario.splitlines():
        m = RE_DIRECTIVA_HIJITUS.match(linea)
        if not m:
            continue
        cuerpo = m.group(1).strip()
        bajo = cuerpo.lower()
        if bajo in ("no", "fragmento", "omitir"):
            return {"modo": "fragmento"}
        if bajo in ("si", "sí", "ejecutable"):
            return {"modo": "ejecutable"}
        if bajo.startswith("entrada"):
            resto = cuerpo[len("entrada") :].strip()
            if not resto:
                return {"modo": "ejecutable", "entrada": []}
            try:
                tokens = shlex.split(resto)
            except ValueError:
                tokens = resto.split()
            return {"modo": "ejecutable", "entrada": tokens}
        raise ValueError(f"Directiva hijitus desconocida: {linea!r}")
    return None


def encontrar_chrome() -> str | None:
    for env_var in ("PUPPETEER_EXECUTABLE_PATH", "CHROME_PATH"):
        p = os.environ.get(env_var)
        if p and Path(p).exists():
            return p
    for cand in ("google-chrome", "chromium", "chromium-browser"):
        found = shutil.which(cand)
        if found:
            return found
    return None


def renderizar_mermaid(
    codigo: str,
    cache_dir: Path,
    figuras_dir: Path,
    sin_mermaid: bool = False,
) -> str:
    """Prerenderiza un bloque mermaid a SVG usando mmdc con caché por SHA-256."""
    digest = hashlib.sha256(codigo.encode("utf-8")).hexdigest()[:12]
    nombre = f"mermaid-{digest}.svg"
    cache_dir.mkdir(parents=True, exist_ok=True)
    figuras_dir.mkdir(parents=True, exist_ok=True)
    cache_svg = cache_dir / nombre
    dest_svg = figuras_dir / nombre

    if not cache_svg.exists():
        if sin_mermaid:
            raise RuntimeError(
                f"Falta SVG cacheado {cache_svg} y se pidió --sin-mermaid"
            )
        mmdc = shutil.which("mmdc")
        if not mmdc:
            raise RuntimeError(
                "No se encontró `mmdc` (@mermaid-js/mermaid-cli) en PATH para prerenderizar mermaid"
            )
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            inp = tmp_dir / "diagram.mmd"
            out = tmp_dir / "diagram.svg"
            pupp = tmp_dir / "puppeteer.json"
            inp.write_text(codigo, encoding="utf-8")
            pupp_cfg: dict[str, Any] = {
                "args": ["--no-sandbox", "--disable-setuid-sandbox"]
            }
            chrome = encontrar_chrome()
            if chrome:
                pupp_cfg["executablePath"] = chrome
            pupp.write_text(json.dumps(pupp_cfg), encoding="utf-8")

            env = os.environ.copy()
            if chrome:
                env["PUPPETEER_EXECUTABLE_PATH"] = chrome
            res = subprocess.run(
                [mmdc, "-i", str(inp), "-o", str(out), "-p", str(pupp)],
                capture_output=True,
                text=True,
                env=env,
                timeout=60,
            )
            if res.returncode != 0 or not out.exists():
                raise RuntimeError(
                    f"mmdc falló al renderizar mermaid ({digest}):\n{res.stderr}\n{res.stdout}"
                )
            shutil.copy2(out, cache_svg)

    shutil.copy2(cache_svg, dest_svg)
    return f"figuras/{nombre}"


class Exportador:
    def __init__(
        self,
        site_dir: Path,
        salida_dir: Path,
        cache_dir: Path,
        slugs_permitidos: set[str],
        sin_mermaid: bool = False,
    ) -> None:
        self.site_dir = site_dir
        self.public_dir = site_dir / "public"
        self.salida_dir = salida_dir
        self.figuras_dir = salida_dir / "figuras"
        self.cache_dir = cache_dir
        self.slugs_permitidos = slugs_permitidos
        self.sin_mermaid = sin_mermaid
        self.glosario: dict[str, dict[str, str]] = {}
        self.busqueda: list[dict[str, str]] = []

        # Estado por página
        self._slug = ""
        self._ultimo_ejercicio_id: str | None = None
        self._pendiente_hijitus: dict[str, Any] | None = None
        self._contador_codigo = 0
        self._en_solucion = False
        self._seccion_actual = ""

    def _verificar_tipo(self, nodo: dict[str, Any]) -> str:
        t = nodo.get("type")
        if t not in TIPOS_MDAST_CONOCIDOS:
            raise ValueError(
                f"Tipo MDAST desconocido en página {self._slug!r}: {t!r}. "
                "Actualizá exportar_hijitus.py y el contrato."
            )
        return str(t)

    def _copiar_imagen(self, url: str) -> str:
        nombre = url.lstrip("/")
        origen = self.public_dir / nombre
        if not origen.exists():
            # Fallback: buscar por basename
            base = Path(nombre).name
            cand = self.public_dir / base
            if cand.exists():
                origen = cand
                nombre = base
            else:
                raise FileNotFoundError(
                    f"Imagen {url!r} referenciada en {self._slug!r} no existe en {self.public_dir}"
                )
        self.figuras_dir.mkdir(parents=True, exist_ok=True)
        dest_nombre = Path(nombre).name
        shutil.copy2(origen, self.figuras_dir / dest_nombre)
        return f"figuras/{dest_nombre}"

    def _convertir_inline(self, nodos: list[dict[str, Any]]) -> list[dict[str, Any]]:
        out: list[dict[str, Any]] = []
        for n in nodos:
            t = self._verificar_tipo(n)
            if t == "text":
                val = str(n.get("value", ""))
                if val:
                    out.append({"tipo": "texto", "valor": val})
            elif t == "strong":
                out.append({"tipo": "negrita", "hijos": self._convertir_inline(n.get("children", []))})
            elif t == "emphasis":
                out.append({"tipo": "cursiva", "hijos": self._convertir_inline(n.get("children", []))})
            elif t == "inlineCode":
                out.append({"tipo": "codigoInline", "valor": str(n.get("value", ""))})
            elif t == "inlineMath":
                out.append({"tipo": "mateInline", "valor": str(n.get("value", ""))})
            elif t == "break":
                out.append({"tipo": "salto"})
            elif t == "footnoteReference":
                out.append({"tipo": "notaRef", "id": str(n.get("identifier") or n.get("label") or "1")})
            elif t == "captionNumber":
                hijos = self._convertir_inline(n.get("children", []))
                if hijos:
                    out.append({"tipo": "negrita", "hijos": hijos})
                    out.append({"tipo": "texto", "valor": " "})
            elif t == "link":
                href = str(n.get("url") or "")
                hijos = self._convertir_inline(n.get("children", []))
                item: dict[str, Any] = {"tipo": "enlace", "href": href, "hijos": hijos}
                m_ej = RE_BANCO_EJERCICIO.match(href)
                m_guia = RE_BANCO_GUIA.match(href)
                if m_ej:
                    item["banco"] = {
                        "clase": "ejercicio",
                        "raiz": BANCO_PREFIJO,
                        "ruta": f"{m_ej.group(1)}.md",
                        "id": m_ej.group(2),
                    }
                elif m_guia:
                    item["banco"] = {
                        "clase": "guia",
                        "raiz": BANCO_PREFIJO,
                        "id": m_guia.group(1),
                    }
                out.append(item)
            elif t == "crossReference":
                url = str(n.get("url") or "").strip("/")
                pagina = url if url else self._slug
                ancla = str(n.get("html_id") or n.get("identifier") or "")
                hijos = self._convertir_inline(n.get("children", []))
                if not hijos:
                    hijos = [{"tipo": "texto", "valor": str(n.get("label") or ancla)}]
                if pagina not in self.slugs_permitidos:
                    # Referencia hacia una página fuera del apunte en hijitus (ej. rúbrica/IA)
                    href = f"https://ingcom-unrn.github.io/apunte-ingreso/{pagina}"
                    if ancla:
                        href += f"#{ancla}"
                    out.append({"tipo": "enlace", "href": href, "hijos": hijos})
                else:
                    ref_nodo: dict[str, Any] = {
                        "tipo": "referencia",
                        "pagina": pagina,
                        "ancla": ancla,
                        "hijos": hijos,
                    }
                    if n.get("kind") == "definitionTerm" and n.get("identifier"):
                        ref_nodo["termino"] = str(n["identifier"])
                    out.append(ref_nodo)
            elif t == "comment":
                continue
            elif t == "image":
                # Imagen inline excepcional: emitir como texto alternativo
                out.append({"tipo": "texto", "valor": f"[{n.get('alt') or 'imagen'}]"})
            else:
                # Si aparece un contenedor inline inesperado, intentar aplanar hijos
                hijos = n.get("children")
                if isinstance(hijos, list):
                    out.extend(self._convertir_inline(hijos))
                else:
                    raise ValueError(
                        f"Nodo {t!r} no manejado en contexto inline en {self._slug!r}"
                    )
        return out

    def _convertir_bloques(self, nodos: list[dict[str, Any]]) -> list[dict[str, Any]]:
        out: list[dict[str, Any]] = []
        inline_buf: list[dict[str, Any]] = []

        def volcar_inline() -> None:
            if not inline_buf:
                return
            hijos = self._convertir_inline(inline_buf)
            inline_buf.clear()
            if hijos:
                out.append({"tipo": "parrafo", "hijos": hijos})

        for n in nodos:
            t = self._verificar_tipo(n)

            if t in TIPOS_INLINE_MDAST:
                inline_buf.append(n)
                continue

            volcar_inline()

            if t == "comment":
                val = str(n.get("value", ""))
                directiva = parsear_directiva_hijitus(val)
                if directiva is not None:
                    self._pendiente_hijitus = directiva
                continue

            if t in ("outputs",):
                # Salidas precalculadas de code-cell: hijitus corre el código en vivo.
                continue

            if t in ("root", "block", "glossary", "aside"):
                out.extend(self._convertir_bloques(n.get("children", [])))
                continue

            if t == "heading":
                self._pendiente_hijitus = None
                prof = int(n.get("depth", 2))
                hid = str(n.get("html_id") or n.get("identifier") or "")
                hijos = self._convertir_inline(n.get("children", []))
                if hid:
                    self._seccion_actual = hid
                item: dict[str, Any] = {
                    "tipo": "encabezado",
                    "profundidad": prof,
                    "hijos": hijos,
                }
                if hid:
                    item["id"] = hid
                out.append(item)
                continue

            if t == "paragraph":
                self._pendiente_hijitus = None
                # Un párrafo en MyST a veces envuelve una única imagen
                children = n.get("children", [])
                if len(children) == 1 and children[0].get("type") == "image":
                    out.extend(self._convertir_bloques(children))
                else:
                    hijos = self._convertir_inline(children)
                    if hijos:
                        out.append({"tipo": "parrafo", "hijos": hijos})
                continue

            if t == "code":
                lang = str(n.get("lang") or "").strip().lower()
                valor = str(n.get("value") or "")
                directiva = self._pendiente_hijitus
                self._pendiente_hijitus = None

                es_python = lang in LANGS_PYTHON
                if directiva and "modo" in directiva:
                    modo = directiva["modo"] if es_python else "fragmento"
                else:
                    modo = "ejecutable" if es_python else "fragmento"

                nodo_cod: dict[str, Any] = {
                    "tipo": "codigo",
                    "lang": "python" if es_python else lang,
                    "valor": valor,
                    "modo": modo,
                }
                if modo == "ejecutable":
                    self._contador_codigo += 1
                    pref = slug_seguro(self._seccion_actual)[:24] if self._seccion_actual else self._slug
                    nodo_cod["id"] = f"{pref}-{self._contador_codigo:02d}"
                    if directiva and "entrada" in directiva:
                        nodo_cod["entrada"] = directiva["entrada"]
                out.append(nodo_cod)
                continue

            # Cualquier otro bloque limpia la directiva pendiente
            self._pendiente_hijitus = None

            if t == "mermaid":
                valor = str(n.get("value") or "")
                src = renderizar_mermaid(
                    valor, self.cache_dir, self.figuras_dir, sin_mermaid=self.sin_mermaid
                )
                out.append({"tipo": "imagen", "src": src, "alt": "Diagrama"})
                continue

            if t == "image":
                src = self._copiar_imagen(str(n.get("url") or ""))
                alt = str(n.get("alt") or "")
                out.append({"tipo": "imagen", "src": src, "alt": alt})
                continue

            if t == "container":
                kind = n.get("kind")
                cid = str(n.get("html_id") or n.get("identifier") or "")
                children = n.get("children", [])
                if kind == "figure":
                    img_node = next((c for c in children if c.get("type") == "image"), None)
                    cap_node = next((c for c in children if c.get("type") == "caption"), None)
                    if img_node is not None:
                        src = self._copiar_imagen(str(img_node.get("url") or ""))
                        alt = str(img_node.get("alt") or "")
                        fig: dict[str, Any] = {"tipo": "imagen", "src": src, "alt": alt}
                        if cid:
                            fig["id"] = cid
                        if cap_node is not None:
                            pie = self._convertir_bloques(cap_node.get("children", []))
                            if pie:
                                fig["pie"] = pie
                        out.append(fig)
                    else:
                        out.extend(self._convertir_bloques(children))
                elif kind == "quote":
                    out.append({"tipo": "cita", "hijos": self._convertir_bloques(children)})
                else:
                    bloques = self._convertir_bloques(children)
                    if cid and bloques and "id" not in bloques[0]:
                        bloques[0]["id"] = cid
                    out.extend(bloques)
                continue

            if t == "caption":
                out.extend(self._convertir_bloques(n.get("children", [])))
                continue

            if t == "list":
                ordenada = bool(n.get("ordered", False))
                items = [
                    self._convertir_bloques(li.get("children", []))
                    for li in n.get("children", [])
                    if li.get("type") == "listItem"
                ]
                lista_n: dict[str, Any] = {
                    "tipo": "lista",
                    "ordenada": ordenada,
                    "items": items,
                }
                if ordenada and n.get("start") is not None and int(n["start"]) != 1:
                    lista_n["inicio"] = int(n["start"])
                lid = str(n.get("html_id") or n.get("identifier") or "")
                if lid:
                    lista_n["id"] = lid
                out.append(lista_n)
                continue

            if t == "listItem":
                out.extend(self._convertir_bloques(n.get("children", [])))
                continue

            if t == "blockquote":
                out.append({"tipo": "cita", "hijos": self._convertir_bloques(n.get("children", []))})
                continue

            if t == "thematicBreak":
                sep: dict[str, Any] = {"tipo": "separador"}
                sid = str(n.get("html_id") or n.get("identifier") or "")
                if sid:
                    sep["id"] = sid
                out.append(sep)
                continue

            if t == "table":
                filas: list[list[dict[str, Any]]] = []
                for row in n.get("children", []):
                    if row.get("type") != "tableRow":
                        continue
                    celdas: list[dict[str, Any]] = []
                    for cell in row.get("children", []):
                        if cell.get("type") != "tableCell":
                            continue
                        c_obj: dict[str, Any] = {
                            "hijos": self._convertir_inline(cell.get("children", []))
                        }
                        if cell.get("header"):
                            c_obj["cabecera"] = True
                        align = cell.get("align")
                        if align in ("left", "center", "right"):
                            c_obj["alineacion"] = align
                        celdas.append(c_obj)
                    filas.append(celdas)
                tab_n: dict[str, Any] = {"tipo": "tabla", "filas": filas}
                tid = str(n.get("html_id") or n.get("identifier") or "")
                if tid:
                    tab_n["id"] = tid
                out.append(tab_n)
                continue

            if t == "admonition":
                clase = str(n.get("kind") or "note")
                clases_css = str(n.get("class") or "").split()
                if "hijitus-estudiar" in clases_css:
                    # Enlace exclusivo del sitio estático para abrir en hijitus
                    continue
                desplegable = "dropdown" in clases_css
                children = n.get("children", [])
                titulo = None
                resto = []
                for c in children:
                    if c.get("type") == "admonitionTitle" and titulo is None:
                        titulo = self._convertir_inline(c.get("children", []))
                    else:
                        resto.append(c)
                av: dict[str, Any] = {
                    "tipo": "aviso",
                    "clase": clase,
                    "hijos": self._convertir_bloques(resto),
                }
                if titulo:
                    av["titulo"] = titulo
                if desplegable:
                    av["desplegable"] = True
                out.append(av)
                continue

            if t == "details":
                children = n.get("children", [])
                resumen: list[dict[str, Any]] = [{"tipo": "texto", "valor": "Detalles"}]
                resto = []
                for c in children:
                    if c.get("type") == "summary":
                        resumen = self._convertir_inline(c.get("children", []))
                    else:
                        resto.append(c)
                out.append(
                    {
                        "tipo": "desplegable",
                        "resumen": resumen,
                        "hijos": self._convertir_bloques(resto),
                    }
                )
                continue

            if t == "exercise":
                ej_id = str(n.get("html_id") or n.get("identifier") or n.get("label") or "")
                if not ej_id:
                    ej_id = f"{self._slug}-ej-{len(out) + 1}"
                self._ultimo_ejercicio_id = ej_id
                children = n.get("children", [])
                titulo = None
                resto = []
                for c in children:
                    if c.get("type") == "admonitionTitle" and titulo is None:
                        titulo = self._convertir_inline(c.get("children", []))
                    else:
                        resto.append(c)
                hijos_bloques = self._convertir_bloques(resto)
                enunciado_md = texto_plano_mdast(resto).strip()
                ej_n: dict[str, Any] = {
                    "tipo": "ejercicio",
                    "id": ej_id,
                    "hijos": hijos_bloques,
                }
                if n.get("enumerator"):
                    ej_n["numero"] = str(n["enumerator"])
                if titulo:
                    ej_n["titulo"] = titulo
                if enunciado_md:
                    ej_n["enunciadoTexto"] = enunciado_md
                out.append(ej_n)
                continue

            if t == "solution":
                children = n.get("children", [])
                titulo = None
                ej_ref = None
                resto = []
                for c in children:
                    if c.get("type") == "admonitionTitle" and titulo is None:
                        # Buscar crossReference al ejercicio dentro del título
                        for sub in c.get("children", []):
                            if sub.get("type") == "crossReference" and sub.get("identifier"):
                                ej_ref = str(sub["identifier"])
                        titulo = self._convertir_inline(c.get("children", []))
                    else:
                        resto.append(c)
                ej_id = ej_ref or self._ultimo_ejercicio_id or f"{self._slug}-ej"
                prev_en_sol = self._en_solucion
                self._en_solucion = True
                hijos_bloques = self._convertir_bloques(resto)
                self._en_solucion = prev_en_sol

                codigo_principal = self._extraer_codigo_principal(hijos_bloques)
                sol_n: dict[str, Any] = {
                    "tipo": "solucion",
                    "ejercicioId": ej_id,
                    "hijos": hijos_bloques,
                }
                if titulo:
                    sol_n["titulo"] = titulo
                if codigo_principal is not None:
                    sol_n["codigoPrincipal"] = codigo_principal
                out.append(sol_n)
                continue

            if t == "tabSet":
                pestanas = []
                for ti in n.get("children", []):
                    if ti.get("type") != "tabItem":
                        continue
                    pestanas.append(
                        {
                            "titulo": str(ti.get("title") or "Pestaña"),
                            "hijos": self._convertir_bloques(ti.get("children", [])),
                        }
                    )
                out.append({"tipo": "pestanas", "pestanas": pestanas})
                continue

            if t == "grid":
                tarjetas = []
                for ch in n.get("children", []):
                    ct = self._verificar_tipo(ch)
                    if ct == "card":
                        ct_titulo = None
                        ct_resto = []
                        for sub in ch.get("children", []):
                            if sub.get("type") == "cardTitle" and ct_titulo is None:
                                ct_titulo = self._convertir_inline(sub.get("children", []))
                            else:
                                ct_resto.append(sub)
                        tar: dict[str, Any] = {"hijos": self._convertir_bloques(ct_resto)}
                        if ct_titulo:
                            tar["titulo"] = ct_titulo
                        tarjetas.append(tar)
                    elif ct == "grid-item":
                        tarjetas.append({"hijos": self._convertir_bloques(ch.get("children", []))})
                    else:
                        tarjetas.append({"hijos": self._convertir_bloques([ch])})
                out.append({"tipo": "grilla", "tarjetas": tarjetas})
                continue

            if t == "card":
                ct_titulo = None
                ct_resto = []
                for sub in n.get("children", []):
                    if sub.get("type") == "cardTitle" and ct_titulo is None:
                        ct_titulo = self._convertir_inline(sub.get("children", []))
                    else:
                        ct_resto.append(sub)
                tar: dict[str, Any] = {"hijos": self._convertir_bloques(ct_resto)}
                if ct_titulo:
                    tar["titulo"] = ct_titulo
                out.append({"tipo": "grilla", "tarjetas": [tar]})
                continue

            if t == "definitionList":
                entradas = []
                children = n.get("children", [])
                i = 0
                while i < len(children):
                    ch = children[i]
                    if ch.get("type") == "definitionTerm":
                        term_id = str(ch.get("html_id") or ch.get("identifier") or "")
                        term_inline = self._convertir_inline(ch.get("children", []))
                        desc_bloques: list[dict[str, Any]] = []
                        i += 1
                        while i < len(children) and children[i].get("type") == "definitionDescription":
                            desc_bloques.extend(
                                self._convertir_bloques(children[i].get("children", []))
                            )
                            i += 1
                        ent: dict[str, Any] = {
                            "termino": term_inline,
                            "descripcion": desc_bloques,
                        }
                        if term_id:
                            ent["id"] = term_id
                            self.glosario[term_id] = {
                                "termino": texto_plano_contrato(term_inline),
                                "definicion": texto_plano_contrato(desc_bloques),
                                "pagina": self._slug,
                                "ancla": term_id,
                            }
                        entradas.append(ent)
                    else:
                        i += 1
                out.append({"tipo": "definiciones", "entradas": entradas})
                continue

            if t == "footnoteDefinition":
                fid = str(n.get("identifier") or n.get("label") or "1")
                out.append(
                    {
                        "tipo": "notaDef",
                        "id": fid,
                        "hijos": self._convertir_bloques(n.get("children", [])),
                    }
                )
                continue

            raise ValueError(f"Nodo bloque {t!r} no manejado en página {self._slug!r}")

        volcar_inline()
        return out

    def _extraer_codigo_principal(self, bloques: list[dict[str, Any]]) -> str | None:
        for b in bloques:
            if b.get("tipo") == "codigo" and b.get("lang") == "python":
                return str(b.get("valor", ""))
            if "hijos" in b and isinstance(b["hijos"], list):
                res = self._extraer_codigo_principal(b["hijos"])
                if res is not None:
                    return res
        return None

    def exportar_pagina(self, slug: str, titulo: str, grupo: str) -> dict[str, Any]:
        ruta_json = self.site_dir / "content" / f"{slug}.json"
        if not ruta_json.exists():
            raise FileNotFoundError(f"No existe {ruta_json}. Corré `myst build --html` antes.")
        raw = json.loads(ruta_json.read_text(encoding="utf-8"))

        self._slug = slug
        self._ultimo_ejercicio_id = None
        self._pendiente_hijitus = None
        self._contador_codigo = 0
        self._en_solucion = False
        self._seccion_actual = slug

        cuerpo = self._convertir_bloques([raw["mdast"]])

        # Extraer secciones (h2, h3) e índice de búsqueda por sección
        secciones: list[dict[str, Any]] = []
        sec_id_actual = ""
        sec_titulo_actual = titulo
        buffer_texto: list[str] = []

        def volcar_busqueda() -> None:
            txt = " ".join(" ".join(buffer_texto).split())
            if txt:
                self.busqueda.append(
                    {
                        "pagina": slug,
                        "ancla": sec_id_actual,
                        "titulo": sec_titulo_actual,
                        "texto": txt[:600],
                    }
                )
            buffer_texto.clear()

        for b in cuerpo:
            if b.get("tipo") == "encabezado":
                prof = int(b["profundidad"])
                t_txt = texto_plano_contrato(b["hijos"])
                hid = str(b.get("id") or slug_seguro(t_txt))
                b["id"] = hid
                if prof in (2, 3):
                    secciones.append({"id": hid, "titulo": t_txt, "profundidad": prof})
                    volcar_busqueda()
                    sec_id_actual = hid
                    sec_titulo_actual = t_txt
            else:
                buffer_texto.append(texto_plano_contrato([b]))
        volcar_busqueda()

        pagina = {
            "version": CONTRATO_VERSION,
            "slug": slug,
            "titulo": titulo,
            "grupo": grupo,
            "secciones": secciones,
            "cuerpo": cuerpo,
        }
        paginas_dir = self.salida_dir / "paginas"
        paginas_dir.mkdir(parents=True, exist_ok=True)
        (paginas_dir / f"{slug}.json").write_text(
            json.dumps(pagina, ensure_ascii=False, separators=(",", ":")),
            encoding="utf-8",
        )
        return {
            "slug": slug,
            "titulo": titulo,
            "grupo": grupo,
            "archivo": f"paginas/{slug}.json",
            "secciones": secciones,
        }


def descubrir_paginas(site_dir: Path, filtro_slugs: set[str] | None) -> list[tuple[str, str, str]]:
    cfg_path = site_dir / "config.json"
    if not cfg_path.exists():
        raise FileNotFoundError(f"No existe {cfg_path}. Ejecutá `myst build --html` primero.")
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    pages = cfg["projects"][0]["pages"]

    grupo_actual = ""
    resultado: list[tuple[str, str, str]] = []
    for p in pages:
        slug = p.get("slug")
        title = str(p.get("title") or "")
        level = int(p.get("level") or 0)
        if slug is None and level == 1:
            grupo_actual = title
            continue
        if not slug:
            continue
        if grupo_actual not in GRUPOS_INCLUIDOS:
            continue
        if filtro_slugs and slug not in filtro_slugs:
            continue
        resultado.append((str(slug), title, grupo_actual))
    return resultado


def validar_contrato(salida_dir: Path) -> list[str]:
    """Valida indice.json, paginas/*.json y existencia de figuras referenciadas."""
    errores: list[str] = []
    indice_path = salida_dir / "indice.json"
    if not indice_path.exists():
        return [f"Falta {indice_path}"]
    indice = json.loads(indice_path.read_text(encoding="utf-8"))
    if not re.match(r"^1\.[0-9]+$", str(indice.get("version", ""))):
        errores.append(f"Versión inválida en indice.json: {indice.get('version')!r}")
    for campo in ("paginas", "glosario", "busqueda"):
        if campo not in indice:
            errores.append(f"Falta campo {campo!r} en indice.json")

    slugs_validos = {p["slug"] for p in indice.get("paginas", [])}

    def check_inline(nodos: list[dict[str, Any]], ctx: str) -> None:
        tipos_ok = {
            "texto",
            "negrita",
            "cursiva",
            "codigoInline",
            "mateInline",
            "salto",
            "notaRef",
            "enlace",
            "referencia",
        }
        for n in nodos:
            t = n.get("tipo")
            if t not in tipos_ok:
                errores.append(f"{ctx}: tipo inline inválido {t!r}")
            if t == "referencia" and n.get("pagina") not in slugs_validos:
                errores.append(f"{ctx}: referencia a página inexistente {n.get('pagina')!r}")
            if "hijos" in n:
                check_inline(n["hijos"], ctx)

    def check_bloques(nodos: list[dict[str, Any]], ctx: str) -> None:
        tipos_ok = {
            "encabezado",
            "parrafo",
            "codigo",
            "imagen",
            "lista",
            "cita",
            "separador",
            "tabla",
            "aviso",
            "desplegable",
            "ejercicio",
            "solucion",
            "pestanas",
            "grilla",
            "definiciones",
            "notaDef",
        }
        for n in nodos:
            t = n.get("tipo")
            if t not in tipos_ok:
                errores.append(f"{ctx}: tipo bloque inválido {t!r}")
                continue
            if t == "imagen":
                src = str(n.get("src", ""))
                if not (salida_dir / src).exists():
                    errores.append(f"{ctx}: imagen faltante {src!r}")
                if "pie" in n:
                    check_bloques(n["pie"], ctx)
            elif t in ("encabezado", "parrafo"):
                check_inline(n.get("hijos", []), ctx)
            elif t == "codigo":
                if n.get("modo") not in ("ejecutable", "fragmento"):
                    errores.append(f"{ctx}: modo de código inválido {n.get('modo')!r}")
            elif t == "lista":
                for it in n.get("items", []):
                    check_bloques(it, ctx)
            elif t == "tabla":
                for fila in n.get("filas", []):
                    for celda in fila:
                        check_inline(celda.get("hijos", []), ctx)
            elif t in ("cita", "aviso", "desplegable", "ejercicio", "solucion", "notaDef"):
                if "titulo" in n:
                    check_inline(n["titulo"], ctx)
                if "resumen" in n:
                    check_inline(n["resumen"], ctx)
                check_bloques(n.get("hijos", []), ctx)
            elif t == "pestanas":
                for p in n.get("pestanas", []):
                    check_bloques(p.get("hijos", []), ctx)
            elif t == "grilla":
                for tar in n.get("tarjetas", []):
                    if "titulo" in tar:
                        check_inline(tar["titulo"], ctx)
                    check_bloques(tar.get("hijos", []), ctx)
            elif t == "definiciones":
                for ent in n.get("entradas", []):
                    check_inline(ent["termino"], ctx)
                    check_bloques(ent["descripcion"], ctx)

    for p_meta in indice.get("paginas", []):
        p_path = salida_dir / p_meta["archivo"]
        if not p_path.exists():
            errores.append(f"Falta página {p_path}")
            continue
        pag = json.loads(p_path.read_text(encoding="utf-8"))
        if pag.get("version") != indice.get("version"):
            errores.append(f"{p_meta['slug']}: versión inconsistente")
        check_bloques(pag.get("cuerpo", []), p_meta["slug"])

    return errores


def recolectar_ejemplos(bloques: list[dict[str, Any]]) -> list[dict[str, Any]]:
    res: list[dict[str, Any]] = []
    for b in bloques:
        t = b.get("tipo")
        if t == "codigo" and b.get("modo") == "ejecutable":
            res.append(b)
        elif t == "lista":
            for it in b.get("items", []):
                res.extend(recolectar_ejemplos(it))
        elif t == "pestanas":
            for p in b.get("pestanas", []):
                res.extend(recolectar_ejemplos(p.get("hijos", [])))
        elif t == "grilla":
            for tar in b.get("tarjetas", []):
                res.extend(recolectar_ejemplos(tar.get("hijos", [])))
        elif t == "definiciones":
            for ent in b.get("entradas", []):
                res.extend(recolectar_ejemplos(ent.get("descripcion", [])))
        elif "hijos" in b and isinstance(b["hijos"], list) and t not in ("encabezado", "parrafo"):
            res.extend(recolectar_ejemplos(b["hijos"]))
    return res


def verificar_ejemplos(salida_dir: Path, timeout_s: float = 5.0) -> tuple[int, list[str]]:
    """Ejecuta todos los bloques ejecutables con CPython y reporta fallos."""
    indice = json.loads((salida_dir / "indice.json").read_text(encoding="utf-8"))
    total = 0
    fallos: list[str] = []

    for p_meta in indice["paginas"]:
        pag = json.loads((salida_dir / p_meta["archivo"]).read_text(encoding="utf-8"))
        ejemplos = recolectar_ejemplos(pag["cuerpo"])
        for ej in ejemplos:
            total += 1
            codigo = ej["valor"]
            entrada = "\n".join(ej.get("entrada", [])) + ("\n" if ej.get("entrada") else "")
            try:
                proc = subprocess.run(
                    [sys.executable, "-c", codigo],
                    input=entrada,
                    capture_output=True,
                    text=True,
                    timeout=timeout_s,
                )
                if proc.returncode != 0:
                    primera_linea = codigo.splitlines()[0] if codigo else ""
                    err_linea = (proc.stderr.strip().splitlines() or ["error"])[-1]
                    fallos.append(
                        f"{p_meta['slug']}:{ej.get('id')} ({primera_linea!r}) -> {err_linea}"
                    )
            except subprocess.TimeoutExpired:
                fallos.append(f"{p_meta['slug']}:{ej.get('id')} -> TIMEOUT ({timeout_s}s)")
    return total, fallos


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Exporta el apunte MyST para hijitus.")
    parser.add_argument(
        "--site",
        type=Path,
        default=Path("_build/site"),
        help="Directorio _build/site generado por MyST (default: _build/site)",
    )
    parser.add_argument(
        "--salida",
        type=Path,
        default=Path("hijitus-apunte"),
        help="Directorio de salida (default: hijitus-apunte)",
    )
    parser.add_argument(
        "--cache-mermaid",
        type=Path,
        default=Path("_build/mermaid-cache"),
        help="Caché local de SVGs prerenderizados de mermaid",
    )
    parser.add_argument(
        "--capitulo",
        action="append",
        dest="capitulos",
        help="Exportar solo el/los slug(s) indicado(s)",
    )
    parser.add_argument(
        "--sin-mermaid",
        action="store_true",
        help="Fallar si falta un SVG de mermaid en caché en lugar de invocar mmdc",
    )
    parser.add_argument(
        "--validar",
        action="store_true",
        help="Validar la salida contra el contrato",
    )
    parser.add_argument(
        "--verificar-ejemplos",
        action="store_true",
        help="Ejecutar todos los bloques ejecutables con CPython",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=5.0,
        help="Timeout por ejemplo en segundos (default: 5.0)",
    )
    args = parser.parse_args(argv)

    filtro = set(args.capitulos) if args.capitulos else None
    paginas_meta = descubrir_paginas(args.site, filtro)
    if not paginas_meta:
        print("Error: no se encontraron páginas para exportar.", file=sys.stderr)
        return 1

    if args.salida.exists():
        shutil.rmtree(args.salida)
    args.salida.mkdir(parents=True, exist_ok=True)

    slugs_permitidos = {slug for slug, _, _ in paginas_meta}
    exp = Exportador(
        site_dir=args.site,
        salida_dir=args.salida,
        cache_dir=args.cache_dir if hasattr(args, "cache_dir") else args.cache_mermaid,
        slugs_permitidos=slugs_permitidos,
        sin_mermaid=args.sin_mermaid,
    )

    paginas_indice = [
        exp.exportar_pagina(slug, titulo, grupo) for slug, titulo, grupo in paginas_meta
    ]
    indice = {
        "version": CONTRATO_VERSION,
        "generado": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "paginas": paginas_indice,
        "glosario": exp.glosario,
        "busqueda": exp.busqueda,
    }
    (args.salida / "indice.json").write_text(
        json.dumps(indice, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    print(
        f"Exportadas {len(paginas_indice)} páginas, {len(exp.glosario)} términos de glosario, "
        f"{len(exp.busqueda)} entradas de búsqueda en {args.salida}/"
    )

    if args.validar:
        errores = validar_contrato(args.salida)
        if errores:
            print(f"Validación falló con {len(errores)} errores:", file=sys.stderr)
            for e in errores[:30]:
                print(f"  - {e}", file=sys.stderr)
            return 1
        print("Validación de contrato: OK")

    if args.verificar_ejemplos:
        total, fallos = verificar_ejemplos(args.salida, timeout_s=args.timeout)
        print(f"Ejemplos verificados con CPython: {total - len(fallos)}/{total} OK")
        if fallos:
            print(f"Fallos ({len(fallos)}):", file=sys.stderr)
            for f in fallos:
                print(f"  - {f}", file=sys.stderr)
            return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
