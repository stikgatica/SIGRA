"""Carga y consulta del Mapa de Progresión Curricular SIGRA (1.º a 8.º básico).

Lee directamente `data/curriculo/mapa_global.json`, consolidado con 182 OA oficiales,
6 Familias Diagnósticas SIGRA, 18 Subcampos y 364 preguntas diagnósticas verificables.
"""

from __future__ import annotations

from collections import deque
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RUTA_MAPA_GLOBAL = BASE_DIR / "data" / "curriculo" / "mapa_global.json"


def _cargar_mapa_global() -> dict:
    """Lee el mapa curricular global desde JSON UTF-8."""
    if not RUTA_MAPA_GLOBAL.exists():
        raise FileNotFoundError(
            f"No se encontró {RUTA_MAPA_GLOBAL}. Ejecuta: python scripts/construir_mapa_global.py"
        )
    return json.loads(RUTA_MAPA_GLOBAL.read_text(encoding="utf-8"))


def _normalizar_familias_sigra(raw_familias: dict | list) -> dict[str, dict]:
    """Indexa las 6 Familias Diagnósticas SIGRA por su identificador (`id`)."""
    if isinstance(raw_familias, dict):
        return {str(k): dict(v) for k, v in raw_familias.items() if isinstance(v, dict)}
    if isinstance(raw_familias, list):
        return {
            str(fam["id"]): dict(fam)
            for fam in raw_familias
            if isinstance(fam, dict) and fam.get("id")
        }
    return {}


_DATOS_GLOBALES = _cargar_mapa_global()

# Metadatos oficiales del Mapa de Progresión Curricular SIGRA.
NOMBRE_MAPA: str = str(
    _DATOS_GLOBALES.get("nombre_mapa", "Mapa de Progresión Curricular SIGRA")
)
EJES_OFICIALES_MINEDUC: list[str] = list(
    _DATOS_GLOBALES.get("ejes_oficiales_mineduc", [])
)
HABILIDADES_TRANSVERSALES_MINEDUC: list[str] = list(
    _DATOS_GLOBALES.get("habilidades_transversales_mineduc", [])
)

# Diccionario de los OA oficiales (182 nodos consolidados) indexados por su código (ej. "MA05 OA 09").
MAPA_CURRICULAR: dict[str, dict] = _DATOS_GLOBALES["oas"]

# Las 6 Familias Diagnósticas SIGRA indexadas por su identificador.
FAMILIAS_SIGRA: dict[str, dict] = _normalizar_familias_sigra(
    _DATOS_GLOBALES.get("familias_sigra", {})
)

# Rutas de entrada al comienzo del año escolar para cada curso (1..8).
RUTAS_ENTRADA_POR_CURSO: dict[int, list[str]] = {
    int(curso): list(oas)
    for curso, oas in _DATOS_GLOBALES["rutas_entrada_por_curso"].items()
}


def obtener_oa(codigo: str) -> dict:
    """Devuelve la ficha curricular completa de un OA por su código oficial."""
    if codigo not in MAPA_CURRICULAR:
        raise KeyError(f"OA no registrado en el mapa curricular: {codigo}")
    return MAPA_CURRICULAR[codigo]


def obtener_oas_de_entrada(curso: int) -> list[str]:
    """Devuelve los OA de entrada para iniciar el diagnóstico de un curso (1..8)."""
    if curso not in RUTAS_ENTRADA_POR_CURSO:
        raise ValueError(f"Curso fuera de rango (debe ser 1 a 8): {curso}")
    return list(RUTAS_ENTRADA_POR_CURSO[curso])


def obtener_previos_indispensables(codigo: str) -> list[str]:
    """Devuelve los OA previos indispensables de un OA."""
    ficha = obtener_oa(codigo)
    return list(ficha.get("oa_previos_indispensables") or ficha.get("prerrequisitos_directos") or [])


def obtener_posteriores(codigo: str) -> list[str]:
    """Devuelve los OA posteriores que dependen de este OA."""
    ficha = obtener_oa(codigo)
    return list(ficha.get("oa_posteriores") or ficha.get("oa_avance") or [])


def obtener_ejercicios_reforzamiento(codigo: str) -> list[dict]:
    """Devuelve los ejercicios progresivos de reforzamiento asociados al OA."""
    return [dict(ej) for ej in (obtener_oa(codigo).get("ejercicios_reforzamiento") or [])]


def obtener_nombre_familia(familia_id: str) -> str:
    """Traduce un identificador de Familia Diagnóstica SIGRA a su nombre legible."""
    familia = FAMILIAS_SIGRA.get(familia_id)
    if familia and familia.get("nombre"):
        return str(familia["nombre"])
    return str(familia_id)


