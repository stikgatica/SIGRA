"""Banco unificado de preguntas diagnósticas y ejercicios de reforzamiento (1.º-8.º).

Carga automáticamente las 364 preguntas diagnósticas desde `data/curriculo/mapa_global.json`
para mantener una sola fuente de verdad y diagnosticar errores específicos por distractor.
"""

from __future__ import annotations

import re

from sigra.mapa_curricular import (
    MAPA_CURRICULAR,
    obtener_errores_frecuentes,
    obtener_familia_principal,
    obtener_familias_aprendizaje,
    obtener_habilidades_transversales,
    obtener_retroceso_principal,
    obtener_ruta_retroceso_por_error,
    obtener_subcampo,
    obtener_subhabilidades,
)


def _construir_banco_desde_mapa() -> list[dict]:
    """Extrae todas las preguntas diagnósticas (variantes A y B) del mapa global."""
    banco: list[dict] = []
    for codigo, ficha in MAPA_CURRICULAR.items():
        familia_principal = obtener_familia_principal(codigo)
        subcampo = obtener_subcampo(codigo)
        familias_aprendizaje = obtener_familias_aprendizaje(codigo)
        habilidades_transversales = obtener_habilidades_transversales(codigo)
        subhabilidades = obtener_subhabilidades(codigo)
        for preg in ficha["preguntas_diagnostico"]:
            banco.append(
                {
                    "id": preg["id"],
                    "oa": codigo,
                    "curso_oa": ficha["curso"],
                    "variante": preg["variante"],
                    "enunciado": preg["enunciado"],
                    "respuestas_validas": list(preg["respuestas_validas"]),
                    "respuesta_modelo": str(preg["respuesta_modelo"]),
                    "pista": str(preg.get("pista", "Revisa el procedimiento paso a paso.")),
                    "error_tipico_asociado": str(
                        preg.get("error_tipico_asociado", "error_procedimiento")
                    ),
                    "errores_por_respuesta": {
                        str(k): dict(v)
                        for k, v in (preg.get("errores_por_respuesta") or {}).items()
                        if isinstance(v, dict)
                    },
                    "retroalimentacion_correcta": preg.get("retroalimentacion_correcta"),
                    "retroalimentacion_incorrecta": preg.get("retroalimentacion_incorrecta"),
                    "familia_principal": familia_principal,
                    "subcampo": subcampo,
                    "familias_aprendizaje": list(familias_aprendizaje),
                    "habilidades_transversales": list(habilidades_transversales),
                    "subhabilidades_evaluables": list(subhabilidades),
                    "es_retorno_reforzamiento": False,
                }
            )
    return banco


BANCO_PREGUNTAS: list[dict] = _construir_banco_desde_mapa()
INDICE_PREGUNTAS: dict[str, dict] = {p["id"]: p for p in BANCO_PREGUNTAS}


def normalizar_respuesta(texto: str) -> str:
    """Limpia espacios, signos de peso redundantes y separadores para comparar respuestas."""
    limpio = re.sub(r"\s+", " ", texto.strip().lower())
    limpio = limpio.replace(" / ", "/").replace(" : ", ":")
    limpio = limpio.replace(" %", "%").replace("$ ", "$")
    return limpio


def obtener_siguiente_pregunta_para_oa(
    oa: str,
    preguntas_usadas: set[str],
    banco: list[dict] | None = None,
) -> dict | None:
    """Devuelve la siguiente variante diagnóstica no usada para el OA indicado."""
    fuente = BANCO_PREGUNTAS if banco is None else banco
    for pregunta in fuente:
        if pregunta["oa"] == oa and pregunta["id"] not in preguntas_usadas:
            return pregunta
    return None


