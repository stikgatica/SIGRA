"""Carga, consulta y verificación de la Matriz Q y Microhabilidades de SIGRA.

Lee directamente `data/curriculo/microhabilidades.json` y `data/curriculo/matriz_q.json`,
que descomponen los 182 OA oficiales del currículo chileno (1.º a 8.º básico) en
microhabilidades observables y las vinculan con las 364 preguntas diagnósticas.
"""

from __future__ import annotations

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RUTA_MICROHABILIDADES = BASE_DIR / "data" / "curriculo" / "microhabilidades.json"
RUTA_MATRIZ_Q = BASE_DIR / "data" / "curriculo" / "matriz_q.json"


def _cargar_json(ruta: Path) -> dict:
    """Lee un archivo JSON UTF-8 y valida su existencia."""
    if not ruta.exists():
        raise FileNotFoundError(f"No se encontró el archivo requerido: {ruta}")
    return json.loads(ruta.read_text(encoding="utf-8"))


_DATOS_MICROHABILIDADES = _cargar_json(RUTA_MICROHABILIDADES)
_DATOS_MATRIZ_Q = _cargar_json(RUTA_MATRIZ_Q)

# Catálogo de microhabilidades indexado por su identificador (ej. "MH-MA05-04-1").
MICROHABILIDADES: dict[str, dict] = {
    str(mh_id): dict(ficha)
    for mh_id, ficha in _DATOS_MICROHABILIDADES.get("microhabilidades", {}).items()
    if isinstance(ficha, dict)
}

# Índice auxiliar de códigos de microhabilidades agrupados por OA.
_MICROHABILIDADES_POR_OA: dict[str, list[str]] = {
    str(codigo_oa): [str(mh_id) for mh_id in ids]
    for codigo_oa, ids in _DATOS_MICROHABILIDADES.get("microhabilidades_por_oa", {}).items()
    if isinstance(ids, list)
}

# Matriz Q diagnóstica indexada por `pregunta_id` (ej. "P-MA05-04-A").
MATRIZ_Q: dict[str, dict] = {
    str(pregunta_id): dict(fila)
    for pregunta_id, fila in _DATOS_MATRIZ_Q.get("preguntas", {}).items()
    if isinstance(fila, dict)
}


def verificar_grafo_microhabilidades_sin_ciclos() -> bool:
    """Verifica mediante DFS que el grafo de microhabilidades sea acíclico (DAG).

    Construye la adyacencia dirigida desde prerrequisitos hacia posteriores usando
    tanto `microhabilidades_posteriores` como `microhabilidades_previas` para
    detectar cualquier ciclo en el grafo.
    """
    adyacencia: dict[str, set[str]] = {mh_id: set() for mh_id in MICROHABILIDADES}

    for mh_id, ficha in MICROHABILIDADES.items():
        for posterior in ficha.get("microhabilidades_posteriores") or []:
            if posterior in MICROHABILIDADES:
                adyacencia[mh_id].add(posterior)
        for previa in ficha.get("microhabilidades_previas") or []:
            if previa in MICROHABILIDADES:
                adyacencia[previa].add(mh_id)

    # Estados DFS: 0 = no visitado, 1 = en pila actual, 2 = completamente explorado.
    estado: dict[str, int] = {mh_id: 0 for mh_id in MICROHABILIDADES}

    def _tiene_ciclo(nodo: str) -> bool:
        estado[nodo] = 1
        for vecino in adyacencia[nodo]:
            if estado[vecino] == 1:
                return True
            if estado[vecino] == 0 and _tiene_ciclo(vecino):
                return True
        estado[nodo] = 2
        return False

    for mh_id in MICROHABILIDADES:
        if estado[mh_id] == 0 and _tiene_ciclo(mh_id):
            return False
    return True


# Metadatos de resumen consolidados de la Matriz Q y el catálogo de microhabilidades.
RESUMEN_MATRIZ_Q: dict = {
    "version": str(_DATOS_MATRIZ_Q.get("version", "1.0")),
    "nombre": str(_DATOS_MATRIZ_Q.get("nombre", "Matriz Q Diagnóstica SIGRA")),
    "fuente_oficial": str(_DATOS_MATRIZ_Q.get("fuente_oficial", "")),
    "total_oas": int(_DATOS_MICROHABILIDADES.get("resumen", {}).get("total_oas", len(_MICROHABILIDADES_POR_OA))),
    "total_microhabilidades": len(MICROHABILIDADES),
    "total_preguntas": len(MATRIZ_Q),
    "preguntas_individuales": int(_DATOS_MATRIZ_Q.get("preguntas_individuales", 0)),
    "preguntas_integradas": int(_DATOS_MATRIZ_Q.get("preguntas_integradas", 0)),
    "nodos_basales": sum(1 for mh in MICROHABILIDADES.values() if mh.get("es_nodo_basal")),
    "grafo_microhabilidades_sin_ciclos": verificar_grafo_microhabilidades_sin_ciclos(),
    "distribucion_complejidad": dict(_DATOS_MATRIZ_Q.get("distribucion_complejidad", {})),
    "distribucion_por_tipo": dict(
        _DATOS_MICROHABILIDADES.get("resumen", {}).get("distribucion_por_tipo", {})
    ),
}


def obtener_microhabilidad(mh_id: str) -> dict:
    """Devuelve la ficha completa de una microhabilidad por su identificador."""
    if mh_id not in MICROHABILIDADES:
        raise KeyError(f"Microhabilidad no registrada en el catálogo: {mh_id}")
    return dict(MICROHABILIDADES[mh_id])