def obtener_familia_principal(codigo: str) -> str:
    """Devuelve el identificador de la familia diagnóstica principal del OA."""
    ficha = obtener_oa(codigo)
    principal = ficha.get("familia_principal") or ficha.get("campo_principal")
    if principal:
        return str(principal)
    familias = ficha.get("familias_aprendizaje") or []
    return str(familias[0]) if familias else ""


def obtener_subcampo(codigo: str) -> str:
    """Devuelve el identificador del subcampo diagnóstico al que pertenece el OA."""
    ficha = obtener_oa(codigo)
    return str(ficha.get("subcampo") or "")


def obtener_familias_aprendizaje(codigo: str) -> list[str]:
    """Devuelve las familias diagnósticas SIGRA asociadas al OA (principal primero)."""
    ficha = obtener_oa(codigo)
    familias = ficha.get("familias_aprendizaje")
    if isinstance(familias, list) and familias:
        return [str(f) for f in familias]
    principal = obtener_familia_principal(codigo)
    return [principal] if principal else []


def obtener_habilidades_transversales(codigo: str) -> list[str]:
    """Devuelve las habilidades transversales MINEDUC declaradas para el OA."""
    ficha = obtener_oa(codigo)
    return [str(h) for h in (ficha.get("habilidades_transversales") or [])]


def obtener_subhabilidades(codigo: str) -> list[str]:
    """Devuelve las subhabilidades evaluables declaradas para el OA."""
    ficha = obtener_oa(codigo)
    return [str(s) for s in (ficha.get("subhabilidades_evaluables") or [])]


def obtener_retroceso_principal(codigo: str) -> str | None:
    """Devuelve el OA de retroceso principal del OA, o None si es fundacional."""
    ficha = obtener_oa(codigo)
    destino = ficha.get("oa_retroceso_principal")
    if destino and str(destino) in MAPA_CURRICULAR:
        return str(destino)
    return None


def obtener_retrocesos_alternativos(codigo: str) -> list[str]:
    """Devuelve los OA de retroceso alternativos válidos en el mapa curricular."""
    ficha = obtener_oa(codigo)
    alternativos: list[str] = []
    for cand in ficha.get("oa_retroceso_alternativos") or []:
        cod = str(cand)
        if cod in MAPA_CURRICULAR and cod != codigo and cod not in alternativos:
            alternativos.append(cod)
    return alternativos


def obtener_habilidades_fundamentales_ingreso(codigo: str) -> list[str]:
    """Devuelve las habilidades fundamentales de ingreso para OA fundacionales."""
    ficha = obtener_oa(codigo)
    return [str(h) for h in (ficha.get("habilidades_fundamentales_ingreso") or [])]


def obtener_errores_frecuentes(codigo: str) -> list[dict]:
    """Devuelve el catálogo de errores frecuentes y dificultades del OA."""
    ficha = obtener_oa(codigo)
    return [dict(err) for err in (ficha.get("errores_frecuentes") or [])]


def obtener_ruta_retroceso_por_error(codigo: str) -> dict[str, str]:
    """Devuelve el mapa `{codigo_error: oa_destino}` para retroceso ante errores específicos."""
    ficha = obtener_oa(codigo)
    resultado: dict[str, str] = {}

    ruta_simple = ficha.get("ruta_retroceso_por_error") or {}
    for cod_err, destino in ruta_simple.items():
        if destino and str(destino) in MAPA_CURRICULAR:
            resultado[str(cod_err)] = str(destino)

    rutas_detalladas = ficha.get("rutas_retroceso_por_error") or {}
    for cod_err, detalle in rutas_detalladas.items():
        if isinstance(detalle, dict):
            principal = detalle.get("principal")
            if principal and str(principal) in MAPA_CURRICULAR and str(cod_err) not in resultado:
                resultado[str(cod_err)] = str(principal)

    return resultado