def obtener_pregunta_retorno_oa(oa: str, preguntas_usadas: set[str]) -> dict | None:
    """Construye una pregunta de comprobación de retorno desde los ejercicios de reforzamiento."""
    ficha = MAPA_CURRICULAR.get(oa)
    if not ficha:
        return None
    for idx, ej in enumerate(ficha.get("ejercicios_reforzamiento", []), start=1):
        pid = f"R-{oa.replace(' ', '-')}-{idx:02d}"
        if pid in preguntas_usadas:
            continue
        validas = list(ej.get("respuestas_validas") or [])
        modelo = str(
            ej.get("respuesta_modelo")
            or ej.get("respuesta")
            or (validas[0] if validas else "")
        ).strip()
        if not validas and modelo:
            validas = [modelo]
        if not validas:
            continue
        return {
            "id": pid,
            "oa": oa,
            "curso_oa": ficha["curso"],
            "variante": f"R{idx}",
            "enunciado": f"[Verificación de retorno al OA] {ej['enunciado']}",
            "respuestas_validas": validas,
            "respuesta_modelo": modelo,
            "pista": str(ej.get("pista", "Aplica lo reforzado en el paso anterior.")),
            "error_tipico_asociado": "error_procedimiento",
            "errores_por_respuesta": {},
            "retroalimentacion_correcta": None,
            "retroalimentacion_incorrecta": None,
            "familia_principal": obtener_familia_principal(oa),
            "subcampo": obtener_subcampo(oa),
            "familias_aprendizaje": obtener_familias_aprendizaje(oa),
            "habilidades_transversales": obtener_habilidades_transversales(oa),
            "subhabilidades_evaluables": obtener_subhabilidades(oa),
            "es_retorno_reforzamiento": True,
        }
    return None


def evaluar_respuesta(pregunta: dict, respuesta_estudiante: str) -> bool:
    """Comprueba de forma determinista si la respuesta coincide con alguna forma válida."""
    recibida = normalizar_respuesta(respuesta_estudiante)
    if not recibida:
        return False
    validas = {normalizar_respuesta(v) for v in pregunta["respuestas_validas"]}
    if recibida in validas:
        return True
    # Aceptamos coma y punto decimal como equivalentes.
    recibida_dec = recibida.replace(",", ".")
    return recibida_dec in {v.replace(",", ".") for v in validas}


def _buscar_error_en_catalogo(oa: str, codigo_error: str | None) -> dict | None:
    """Busca una ficha de error frecuente por `codigo_error` (o `tipo` heredado)."""
    if not codigo_error:
        return None
    for err in obtener_errores_frecuentes(oa):
        if err.get("codigo_error") == codigo_error or err.get("tipo") == codigo_error:
            return err
    return None


def _buscar_distractor_por_respuesta(
    pregunta: dict,
    respuesta_estudiante: str | None,
) -> dict | None:
    """Compara la respuesta normalizada contra `errores_por_respuesta` de la pregunta."""
    if not respuesta_estudiante:
        return None
    errores_resp = pregunta.get("errores_por_respuesta") or {}
    if not isinstance(errores_resp, dict) or not errores_resp:
        return None

    recibida = normalizar_respuesta(respuesta_estudiante)
    if not recibida:
        return None
    recibida_dec = recibida.replace(",", ".")

    for clave_distractor, detalle in errores_resp.items():
        if not isinstance(detalle, dict):
            continue
        clave_norm = normalizar_respuesta(str(clave_distractor))
        if recibida == clave_norm or recibida_dec == clave_norm.replace(",", "."):
            return detalle
    return None