def obtener_microhabilidades_por_oa(codigo_oa: str) -> list[dict]:
    """Devuelve en orden las microhabilidades asociadas a un OA oficial."""
    ids = _MICROHABILIDADES_POR_OA.get(codigo_oa)
    if ids is not None:
        return [dict(MICROHABILIDADES[mh_id]) for mh_id in ids if mh_id in MICROHABILIDADES]

    # Respaldo si el índice auxiliar no contiene el OA pero existen fichas declaradas.
    encontradas = [
        dict(ficha)
        for ficha in MICROHABILIDADES.values()
        if ficha.get("oa") == codigo_oa
    ]
    encontradas.sort(key=lambda item: str(item.get("id", "")))
    return encontradas


def obtener_fila_matriz_q(pregunta_id: str) -> dict | None:
    """Devuelve la fila de la Matriz Q para `pregunta_id`, o `None` si no existe."""
    fila = MATRIZ_Q.get(pregunta_id)
    return dict(fila) if fila is not None else None


def obtener_microhabilidades_de_pregunta(pregunta_id: str) -> list[str]:
    """Devuelve la lista de IDs de microhabilidades requeridas por una pregunta."""
    fila = MATRIZ_Q.get(pregunta_id)
    if fila is None:
        return []
    requeridas = fila.get("microhabilidades_requeridas")
    if isinstance(requeridas, list):
        return [str(mh_id) for mh_id in requeridas]
    vector_q = fila.get("vector_q")
    if isinstance(vector_q, dict):
        return [str(mh_id) for mh_id, peso in vector_q.items() if peso]
    return []


def obtener_resumen_matriz_q(
    curso: int | None = None,
    oa: str | None = None,
) -> dict:
    """Construye el resumen de la Matriz Q (global o filtrado por curso y/u OA).

    Pensado para alimentar directamente el endpoint `GET /matriz-q`.
    """
    if curso is not None and not (1 <= int(curso) <= 8):
        raise ValueError(f"Curso fuera de rango (debe ser 1 a 8): {curso}")

    curso_filtro = int(curso) if curso is not None else None
    oa_filtro = oa.strip() if isinstance(oa, str) and oa.strip() else None

    if curso_filtro is None and oa_filtro is None:
        return {
            **RESUMEN_MATRIZ_Q,
            "filtros": {"curso": None, "oa": None},
        }

    mhs_filtradas = [
        dict(mh)
        for mh in MICROHABILIDADES.values()
        if (curso_filtro is None or int(mh.get("curso", 0)) == curso_filtro)
        and (oa_filtro is None or mh.get("oa") == oa_filtro)
    ]
    mhs_filtradas.sort(key=lambda item: (int(item.get("curso", 0)), str(item.get("oa", "")), str(item.get("id", ""))))

    preguntas_filtradas = [
        fila
        for fila in MATRIZ_Q.values()
        if (curso_filtro is None or int(fila.get("curso", 0)) == curso_filtro)
        and (oa_filtro is None or fila.get("oa") == oa_filtro)
    ]
    preguntas_filtradas.sort(
        key=lambda item: (int(item.get("curso", 0)), str(item.get("oa", "")), str(item.get("pregunta_id", "")))
    )

    distribucion_complejidad: dict[str, int] = {}
    preguntas_individuales = 0
    preguntas_integradas = 0
    preguntas_resumen: list[dict] = []

    for fila in preguntas_filtradas:
        nivel = str(fila.get("nivel_complejidad", 1))
        distribucion_complejidad[nivel] = distribucion_complejidad.get(nivel, 0) + 1

        mhs_req = list(fila.get("microhabilidades_requeridas") or [])
        if len(mhs_req) <= 1:
            preguntas_individuales += 1
        else:
            preguntas_integradas += 1

        preguntas_resumen.append(
            {
                "pregunta_id": fila.get("pregunta_id"),
                "oa": fila.get("oa"),
                "curso": fila.get("curso"),
                "variante": fila.get("variante"),
                "familia_id": fila.get("familia_id"),
                "subcampo": fila.get("subcampo"),
                "nivel_complejidad": fila.get("nivel_complejidad"),
                "microhabilidades_requeridas": mhs_req,
                "vector_q": dict(fila.get("vector_q") or {}),
            }
        )

    distribucion_por_tipo: dict[str, int] = {}
    for mh in mhs_filtradas:
        tipo = str(mh.get("tipo_habilidad", "sin_clasificar"))
        distribucion_por_tipo[tipo] = distribucion_por_tipo.get(tipo, 0) + 1

    oas_unicos = sorted({str(mh.get("oa", "")) for mh in mhs_filtradas if mh.get("oa")})

    return {
        "version": RESUMEN_MATRIZ_Q["version"],
        "nombre": RESUMEN_MATRIZ_Q["nombre"],
        "fuente_oficial": RESUMEN_MATRIZ_Q["fuente_oficial"],
        "filtros": {"curso": curso_filtro, "oa": oa_filtro},
        "total_oas": len(oas_unicos),
        "total_microhabilidades": len(mhs_filtradas),
        "total_preguntas": len(preguntas_resumen),
        "preguntas_individuales": preguntas_individuales,
        "preguntas_integradas": preguntas_integradas,
        "nodos_basales": sum(1 for mh in mhs_filtradas if mh.get("es_nodo_basal")),
        "grafo_microhabilidades_sin_ciclos": RESUMEN_MATRIZ_Q["grafo_microhabilidades_sin_ciclos"],
        "distribucion_complejidad": dict(sorted(distribucion_complejidad.items())),
        "distribucion_por_tipo": distribucion_por_tipo,
        "microhabilidades": mhs_filtradas,
        "preguntas": preguntas_resumen,
    }
