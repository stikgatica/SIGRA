"""Gestión del corpus matemático (temas + guías 1.º-8.º), metadatos y Chroma incremental."""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import unicodedata
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CORPUS_POR_DEFECTO = BASE_DIR / "data" / "corpus"
INDICE_POR_DEFECTO = BASE_DIR / "vectorstore"
MODELO_EMBEDDING_POR_DEFECTO = "models/gemini-embedding-001"

CATALOGO_TEMAS = [
    {
        "archivo": "operaciones_basicas.md",
        "titulo": "Operaciones básicas (suma, resta, multiplicación y división)",
        "cursos_sugeridos": "1.º a 4.º básico",
        "palabras_clave": {
            "suma", "sumar", "adicion", "reserva", "resta", "restar", "canje",
            "multiplicacion", "multiplicar", "division", "dividir", "operacion", "operaciones",
        },
    },
    {
        "archivo": "perimetro_y_area.md",
        "titulo": "Perímetro y área de cuadrados y rectángulos",
        "cursos_sugeridos": "3.º a 6.º básico",
        "palabras_clave": {
            "perimetro", "area", "rectangulo", "cuadrado", "lados", "largo", "ancho", "superficie", "contorno",
        },
    },
    {
        "archivo": "fracciones_equivalentes.md",
        "titulo": "Fracciones equivalentes, amplificación y simplificación",
        "cursos_sugeridos": "4.º a 6.º básico",
        "palabras_clave": {
            "fraccion", "fracciones", "equivalente", "equivalentes", "numerador",
            "denominador", "amplificar", "amplificacion", "simplificar", "simplificacion",
        },
    },
    {
        "archivo": "promedio_aritmetico.md",
        "titulo": "Promedio o media aritmética",
        "cursos_sugeridos": "5.º a 8.º básico",
        "palabras_clave": {
            "promedio", "media", "aritmetica", "notas", "datos", "promediar",
        },
    },
    {
        "archivo": "razones_y_porcentajes.md",
        "titulo": "Razones, proporciones simples y porcentajes",
        "cursos_sugeridos": "6.º a 8.º básico",
        "palabras_clave": {
            "razon", "razones", "porcentaje", "porcentajes", "ciento", "proporcion",
        },
    },
    {
        "archivo": "ecuaciones_primer_grado.md",
        "titulo": "Ecuaciones de primer grado con una incógnita",
        "cursos_sugeridos": "7.º a 8.º básico",
        "palabras_clave": {
            "ecuacion", "ecuaciones", "incognita", "despejar", "despeje", "balanza", "lineal",
        },
    },
]


def normalizar_texto(texto: str) -> str:
    """Pasa a minúsculas y quita tildes para facilitar comparaciones consistentes."""
    sin_tildes = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in sin_tildes if unicodedata.category(c) != "Mn")


def obtener_carpeta_corpus() -> Path:
    """Devuelve la carpeta del corpus configurada por entorno o la ruta por defecto."""
    ruta = os.getenv("SIGRA_CORPUS_DIR")
    return Path(ruta) if ruta else CORPUS_POR_DEFECTO


def obtener_carpeta_indice() -> Path:
    """Devuelve la carpeta del índice Chroma configurada por entorno o la ruta por defecto."""
    ruta = os.getenv("SIGRA_INDICE_DIR")
    return Path(ruta) if ruta else INDICE_POR_DEFECTO


def extraer_metadatos_frontmatter(contenido: str) -> tuple[dict, str]:
    """Extrae metadatos simples `clave: valor` entre líneas `---` al inicio de un Markdown."""
    if not contenido.startswith("---"):
        return {}, contenido
    partes = contenido.split("---", 2)
    if len(partes) < 3:
        return {}, contenido

    meta: dict = {}
    for linea in partes[1].splitlines():
        if ":" not in linea:
            continue
        clave, valor = linea.split(":", 1)
        clave = clave.strip().lower()
        valor = valor.strip()
        if clave == "curso" and valor.isdigit():
            meta["curso"] = int(valor)
        else:
            meta[clave] = valor
    return meta, partes[2].strip()


