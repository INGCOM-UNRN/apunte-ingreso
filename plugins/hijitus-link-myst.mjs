// hijitus-link-myst: agrega en las páginas del sitio estático un enlace
// «Estudiar esta sección en Hijitus» hacia https://ingcom-unrn.github.io/hijitus/#apunte=<slug>.

const HIJITUS_BASE = "https://ingcom-unrn.github.io/hijitus/";

const ARCHIVO_A_SLUG = {
  "0_primeros_pasos.md": "primeros-pasos",
  "1_fundamentos.md": "fundamentos",
  "2_condicionales.md": "condicionales",
  "3_lazos.md": "lazos",
  "4_estructuras.md": "estructuras",
  "5_funciones.md": "funciones",
  "6_como_pensar.md": "como-pensar",
  "A_hijitus.md": "a-hijitus",
  "B_fstrings.md": "b-fstrings",
  "C_diccionarios.md": "c-diccionarios",
  "D_excepciones.md": "d-excepciones",
  "E_descomposicion.md": "e-descomposicion",
  "F_referencia.md": "f-referencia",
  "G_estilo.md": "g-estilo",
};

function slugDesdeArchivo(filePath) {
  if (typeof filePath !== "string") return null;
  const base = filePath.replace(/\\/g, "/").split("/").pop();
  return (base && ARCHIVO_A_SLUG[base]) || null;
}

const transformacion = {
  name: "enlace-estudiar-en-hijitus",
  doc: "Agrega un enlace al principio de cada capítulo/apéndice para abrirlo en Hijitus.",
  stage: "document",
  plugin: (opts) => (arbol, vfile) => {
    const filePath = vfile?.path || vfile?.history?.[0] || opts?.file?.path;
    const slug = slugDesdeArchivo(filePath);
    if (!slug || !Array.isArray(arbol?.children)) return;

    const aviso = {
      type: "admonition",
      kind: "tip",
      class: "hijitus-estudiar",
      children: [
        {
          type: "admonitionTitle",
          children: [{ type: "text", value: "Estudiar con código en vivo" }],
        },
        {
          type: "paragraph",
          children: [
            {
              type: "link",
              url: `${HIJITUS_BASE}#apunte=${slug}`,
              children: [{ type: "text", value: "Estudiar esta sección en Hijitus" }],
            },
            {
              type: "text",
              value: " para ejecutar los ejemplos, depurar paso a paso y verlos en bloques.",
            },
          ],
        },
      ],
    };

    // Insertar al final del primer bloque o al inicio del árbol
    const primero = arbol.children[0];
    if (primero?.type === "block" && Array.isArray(primero.children)) {
      const idxH1 = primero.children.findIndex(
        (n) => n.type === "heading" && n.depth === 1
      );
      primero.children.splice(idxH1 >= 0 ? idxH1 + 1 : 0, 0, aviso);
    } else {
      const idxH1 = arbol.children.findIndex(
        (n) => n.type === "heading" && n.depth === 1
      );
      arbol.children.splice(idxH1 >= 0 ? idxH1 + 1 : 0, 0, aviso);
    }
  },
};

const plugin = {
  name: "hijitus-link-myst",
  transforms: [transformacion],
};

export default plugin;