def _recolectar_vecinos_prerrequisito(
    codigo: str,
    oa_error_prioritario: str | None = None,
) -> list[str]:
    """Reúne prerrequisitos inmediatos en orden pedagógico estricto sin duplicados.

    Prioridad:
    1) `oa_error_prioritario` detectado por distractor o error específico.
    2) `oa_retroceso_principal`.
    3) `oa_retroceso_alternativos`.
    4) `prerrequisitos_directos`, `oa_previos_indispensables` y `prerrequisitos_indirectos`.
    """
    ficha = obtener_oa(codigo)
    vecinos: list[str] = []
    vistos: set[str] = set()

    def _agregar(candidato: str | None) -> None:
        if not candidato:
            return
        cod = str(candidato)
        if cod in MAPA_CURRICULAR and cod != codigo and cod not in vistos:
            vistos.add(cod)
            vecinos.append(cod)

    # (a) OA de retroceso detectado por distractor/error específico.
    _agregar(oa_error_prioritario)
    # (b) OA de retroceso principal.
    _agregar(ficha.get("oa_retroceso_principal"))
    # (c) OA de retroceso alternativos.
    for alt in ficha.get("oa_retroceso_alternativos") or []:
        _agregar(alt)
    # (d) Prerrequisitos directos, indispensables e indirectos.
    for prereq in ficha.get("prerrequisitos_directos") or []:
        _agregar(prereq)
    for prereq in ficha.get("oa_previos_indispensables") or []:
        _agregar(prereq)
    for prereq in ficha.get("prerrequisitos_indirectos") or []:
        _agregar(prereq)
    for destino in obtener_ruta_retroceso_por_error(codigo).values():
        _agregar(destino)

    return vecinos


def buscar_prerrequisitos_evaluables(
    codigo: str,
    oas_disponibles: set[str] | list[str],
    oas_excluidos: set[str] | None = None,
    max_profundidad: int = 4,
    oa_error_prioritario: str | None = None,
) -> list[str]:
    """Recorre con BFS acotado (sin ciclos) los prerrequisitos de `codigo`.

    Prioriza:
    (a) el `oa_retroceso` detectado por distractor/error (`oa_error_prioritario`),
    (b) `oa_retroceso_principal`,
    (c) `oa_retroceso_alternativos`,
    (d) `prerrequisitos_directos` / `prerrequisitos_indirectos`.

    Retorna los OA prerrequisito más cercanos que sí tienen preguntas en `oas_disponibles`
    y que no están en `oas_excluidos`.
    """
    if codigo not in MAPA_CURRICULAR or max_profundidad < 1:
        return []

    disponibles = set(oas_disponibles)
    excluidos = set(oas_excluidos or set())
    visitados: set[str] = {codigo}
    encontrados: list[str] = []
    cola: deque[tuple[str, int]] = deque([(codigo, 0)])

    while cola:
        actual, profundidad = cola.popleft()
        if profundidad >= max_profundidad:
            continue

        prioritario = oa_error_prioritario if profundidad == 0 else None
        for vecino in _recolectar_vecinos_prerrequisito(actual, oa_error_prioritario=prioritario):
            if vecino in visitados:
                continue
            visitados.add(vecino)

            if vecino in disponibles and vecino not in excluidos:
                encontrados.append(vecino)
            else:
                # Si el nodo intermedio no tiene banco disponible o ya fue excluido,
                # seguimos explorando sus prerrequisitos hasta `max_profundidad`.
                cola.append((vecino, profundidad + 1))

    return encontrados


def verificar_grafo_sin_ciclos() -> bool:
    """Comprueba con DFS que no existan ciclos en las relaciones de prerrequisito."""
    visitado: dict[str, int] = {}

    def _dfs(codigo: str) -> bool:
        estado = visitado.get(codigo, 0)
        if estado == 1:
            return False
        if estado == 2:
            return True
        visitado[codigo] = 1
        ficha = MAPA_CURRICULAR[codigo]
        dependencias = list(ficha.get("prerrequisitos_directos") or [])
        for previo in ficha.get("oa_previos_indispensables") or []:
            if previo not in dependencias:
                dependencias.append(previo)
        principal = ficha.get("oa_retroceso_principal")
        if principal and principal not in dependencias:
            dependencias.append(principal)

        for prereq in dependencias:
            if prereq not in MAPA_CURRICULAR or not _dfs(prereq):
                return False
        visitado[codigo] = 2
        return True

    return all(_dfs(oa) for oa in MAPA_CURRICULAR)


def _recortar_descripcion(texto: str, max_len: int = 180) -> str:
    """Recorta una descripción oficial a un máximo de caracteres sin partir palabras."""
    limpio = " ".join(str(texto or "").split())
    if len(limpio) <= max_len:
        return limpio
    corte = limpio[: max_len - 3].rstrip()
    ultimo_espacio = corte.rfind(" ")
    if ultimo_espacio >= int((max_len - 3) * 0.6):
        corte = corte[:ultimo_espacio].rstrip(" ,;:")
    return f"{corte}..."


def _extraer_codigo_conexion(item: str | dict) -> str | None:
    """Obtiene el código de OA destino desde un texto o diccionario de conexión."""
    if isinstance(item, str):
        return item.strip() or None
    if isinstance(item, dict):
        for clave in ("oa_destino", "destino", "codigo", "oa"):
            valor = item.get(clave)
            if isinstance(valor, str) and valor.strip():
                return valor.strip()
    return None