def cargar_documentos_corpus(carpeta: Path | None = None, incluir_niveles: bool = True) -> list[dict]:
    """Lee archivos .md del corpus base y, si existe, las guías pedagógicas de 1.º a 8.º."""
    origen = carpeta or obtener_carpeta_corpus()
    if not origen.exists():
        return []

    archivos = sorted(origen.glob("*.md"))
    carpeta_niveles = origen / "niveles"
    if incluir_niveles and carpeta_niveles.exists():
        archivos.extend(sorted(carpeta_niveles.glob("*.md")))

    documentos: list[dict] = []
    for archivo in archivos:
        crudo = archivo.read_text(encoding="utf-8").strip()
        if not crudo:
            continue
        meta, cuerpo = extraer_metadatos_frontmatter(crudo)
        firma = hashlib.sha256(crudo.encode("utf-8")).hexdigest()
        nombre_rel = (
            f"niveles/{archivo.name}"
            if archivo.parent.name == "niveles"
            else archivo.name
        )
        documentos.append(
            {
                "fuente": nombre_rel,
                "contenido": cuerpo,
                "firma": firma,
                "curso": meta.get("curso"),
                "ejes": meta.get("ejes", ""),
                "oas": meta.get("oas", ""),
            }
        )
    return documentos


def dividir_texto_simple(texto: str, tamano: int = 900, solape: int = 100) -> list[str]:
    """Divide un documento en fragmentos manejables respetando párrafos cuando es posible."""
    parrafos = [p.strip() for p in re.split(r"\n\s*\n", texto) if p.strip()]
    fragmentos: list[str] = []
    actual = ""

    for parrafo in parrafos:
        if len(actual) + len(parrafo) + 2 <= tamano:
            actual = f"{actual}\n\n{parrafo}".strip()
        else:
            if actual:
                fragmentos.append(actual)
            if len(parrafo) <= tamano:
                actual = parrafo
            else:
                inicio = 0
                paso = max(1, tamano - solape)
                while inicio < len(parrafo):
                    fragmentos.append(parrafo[inicio : inicio + tamano].strip())
                    inicio += paso
                actual = ""

    if actual:
        fragmentos.append(actual)
    return fragmentos


def preparar_chunks(carpeta: Path | None = None, incluir_niveles: bool = True) -> list[dict]:
    """Genera fragmentos numerados con metadatos de fuente, curso, OA y firma SHA-256."""
    documentos = cargar_documentos_corpus(carpeta, incluir_niveles=incluir_niveles)
    chunks: list[dict] = []

    for doc in documentos:
        partes = dividir_texto_simple(doc["contenido"])
        for indice, parte in enumerate(partes, start=1):
            chunks.append(
                {
                    "id": f"sigra-{doc['fuente'].replace('/', '_')}-{indice:03d}",
                    "fuente": doc["fuente"],
                    "firma": doc["firma"],
                    "curso": doc.get("curso"),
                    "ejes": doc.get("ejes", ""),
                    "oas": doc.get("oas", ""),
                    "contenido": parte,
                }
            )
    return chunks


def formatear_contexto(fragmentos: list[dict]) -> tuple[str, dict[int, str]]:
    """Numera los fragmentos como [1], [2]... y devuelve el mapa índice -> archivo fuente."""
    bloques: list[str] = []
    citas: dict[int, str] = {}
    for numero, frag in enumerate(fragmentos, start=1):
        fuente = str(frag.get("fuente", "desconocido"))
        contenido = str(frag.get("contenido", "")).strip()
        citas[numero] = fuente
        bloques.append(f"[{numero}] ({fuente})\n{contenido}")
    return "\n\n".join(bloques), citas


