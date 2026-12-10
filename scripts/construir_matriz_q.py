"""Construye el catálogo de microhabilidades observables y la Matriz Q de SIGRA.

Responsabilidades:
- Leer `data/curriculo/mapa_global.json` (182 OA oficiales de 1.º a 8.º básico y
  364 preguntas diagnósticas).
- Descomponer cada uno de los 182 OA en 2 o 3 microhabilidades observables y
  evaluables (`data/curriculo/microhabilidades.json`), conectadas en un grafo
  dirigido acíclico (0 ciclos verificados mediante DFS) con reciprocidad exacta
  entre `microhabilidades_previas` y `microhabilidades_posteriores`.
- Construir la Matriz Q propia de SIGRA (`data/curriculo/matriz_q.json`) para
  las 364 preguntas diagnósticas, vinculando cada pregunta con microhabilidades
  individuales o integradas, su vector binario `vector_q`, distractores de error
  conceptual, pregunta de confirmación y rutas de retroceso.
- Validar todos los invariantes de integridad antes de guardar los archivos.

No utiliza dependencias externas (solo biblioteca estándar de Python).
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from typing import Any

# Rutas principales del proyecto
RAIZ = Path(__file__).resolve().parent.parent
DIR_CURRICULO = RAIZ / "data" / "curriculo"
RUTA_MAPA_GLOBAL = DIR_CURRICULO / "mapa_global.json"
SALIDA_MICROHABILIDADES = DIR_CURRICULO / "microhabilidades.json"
SALIDA_MATRIZ_Q = DIR_CURRICULO / "matriz_q.json"

# Palabras clave para clasificar el tipo de habilidad de cada microhabilidad
PALABRAS_RESOLUCION = (
    "resolver problema",
    "problemas",
    "problema",
    "cotidian",
    "contexto",
    "situaciones",
    "modelar",
    "interpretar el resto",
    "tomar decisiones",
    "argumentar",
    "justificar",
    "evaluar",
    "concluir",
    "predecir",
    "validar",
    "verificar si",
)

PALABRAS_PROCEDIMENTAL = (
    "calcular",
    "aplicar",
    "resolver",
    "sumar",
    "restar",
    "multiplicar",
    "dividir",
    "contar",
    "continuar",
    "medir",
    "trazar",
    "construir",
    "dibujar",
    "ubicar",
    "ordenar",
    "convertir",
    "transformar",
    "simplificar",
    "factorizar",
    "descomponer",
    "estimar",
    "registrar",
    "organizar",
    "elaborar",
    "graficar",
    "completar",
    "determinar",
    "obtener",
    "rotar",
    "trasladar",
    "reflejar",
    "expresar",
    "escribir",
    "operar",
    "despejar",
    "reducir",
    "reemplazar",
)

PALABRAS_CONCEPTUAL = (
    "identificar",
    "reconocer",
    "comprender",
    "explicar",
    "describir",
    "distinguir",
    "comparar",
    "relacionar",
    "representar",
    "establecer",
    "clasificar",
    "caracterizar",
    "interpretar",
    "diferenciar",
    "leer",
    "nombrar",
    "asociar",
    "definir",
    "seleccionar",
)

# Ajustes de orden pedagógico para que mh_1 y mh_2 coincidan con las microhabilidades
# evaluadas por las variantes diagnósticas A y B del OA.
ORDEN_SUBHABILIDADES_POR_OA: dict[str, tuple[int, ...]] = {
    # En MA04 OA 14 las preguntas A y B evalúan ecuaciones aditivas con relaciones
    # inversas y comprobación de soluciones (no inecuaciones). La microhabilidad de
    # inecuaciones queda como mh_3 (no_evaluado mientras no se pregunte).
    "MA04 OA 14": (0, 2, 1),
}


def oa_a_prefijo_mh(codigo_oa: str) -> str:
    """Convierte 'MA05 OA 04' en el prefijo de microhabilidad 'MH-MA05-04'."""
    coincidencia = re.fullmatch(r"(MA\d{2})\s+OA\s+(\d{2})", codigo_oa.strip())
    if not coincidencia:
        raise ValueError(f"Código de OA con formato inesperado: {codigo_oa!r}")
    curso_cod, num_oa = coincidencia.groups()
    return f"MH-{curso_cod}-{num_oa}"


def normalizar_subhabilidades(subhabilidades: list[str], codigo_oa: str) -> list[str]:
    """Asegura entre 2 y 3 enunciados observables por OA sin perder cobertura.

    Si un OA tiene 4 subhabilidades evaluables, combina la tercera y la cuarta
    en un único enunciado observable para mantener 2 o 3 microhabilidades por OA.
    """
    limpias = [s.strip() for s in subhabilidades if isinstance(s, str) and s.strip()]
    if len(limpias) < 2:
        raise ValueError(
            f"El OA {codigo_oa} tiene menos de 2 subhabilidades evaluables ({len(limpias)})."
        )
    if codigo_oa in ORDEN_SUBHABILIDADES_POR_OA:
        orden = ORDEN_SUBHABILIDADES_POR_OA[codigo_oa]
        if len(orden) == len(limpias) and set(orden) == set(range(len(limpias))):
            limpias = [limpias[i] for i in orden]
    if len(limpias) <= 3:
        return limpias

    # Combinar la 3.ª y las restantes en una 3.ª microhabilidad observable
    extra = "; ".join(
        (texto[0].lower() + texto[1:]) if texto else texto for texto in limpias[3:]
    )
    combinada = f"{limpias[2]}; {extra}"
    return [limpias[0], limpias[1], combinada]


def clasificar_tipo_habilidad(descripcion: str, indice: int) -> str:
    """Clasifica una microhabilidad en conceptual, procedimental o resolucion_problemas."""
    texto = descripcion.lower()
    if any(clave in texto for clave in PALABRAS_RESOLUCION):
        return "resolucion_problemas"
    if any(clave in texto for clave in PALABRAS_PROCEDIMENTAL):
        return "procedimental"
    if any(clave in texto for clave in PALABRAS_CONCEPTUAL):
        return "conceptual"

    # Respaldo pedagógico según posición progresiva dentro del OA
    if indice == 0:
        return "conceptual"
    if indice == 1:
        return "procedimental"
    return "resolucion_problemas"


def estado_validacion_por_curso(curso: int) -> str:
    """Asigna el estado de validación curricular según el nivel escolar."""
    return "fundamentado_bases_mineduc" if curso <= 6 else "pendiente_revision_docente"


def verificar_grafo_sin_ciclos(nodos: dict[str, dict[str, Any]]) -> list[list[str]]:
    """Recorre el grafo de microhabilidades con DFS y retorna ciclos si existieran."""
    blanco, gris, negro = 0, 1, 2
    estado = {mh_id: blanco for mh_id in nodos}
    ciclos: list[list[str]] = []

    def dfs(actual: str, camino: list[str]) -> None:
        estado[actual] = gris
        for previa in nodos[actual]["microhabilidades_previas"]:
            if estado[previa] == gris:
                inicio = camino.index(previa)
                ciclos.append(camino[inicio:] + [previa])
            elif estado[previa] == blanco:
                dfs(previa, camino + [previa])
        estado[actual] = negro

    for mh_id in nodos:
        if estado[mh_id] == blanco:
            dfs(mh_id, [mh_id])

    return ciclos


def construir_microhabilidades(
    mapa_global: dict[str, Any],
) -> tuple[dict[str, Any], dict[str, list[str]]]:
    """Descompone los 182 OA en microhabilidades observables y arma su grafo DAG."""
    oas: dict[str, dict[str, Any]] = mapa_global["oas"]
    microhabilidades: dict[str, dict[str, Any]] = {}
    mh_por_oa: dict[str, list[str]] = {}

    # 1. Crear todas las microhabilidades (2 o 3 por OA)
    for codigo_oa, datos_oa in oas.items():
        curso = int(datos_oa["curso"])
        prefijo = oa_a_prefijo_mh(codigo_oa)
        subhabilidades = normalizar_subhabilidades(
            datos_oa.get("subhabilidades_evaluables", []),
            codigo_oa,
        )

        # Un OA es nodo basal cuando no posee prerrequisito escolar previo
        es_basal = datos_oa.get("oa_retroceso_principal") is None
        habilidades_ingreso = (
            list(datos_oa.get("habilidades_fundamentales_ingreso", []))
            if es_basal
            else []
        )
        justificacion_oa = (datos_oa.get("justificacion_pedagogica") or "").strip()

        ids_oa: list[str] = []
        for idx, descripcion in enumerate(subhabilidades):
            mh_id = f"{prefijo}-{idx + 1}"
            ids_oa.append(mh_id)
            tipo = clasificar_tipo_habilidad(descripcion, idx)

            if idx == 0 and es_basal:
                justificacion = (
                    f"Microhabilidad basal de {codigo_oa} ({curso}.º básico) apoyada en "
                    f"habilidades fundamentales de ingreso. {justificacion_oa}"
                ).strip()
            elif idx == 0:
                justificacion = (
                    f"Microhabilidad de entrada de {codigo_oa} ({curso}.º básico), "
                    f"articulada con los OA previos de retroceso. {justificacion_oa}"
                ).strip()
            else:
                justificacion = (
                    f"Microhabilidad progresiva {idx + 1} de {codigo_oa} ({curso}.º básico), "
                    f"construida sobre {prefijo}-{idx}. {justificacion_oa}"
                ).strip()

            microhabilidades[mh_id] = {
                "id": mh_id,
                "oa": codigo_oa,
                "curso": curso,
                "eje_mineduc": datos_oa["eje_mineduc"],
                "familia_id": datos_oa["familia_principal"],
                "subcampo": datos_oa["subcampo"],
                "descripcion": descripcion,
                "tipo_habilidad": tipo,
                "es_nodo_basal": es_basal,
                "habilidades_basales_ingreso": habilidades_ingreso,
                "microhabilidades_previas": [],
                "microhabilidades_posteriores": [],
                "justificacion_pedagogica": justificacion,
                "estado_validacion": estado_validacion_por_curso(curso),
            }

        mh_por_oa[codigo_oa] = ids_oa

    # 2. Enlazar microhabilidades_previas:
    #    - La primera microhabilidad de cada OA depende de la microhabilidad terminal
    #      del OA de retroceso principal y de los OA de retroceso alternativos.
    #    - Las microhabilidades siguientes del mismo OA dependen de su antecesora interna.
    for codigo_oa, datos_oa in oas.items():
        ids_oa = mh_por_oa[codigo_oa]

        oas_previos: list[str] = []
        oa_principal = datos_oa.get("oa_retroceso_principal")
        if oa_principal:
            oas_previos.append(oa_principal)
        for oa_alt in datos_oa.get("oa_retroceso_alternativos", []) or []:
            if oa_alt and oa_alt not in oas_previos:
                oas_previos.append(oa_alt)

        previas_entrada: list[str] = []
        for oa_prev in oas_previos:
            if oa_prev not in mh_por_oa:
                raise ValueError(
                    f"Referencia a OA previo inexistente: {oa_prev} desde {codigo_oa}"
                )
            mh_terminal_previa = mh_por_oa[oa_prev][-1]
            if mh_terminal_previa not in previas_entrada:
                previas_entrada.append(mh_terminal_previa)

        microhabilidades[ids_oa[0]]["microhabilidades_previas"] = previas_entrada

        for idx in range(1, len(ids_oa)):
            microhabilidades[ids_oa[idx]]["microhabilidades_previas"] = [
                ids_oa[idx - 1]
            ]

    # 3. Calcular microhabilidades_posteriores como recíproco exacto
    for mh_id, datos_mh in microhabilidades.items():
        for previa_id in datos_mh["microhabilidades_previas"]:
            posteriores = microhabilidades[previa_id]["microhabilidades_posteriores"]
            if mh_id not in posteriores:
                posteriores.append(mh_id)

    for datos_mh in microhabilidades.values():
        datos_mh["microhabilidades_posteriores"].sort()

    # 4. Validar DAG sin ciclos mediante DFS
    ciclos = verificar_grafo_sin_ciclos(microhabilidades)
    if ciclos:
        raise RuntimeError(
            f"Se detectaron {len(ciclos)} ciclos en microhabilidades_previas: {ciclos[:3]}"
        )

    conteo_tipos = Counter(mh["tipo_habilidad"] for mh in microhabilidades.values())
    conteo_validacion = Counter(
        mh["estado_validacion"] for mh in microhabilidades.values()
    )
    conteo_basales = sum(1 for mh in microhabilidades.values() if mh["es_nodo_basal"])
    oas_basales = sum(
        1 for oa in oas.values() if oa.get("oa_retroceso_principal") is None
    )

    documento = {
        "version": "1.0",
        "nombre": "Catálogo de Microhabilidades Observables SIGRA",
        "fuente_oficial": mapa_global["fuente_oficial"],
        "resumen": {
            "total_oas": len(oas),
            "total_microhabilidades": len(microhabilidades),
            "microhabilidades_por_oa_min": min(len(v) for v in mh_por_oa.values()),
            "microhabilidades_por_oa_max": max(len(v) for v in mh_por_oa.values()),
            "oas_basales": oas_basales,
            "nodos_basales": conteo_basales,
            "grafo_sin_ciclos": True,
            "distribucion_por_tipo": dict(sorted(conteo_tipos.items())),
            "distribucion_por_estado_validacion": dict(
                sorted(conteo_validacion.items())
            ),
        },
        "microhabilidades_por_oa": mh_por_oa,
        "microhabilidades": microhabilidades,
    }
    return documento, mh_por_oa


def seleccionar_microhabilidades_pregunta(
    variante: str,
    ids_oa: list[str],
) -> list[str]:
    """Asigna microhabilidades requeridas por variante para todos los OA.

    - Variante A: evalúa de forma individual la microhabilidad nuclear del OA
      (`[mh_1]`).
    - Variante B: evalúa de forma integrada la microhabilidad nuclear junto con
      la segunda microhabilidad (`[mh_1, mh_2]`), asegurando 2 evidencias reales
      sobre `mh_1` al completar ambas variantes del OA (2/2 logrado, 1/2 en
      desarrollo, 0/2 requiere reforzamiento).
    """
    if variante == "A":
        return [ids_oa[0]]
    if variante == "B":
        return [ids_oa[0], ids_oa[1]]
    raise ValueError(f"Variante diagnóstica inesperada: {variante!r}")


def calcular_nivel_complejidad(
    curso: int,
    variante: str,
    microhabilidades_requeridas: list[str],
) -> int:
    """Calcula el nivel de complejidad (1, 2 o 3) de una pregunta diagnóstica."""
    if curso >= 6 and len(microhabilidades_requeridas) >= 2:
        return 3
    if variante == "B" and (curso >= 3 or len(microhabilidades_requeridas) >= 2):
        return 2
    return 1


def construir_distractores(
    pregunta: dict[str, Any],
    datos_oa: dict[str, Any],
    mh_por_oa: dict[str, list[str]],
) -> list[dict[str, Any]]:
    """Estructura los distractores de error conceptual desde errores_por_respuesta."""
    errores_por_codigo = {
        err["codigo_error"]: err
        for err in datos_oa.get("errores_frecuentes", [])
        if isinstance(err, dict) and err.get("codigo_error")
    }
    distractores: list[dict[str, Any]] = []
    errores_por_respuesta = pregunta.get("errores_por_respuesta", {}) or {}

    for respuesta_erronea, detalle in errores_por_respuesta.items():
        if not isinstance(detalle, dict):
            continue
        codigo_error = detalle.get("codigo_error") or pregunta.get(
            "error_tipico_asociado", ""
        )
        info_error = errores_por_codigo.get(codigo_error, {})
        posible_error = (
            detalle.get("dificultad")
            or info_error.get("dificultad_matematica")
            or info_error.get("descripcion")
            or "Error conceptual en la aplicación de la microhabilidad."
        )
        oa_retroceso = detalle.get("oa_retroceso") or info_error.get("oa_retroceso")
        if oa_retroceso and oa_retroceso in mh_por_oa:
            mh_retroceso: str | None = mh_por_oa[oa_retroceso][-1]
        else:
            oa_retroceso = None
            mh_retroceso = None

        distractores.append(
            {
                "respuesta_erronea": str(respuesta_erronea),
                "codigo_error": codigo_error,
                "posible_error_conceptual": posible_error,
                "oa_retroceso": oa_retroceso,
                "microhabilidad_retroceso": mh_retroceso,
            }
        )

    return distractores


def construir_rutas_retroceso(
    datos_oa: dict[str, Any],
    mh_por_oa: dict[str, list[str]],
) -> list[dict[str, str]]:
    """Construye la lista ordenada de rutas de retroceso (principal + alternativas)."""
    rutas: list[dict[str, str]] = []
    visitados: set[str] = set()

    oa_principal = datos_oa.get("oa_retroceso_principal")
    if oa_principal and oa_principal in mh_por_oa:
        rutas.append(
            {
                "oa_destino": oa_principal,
                "microhabilidad_destino": mh_por_oa[oa_principal][-1],
                "tipo": "principal",
            }
        )
        visitados.add(oa_principal)

    for oa_alt in datos_oa.get("oa_retroceso_alternativos", []) or []:
        if oa_alt and oa_alt in mh_por_oa and oa_alt not in visitados:
            rutas.append(
                {
                    "oa_destino": oa_alt,
                    "microhabilidad_destino": mh_por_oa[oa_alt][-1],
                    "tipo": "alternativa",
                }
            )
            visitados.add(oa_alt)

    return rutas


def construir_matriz_q(
    mapa_global: dict[str, Any],
    doc_microhabilidades: dict[str, Any],
    mh_por_oa: dict[str, list[str]],
) -> dict[str, Any]:
    """Construye la Matriz Q completa para las 364 preguntas diagnósticas de SIGRA."""
    oas: dict[str, dict[str, Any]] = mapa_global["oas"]
    preguntas_matriz: dict[str, dict[str, Any]] = {}
    preguntas_individuales = 0
    preguntas_integradas = 0
    conteo_complejidad: Counter[int] = Counter()

    for codigo_oa, datos_oa in oas.items():
        curso = int(datos_oa["curso"])
        ids_oa = mh_por_oa[codigo_oa]
        preguntas_oa = datos_oa.get("preguntas_diagnostico", [])
        if len(preguntas_oa) != 2:
            raise ValueError(
                f"Se esperaban 2 preguntas diagnósticas en {codigo_oa}, se encontraron {len(preguntas_oa)}."
            )

        # Mapa de variante -> id para vincular la pregunta pareja de confirmación (A <-> B)
        id_por_variante = {p["variante"]: p["id"] for p in preguntas_oa}
        rutas_retroceso = construir_rutas_retroceso(datos_oa, mh_por_oa)

        for pregunta in preguntas_oa:
            pregunta_id = pregunta["id"]
            variante = pregunta["variante"]
            variante_pareja = "B" if variante == "A" else "A"
            pregunta_confirmacion_id = id_por_variante[variante_pareja]

            mhs_req = seleccionar_microhabilidades_pregunta(
                variante=variante,
                ids_oa=ids_oa,
            )
            if len(mhs_req) == 1:
                preguntas_individuales += 1
            else:
                preguntas_integradas += 1

            nivel = calcular_nivel_complejidad(curso, variante, mhs_req)
            conteo_complejidad[nivel] += 1

            vector_q = {mh_id: 1 for mh_id in mhs_req}
            distractores = construir_distractores(pregunta, datos_oa, mh_por_oa)

            preguntas_matriz[pregunta_id] = {
                "pregunta_id": pregunta_id,
                "oa": codigo_oa,
                "curso": curso,
                "variante": variante,
                "familia_id": datos_oa["familia_principal"],
                "subcampo": datos_oa["subcampo"],
                "nivel_complejidad": nivel,
                "microhabilidades_requeridas": mhs_req,
                "vector_q": vector_q,
                "enunciado": pregunta["enunciado"],
                "respuesta_correcta": pregunta["respuesta_modelo"],
                "respuestas_validas": list(pregunta.get("respuestas_validas", [])),
                "explicacion_matematica": pregunta["retroalimentacion_correcta"],
                "pista": pregunta["pista"],
                "errores_conceptuales_distractores": distractores,
                "pregunta_confirmacion_id": pregunta_confirmacion_id,
                "rutas_retroceso": rutas_retroceso,
            }

    return {
        "version": "1.0",
        "nombre": "Matriz Q Diagnóstica SIGRA",
        "fuente_oficial": mapa_global["fuente_oficial"],
        "total_preguntas": len(preguntas_matriz),
        "total_microhabilidades": len(doc_microhabilidades["microhabilidades"]),
        "preguntas_individuales": preguntas_individuales,
        "preguntas_integradas": preguntas_integradas,
        "grafo_microhabilidades_sin_ciclos": True,
        "distribucion_complejidad": {
            str(nivel): conteo_complejidad[nivel]
            for nivel in sorted(conteo_complejidad)
        },
        "preguntas": preguntas_matriz,
    }


def validar_resultados(
    mapa_global: dict[str, Any],
    doc_mh: dict[str, Any],
    doc_q: dict[str, Any],
) -> None:
    """Ejecuta validaciones estrictas de integridad sobre ambos artefactos."""
    oas = mapa_global["oas"]
    mhs = doc_mh["microhabilidades"]
    preguntas = doc_q["preguntas"]

    # 1. Cobertura total de 182 OA
    oas_cubiertos = {mh["oa"] for mh in mhs.values()}
    assert len(oas_cubiertos) == 182, f"OA cubiertos: {len(oas_cubiertos)} != 182"
    assert oas_cubiertos == set(oas.keys()), "Faltan o sobran OA en microhabilidades."

    # 2. Entre 2 y 3 microhabilidades por OA
    for codigo_oa, lista_ids in doc_mh["microhabilidades_por_oa"].items():
        assert 2 <= len(lista_ids) <= 3, (
            f"OA {codigo_oa} tiene {len(lista_ids)} microhabilidades (esperado 2 o 3)."
        )

    # 3. Referencias válidas y reciprocidad exacta previas <-> posteriores
    for mh_id, datos in mhs.items():
        for prev_id in datos["microhabilidades_previas"]:
            assert prev_id in mhs, f"Referencia previa rota: {prev_id} en {mh_id}"
            assert mh_id in mhs[prev_id]["microhabilidades_posteriores"], (
                f"Falta recíproco posterior {mh_id} en {prev_id}"
            )
        for post_id in datos["microhabilidades_posteriores"]:
            assert post_id in mhs, f"Referencia posterior rota: {post_id} en {mh_id}"
            assert mh_id in mhs[post_id]["microhabilidades_previas"], (
                f"Falta recíproco previo {mh_id} en {post_id}"
            )

    # 4. 0 ciclos en el grafo (DFS)
    ciclos = verificar_grafo_sin_ciclos(mhs)
    assert not ciclos, f"Se encontraron ciclos en microhabilidades: {ciclos}"

    # 5. Cobertura total de 364 preguntas en Matriz Q (182 individuales y 182 integradas)
    assert len(preguntas) == 364, f"Preguntas en Matriz Q: {len(preguntas)} != 364"
    assert doc_q["preguntas_individuales"] == 182, (
        f"Preguntas individuales esperadas: 182, encontradas: {doc_q['preguntas_individuales']}"
    )
    assert doc_q["preguntas_integradas"] == 182, (
        f"Preguntas integradas esperadas: 182, encontradas: {doc_q['preguntas_integradas']}"
    )
    assert (
        doc_q["preguntas_individuales"] + doc_q["preguntas_integradas"] == 364
    ), "La suma de individuales e integradas debe ser 364."

    # 5b. En los 182 OA, mh_1 de variante A siempre está incluida en variante B
    preguntas_por_oa: dict[str, dict[str, dict[str, Any]]] = {}
    for p in preguntas.values():
        preguntas_por_oa.setdefault(p["oa"], {})[p["variante"]] = p
    for codigo_oa, pares in preguntas_por_oa.items():
        assert set(pares.keys()) == {"A", "B"}, f"Faltan variantes A/B en {codigo_oa}"
        mhs_a = pares["A"]["microhabilidades_requeridas"]
        mhs_b = pares["B"]["microhabilidades_requeridas"]
        assert len(mhs_a) == 1, f"Variante A de {codigo_oa} debe ser individual: {mhs_a}"
        assert len(mhs_b) >= 2, f"Variante B de {codigo_oa} debe ser integrada: {mhs_b}"
        assert mhs_a[0] in mhs_b, (
            f"mh_1 ({mhs_a[0]}) de variante A no está incluida en variante B ({mhs_b}) de {codigo_oa}"
        )

    # 5c. Coherencia semántica en MA04 OA 14 (ecuaciones aditivas, sin inecuaciones en A/B)
    for pid_ma04 in ("P-MA04-14-A", "P-MA04-14-B"):
        for mh_id in preguntas[pid_ma04]["microhabilidades_requeridas"]:
            desc = mhs[mh_id]["descripcion"].lower()
            assert "inecuaci" not in desc, (
                f"Microhabilidad incoherente en {pid_ma04}: {mh_id} ({desc})"
            )

    # 6. Todas las microhabilidades requeridas, confirmaciones y retrocesos existen
    for pid, p in preguntas.items():
        assert p["pregunta_confirmacion_id"] in preguntas, (
            f"Confirmación rota en {pid}: {p['pregunta_confirmacion_id']}"
        )
        assert p["pregunta_confirmacion_id"] != pid, (
            f"Pregunta {pid} apunta a sí misma como confirmación."
        )
        assert p["nivel_complejidad"] in (1, 2, 3), f"Complejidad inválida en {pid}"
        assert len(p["microhabilidades_requeridas"]) >= 1, (
            f"Pregunta {pid} sin microhabilidades requeridas."
        )
        for mh_id in p["microhabilidades_requeridas"]:
            assert mh_id in mhs, f"Microhabilidad inexistente {mh_id} en {pid}"
            assert p["vector_q"].get(mh_id) == 1, f"vector_q inconsistente en {pid}"
        assert set(p["vector_q"].keys()) == set(p["microhabilidades_requeridas"])
        for ruta in p["rutas_retroceso"]:
            assert ruta["oa_destino"] in oas
            assert ruta["microhabilidad_destino"] in mhs
        for dist in p["errores_conceptuales_distractores"]:
            if dist["microhabilidad_retroceso"] is not None:
                assert dist["microhabilidad_retroceso"] in mhs


def main() -> None:
    """Punto de entrada: construye, valida y guarda microhabilidades.json y matriz_q.json."""
    with RUTA_MAPA_GLOBAL.open("r", encoding="utf-8") as archivo:
        mapa_global = json.load(archivo)

    doc_mh, mh_por_oa = construir_microhabilidades(mapa_global)
    doc_q = construir_matriz_q(mapa_global, doc_mh, mh_por_oa)

    validar_resultados(mapa_global, doc_mh, doc_q)

    with SALIDA_MICROHABILIDADES.open("w", encoding="utf-8") as archivo:
        json.dump(doc_mh, archivo, ensure_ascii=False, indent=2)

    with SALIDA_MATRIZ_Q.open("w", encoding="utf-8") as archivo:
        json.dump(doc_q, archivo, ensure_ascii=False, indent=2)

    print("Construcción y validación completadas con éxito:")
    print(f"- OA cubiertos: {doc_mh['resumen']['total_oas']}/182")
    print(f"- Microhabilidades generadas: {doc_mh['resumen']['total_microhabilidades']}")
    print(f"- Nodos basales: {doc_mh['resumen']['nodos_basales']} (en {doc_mh['resumen']['oas_basales']} OA fundacionales)")
    print(f"- Grafo sin ciclos (DFS): {doc_mh['resumen']['grafo_sin_ciclos']}")
    print(f"- Distribución por tipo: {doc_mh['resumen']['distribucion_por_tipo']}")
    print(f"- Preguntas en Matriz Q: {doc_q['total_preguntas']}/364")
    print(f"- Preguntas individuales: {doc_q['preguntas_individuales']}")
    print(f"- Preguntas integradas: {doc_q['preguntas_integradas']}")
    print(f"- Distribución por complejidad: {doc_q['distribucion_complejidad']}")


if __name__ == "__main__":
    main()