def construir_grafo_visual_sigra() -> dict:
    """Construye una representación liviana del grafo curricular SIGRA para visualización docente.

    Reúne las 6 Familias Diagnósticas ordenadas, los 182 OA con sus metadatos esenciales
    y las aristas deduplicadas (retroceso principal, alternativas y transversales) validando
    que todos los extremos existan en `MAPA_CURRICULAR`.
    """
    # 1. Lista ordenada de las 6 Familias Diagnósticas SIGRA (orden 1..6).
    familias: list[dict] = [
        {
            "id": fam_id,
            "nombre": str(datos.get("nombre") or fam_id),
            "orden": indice,
        }
        for indice, (fam_id, datos) in enumerate(FAMILIAS_SIGRA.items(), start=1)
    ]

    # 2. Nodos ordenados por curso y código oficial del OA.
    codigos_ordenados = sorted(
        MAPA_CURRICULAR.keys(),
        key=lambda cod: (int(MAPA_CURRICULAR[cod].get("curso", 0)), str(cod)),
    )

    nodos: list[dict] = []
    familia_por_oa: dict[str, str] = {}

    for codigo in codigos_ordenados:
        ficha = MAPA_CURRICULAR[codigo]
        familia_id = obtener_familia_principal(codigo)
        familia_por_oa[codigo] = familia_id
        retroceso_principal = obtener_retroceso_principal(codigo)
        retrocesos_alternativos = obtener_retrocesos_alternativos(codigo)

        # Filtramos los OA de avance para garantizar referencias válidas y sin duplicados.
        oa_avance: list[str] = []
        for dest in ficha.get("oa_avance") or ficha.get("oa_posteriores") or []:
            cod_dest = str(dest)
            if cod_dest in MAPA_CURRICULAR and cod_dest != codigo and cod_dest not in oa_avance:
                oa_avance.append(cod_dest)

        nodos.append(
            {
                "codigo": codigo,
                "curso": int(ficha.get("curso", 0)),
                "familia_principal": familia_id,
                "familia_nombre": obtener_nombre_familia(familia_id),
                "subcampo": obtener_subcampo(codigo),
                "eje_mineduc": str(ficha.get("eje_mineduc") or ficha.get("eje") or ""),
                "habilidad": str(ficha.get("habilidad") or ""),
                "descripcion_corta": _recortar_descripcion(
                    str(ficha.get("descripcion_oficial") or ""), max_len=180
                ),
                "oa_retroceso_principal": retroceso_principal,
                "oa_retroceso_alternativos": retrocesos_alternativos,
                "oa_avance": oa_avance,
                "es_fundacional": retroceso_principal is None,
            }
        )

    # 3. Aristas deduplicadas por par (origen, destino), validando existencia en MAPA_CURRICULAR.
    aristas: list[dict] = []
    pares_vistos: set[tuple[str, str]] = set()

    def _agregar_arista(origen: str, destino: str | None, tipo: str) -> None:
        if not destino or origen not in MAPA_CURRICULAR or destino not in MAPA_CURRICULAR:
            return
        if origen == destino:
            return
        par = (origen, destino)
        if par in pares_vistos:
            return
        pares_vistos.add(par)
        aristas.append({"origen": origen, "destino": destino, "tipo": tipo})

    for codigo in codigos_ordenados:
        ficha = MAPA_CURRICULAR[codigo]
        fam_origen = familia_por_oa[codigo]

        # Retroceso principal: pasa a transversal si cruza de familia diagnóstica.
        principal = obtener_retroceso_principal(codigo)
        if principal:
            tipo_principal = (
                "transversal"
                if familia_por_oa.get(principal) != fam_origen
                else "retroceso_principal"
            )
            _agregar_arista(codigo, principal, tipo_principal)

        # Retrocesos alternativos: pasan a transversal si cruzan de familia diagnóstica.
        for alt in obtener_retrocesos_alternativos(codigo):
            tipo_alt = (
                "transversal" if familia_por_oa.get(alt) != fam_origen else "alternativo"
            )
            _agregar_arista(codigo, alt, tipo_alt)

        # Conexiones transversales declaradas explícitamente en la ficha del OA.
        for campo_conex in ("conexiones_transversales", "conexiones_otros_campos"):
            for item in ficha.get(campo_conex) or []:
                destino = _extraer_codigo_conexion(item)
                _agregar_arista(codigo, destino, "transversal")

    return {
        "familias": familias,
        "nodos": nodos,
        "aristas": aristas,
        "total_nodos": len(nodos),
        "total_aristas": len(aristas),
    }