def diagnosticar_error_y_previo(
    oa: str,
    pregunta: dict,
    respuesta_estudiante: str | None = None,
) -> dict:
    """Identifica el error cometido, la dificultad matemática y el OA de retroceso sugerido.

    Prioridad:
    1) Coincidencia exacta/normalizada en `pregunta["errores_por_respuesta"]`.
    2) `error_tipico_asociado` cruzado con `errores_frecuentes` del OA.
    3) Respaldo mediante `oa_retroceso_principal` del OA.
    """
    ruta_retroceso = obtener_ruta_retroceso_por_error(oa)
    retroceso_principal = obtener_retroceso_principal(oa)

    # 1. Revisión de distractores específicos por respuesta del estudiante.
    distractor = _buscar_distractor_por_respuesta(pregunta, respuesta_estudiante)
    if distractor is not None:
        codigo_error = distractor.get("codigo_error")
        ficha_error = _buscar_error_en_catalogo(oa, codigo_error)
        dificultad = (
            distractor.get("dificultad")
            or distractor.get("dificultad_matematica")
            or (ficha_error.get("dificultad_matematica") if ficha_error else None)
            or "Dificultad detectada a partir del distractor seleccionado."
        )
        oa_retroceso = (
            distractor.get("oa_retroceso")
            or (ficha_error.get("oa_retroceso") if ficha_error else None)
            or (ruta_retroceso.get(str(codigo_error)) if codigo_error else None)
            or retroceso_principal
        )
        if oa_retroceso and str(oa_retroceso) not in MAPA_CURRICULAR:
            oa_retroceso = retroceso_principal
        estrategia = (
            (ficha_error.get("justificacion_retroceso") if ficha_error else None)
            or pregunta.get("retroalimentacion_incorrecta")
            or pregunta.get("pista")
            or "Revisar la pista paso a paso y comprobar con una segunda variante."
        )
        descripcion = (
            (ficha_error.get("descripcion") if ficha_error else None)
            or dificultad
        )
        return {
            "codigo_error": codigo_error,
            "tipo_error": codigo_error or pregunta.get("error_tipico_asociado", "error_procedimiento"),
            "descripcion": descripcion,
            "dificultad_matematica": dificultad,
            "estrategia_superacion": estrategia,
            "oa_retroceso": oa_retroceso,
            "oa_previo_sugerido": oa_retroceso,
            "oa_retroceso_alternativo": (
                ficha_error.get("oa_retroceso_alternativo") if ficha_error else None
            ),
            "fuente_diagnostico": "errores_por_respuesta",
        }

    # 2. Respaldo: error típico asociado a la pregunta en `errores_frecuentes`.
    codigo_tipico = pregunta.get("error_tipico_asociado", "error_procedimiento")
    ficha_error = _buscar_error_en_catalogo(oa, codigo_tipico)
    if ficha_error is not None:
        codigo_error = ficha_error.get("codigo_error") or codigo_tipico
        oa_retroceso = (
            ficha_error.get("oa_retroceso")
            or ficha_error.get("oa_previo_sugerido")
            or ruta_retroceso.get(str(codigo_error))
            or retroceso_principal
        )
        if oa_retroceso and str(oa_retroceso) not in MAPA_CURRICULAR:
            oa_retroceso = retroceso_principal
        dificultad = ficha_error.get("dificultad_matematica") or ficha_error.get("descripcion")
        estrategia = (
            ficha_error.get("justificacion_retroceso")
            or ficha_error.get("estrategia_superacion")
            or pregunta.get("retroalimentacion_incorrecta")
            or pregunta.get("pista")
            or "Revisar la pista paso a paso y comprobar con una segunda variante."
        )
        return {
            "codigo_error": codigo_error,
            "tipo_error": codigo_error,
            "descripcion": ficha_error.get("descripcion") or dificultad,
            "dificultad_matematica": dificultad,
            "estrategia_superacion": estrategia,
            "oa_retroceso": oa_retroceso,
            "oa_previo_sugerido": oa_retroceso,
            "oa_retroceso_alternativo": ficha_error.get("oa_retroceso_alternativo"),
            "fuente_diagnostico": "error_tipico_asociado",
        }

    # 3. Respaldo general: OA de retroceso principal del mapa curricular.
    dificultad_default = "Dificultad detectada en el procedimiento o concepto del OA."
    return {
        "codigo_error": None,
        "tipo_error": codigo_tipico,
        "descripcion": dificultad_default,
        "dificultad_matematica": dificultad_default,
        "estrategia_superacion": (
            pregunta.get("retroalimentacion_incorrecta")
            or pregunta.get("pista")
            or "Revisar la pista paso a paso y comprobar con una segunda variante."
        ),
        "oa_retroceso": retroceso_principal,
        "oa_previo_sugerido": retroceso_principal,
        "oa_retroceso_alternativo": None,
        "fuente_diagnostico": "oa_retroceso_principal",
    }


def verificar_respuesta(pregunta: dict, respuesta_estudiante: str) -> dict:
    """Evalúa la respuesta y, si es incorrecta, retorna el diagnóstico de error y retroceso."""
    es_correcta = evaluar_respuesta(pregunta, respuesta_estudiante)
    if es_correcta:
        return {
            "es_correcta": True,
            "diagnostico_error": None,
            "retroalimentacion": pregunta.get("retroalimentacion_correcta"),
        }
    diagnostico = diagnosticar_error_y_previo(
        pregunta["oa"],
        pregunta,
        respuesta_estudiante=respuesta_estudiante,
    )
    return {
        "es_correcta": False,
        "diagnostico_error": diagnostico,
        "retroalimentacion": pregunta.get("retroalimentacion_incorrecta"),
    }