def recuperar_simulado(
    pregunta: str,
    carpeta: Path | None = None,
    k: int = 3,
    curso: int | None = None,
    oa: str | None = None,
) -> list[dict]:
    """Recupera fragmentos reales del corpus con soporte de filtrado por curso y OA."""
    palabras_pregunta = set(re.findall(r"[a-z0-9]{3,}", normalizar_texto(pregunta)))
    if not palabras_pregunta and not oa:
        return []

    mapa_claves = {item["archivo"]: item["palabras_clave"] for item in CATALOGO_TEMAS}
    chunks = preparar_chunks(carpeta, incluir_niveles=True)
    puntuados: list[tuple[int, dict]] = []
    oa_norm = normalizar_texto(oa) if oa else ""

    for chunk in chunks:
        # Si se solicita un OA específico, priorizamos los documentos que lo cubren.
        if oa_norm and oa_norm not in normalizar_texto(chunk.get("oas", "")) and oa_norm not in normalizar_texto(chunk["contenido"]):
            continue
        if curso is not None and chunk.get("curso") is not None and chunk["curso"] != curso:
            # Si hay filtro de curso y el fragmento pertenece a otra guía de nivel, lo omitimos.
            continue

        claves_tema = mapa_claves.get(chunk["fuente"], set())
        palabras_chunk = set(re.findall(r"[a-z0-9]{3,}", normalizar_texto(chunk["contenido"])))
        coincidencias_tema = len(palabras_pregunta & claves_tema)
        coincidencias_texto = len(palabras_pregunta & palabras_chunk)
        bono_oa = 5 if (oa_norm and oa_norm in normalizar_texto(chunk["contenido"])) else 0
        bono_curso = 2 if (curso is not None and chunk.get("curso") == curso) else 0
        puntaje = coincidencias_tema * 3 + coincidencias_texto + bono_oa + bono_curso

        if bono_oa > 0 or coincidencias_tema >= 1 or coincidencias_texto >= 2:
            puntuados.append((puntaje, chunk))

    puntuados.sort(key=lambda item: item[0], reverse=True)
    return [chunk for _, chunk in puntuados[:k]]


def asegurar_indice(
    corpus_dir: Path | None = None,
    indice_dir: Path | None = None,
    modelo_embedding: str | None = None,
):
    """Abre o crea el índice Chroma y lo sincroniza incrementalmente por firma SHA-256."""
    from langchain_chroma import Chroma
    from langchain_core.documents import Document
    from langchain_google_genai import GoogleGenerativeAIEmbeddings

    carpeta_corpus = corpus_dir or obtener_carpeta_corpus()
    carpeta_indice = indice_dir or obtener_carpeta_indice()
    carpeta_indice.mkdir(parents=True, exist_ok=True)
    modelo = modelo_embedding or os.getenv("GEMINI_EMBEDDING_MODEL", MODELO_EMBEDDING_POR_DEFECTO)

    embeddings = GoogleGenerativeAIEmbeddings(model=modelo)
    store = Chroma(
        collection_name="sigra_corpus_v2",
        persist_directory=str(carpeta_indice),
        embedding_function=embeddings,
    )

    chunks = preparar_chunks(carpeta_corpus, incluir_niveles=True)
    firmas_actuales = {c["fuente"]: c["firma"] for c in chunks}

    existentes = store.get(include=["metadatas"])
    firmas_indice: dict[str, str] = {}
    for meta in existentes.get("metadatas") or []:
        if isinstance(meta, dict) and "fuente" in meta and "firma" in meta:
            firmas_indice[str(meta["fuente"])] = str(meta["firma"])

    for fuente, firma in firmas_indice.items():
        if firmas_actuales.get(fuente) != firma:
            store.delete(where={"fuente": fuente})

    chunks_nuevos = [c for c in chunks if firmas_indice.get(c["fuente"]) != c["firma"]]
    if chunks_nuevos:
        documentos_lc = [
            Document(
                page_content=c["contenido"],
                metadata={
                    "fuente": c["fuente"],
                    "firma": c["firma"],
                    "chunk_id": c["id"],
                    "curso": int(c["curso"]) if c.get("curso") is not None else 0,
                    "ejes": str(c.get("ejes", "")),
                    "oas": str(c.get("oas", "")),
                },
            )
            for c in chunks_nuevos
        ]
        # Insertamos en lotes pequeños para evitar ráfagas contra el límite por minuto de embeddings.
        tamano_lote = 50
        ids_nuevos = [c["id"] for c in chunks_nuevos]
        for inicio_lote in range(0, len(documentos_lc), tamano_lote):
            store.add_documents(
                documents=documentos_lc[inicio_lote : inicio_lote + tamano_lote],
                ids=ids_nuevos[inicio_lote : inicio_lote + tamano_lote],
            )

    return store


def recuperar_chroma(store, pregunta: str, k: int = 3, curso: int | None = None) -> list[dict]:
    """Consulta el índice Chroma usando un retriever de LangChain con filtro opcional por `curso`."""
    search_kwargs: dict = {"k": k}
    if curso is not None:
        search_kwargs["filter"] = {"curso": curso}

    # Usamos el retriever oficial de LangChain (R2/R3) sobre el almacén Chroma.
    retriever = store.as_retriever(search_kwargs=search_kwargs)
    docs = retriever.invoke(pregunta)
    if not docs and curso is not None:
        # Si no hay coincidencia exacta con filtro de curso, buscamos sin filtro para permitir apoyo de cursos previos.
        retriever_sin_filtro = store.as_retriever(search_kwargs={"k": k})
        docs = retriever_sin_filtro.invoke(pregunta)
    return [
        {
            "fuente": str(doc.metadata.get("fuente", "desconocido")),
            "contenido": doc.page_content,
            "firma": str(doc.metadata.get("firma", "")),
            "curso": doc.metadata.get("curso"),
            "oas": doc.metadata.get("oas", ""),
        }
        for doc in docs
    ]


def _cli() -> None:
    """Permite listar, indexar o buscar en el corpus: python -m sigra.rag listar|indexar|buscar."""
    parser = argparse.ArgumentParser(description="Utilidad de corpus e índice de SIGRA 2.0")
    parser.add_argument("accion", choices=["listar", "indexar", "buscar"], help="Acción a ejecutar")
    parser.add_argument("consulta", nargs="?", default="", help="Texto a buscar (solo para 'buscar')")
    parser.add_argument("--k", type=int, default=3, help="Cantidad de chunks a recuperar (default: 3)")
    parser.add_argument("--curso", type=int, default=None, help="Filtro opcional de curso (1..8)")
    args = parser.parse_args()

    if args.accion == "listar":
        docs = cargar_documentos_corpus(incluir_niveles=True)
        chunks = preparar_chunks(incluir_niveles=True)
        print(f"Documentos en corpus (temas + 8 niveles): {len(docs)}, fragmentos: {len(chunks)}")
        return

    from dotenv import load_dotenv

    load_dotenv()

    if args.accion == "buscar":
        consulta = args.consulta.strip()
        if not consulta:
            raise SystemExit('Uso: python -m sigra.rag buscar "fracciones equivalentes"')
        modo = os.getenv("SIGRA_MODO", "simulado").strip().lower()
        if modo == "real" and (os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")):
            try:
                store = asegurar_indice()
                resultados = recuperar_chroma(store, consulta, k=args.k, curso=args.curso)
                origen = "Chroma (retriever vectorial)"
            except Exception:
                resultados = recuperar_simulado(consulta, k=args.k, curso=args.curso)
                origen = "Corpus local (respaldo)"
        else:
            resultados = recuperar_simulado(consulta, k=args.k, curso=args.curso)
            origen = "Corpus local (modo simulado)"

        print(f"Búsqueda en {origen} | Consulta: {consulta!r} | Chunks recuperados: {len(resultados)}")
        for i, chunk in enumerate(resultados, start=1):
            extracto = " ".join(chunk["contenido"].split())[:220]
            print(f"[{i}] ({chunk['fuente']}) {extracto}...")
        return

    if not (os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")):
        raise SystemExit("Error: define GEMINI_API_KEY antes de indexar con embeddings de Gemini.")

    store = asegurar_indice()
    total = len(store.get().get("ids") or [])
    print(f"Índice sincronizado correctamente. Fragmentos almacenados: {total}")


if __name__ == "__main__":
    _cli()
