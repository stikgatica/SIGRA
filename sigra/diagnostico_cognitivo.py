"""Evaluación de Diagnóstico Cognitivo (CDA) transparente basada en la Matriz Q de SIGRA.

Aplica reglas deterministas y pedagógicamente explicables sobre las evidencias de
respuesta de un estudiante para estimar el estado de cada microhabilidad sin utilizar
modelos psicométricos calibrados ni probabilidades inventadas.
"""

from __future__ import annotations

from sigra.matriz_q import (
    MICROHABILIDADES,
    obtener_fila_matriz_q,
    obtener_microhabilidades_de_pregunta,
    obtener_microhabilidades_por_oa,
)

# Los 5 estados exactos del Diagnóstico Cognitivo (CDA) en SIGRA.
ESTADO_LOGRADO = "logrado"
ESTADO_EN_DESARROLLO = "en_desarrollo"
ESTADO_REQUIERE_REFORZAMIENTO = "requiere_reforzamiento"
ESTADO_EVIDENCIA_INSUFICIENTE = "evidencia_insuficiente"
ESTADO_NO_EVALUADO = "no_evaluado"

ESTADOS_CDA: tuple[str, ...] = (
    ESTADO_LOGRADO,
    ESTADO_EN_DESARROLLO,
    ESTADO_REQUIERE_REFORZAMIENTO,
    ESTADO_EVIDENCIA_INSUFICIENTE,
    ESTADO_NO_EVALUADO,
)

_EXPRESIONES_NO_SE: frozenset[str] = frozenset(
    {
        "no se",
        "no sé",
        "nose",
        "no lo se",
        "no lo sé",
        "?",
    }
)

NOTA_METODOLOGICA_CDA = (
    "Esta clasificación utiliza reglas cognitivas transparentes de Diagnóstico Cognitivo "
    "(CDA) basadas en la Matriz Q de SIGRA. No constituye un modelo psicométrico calibrado "
    "empíricamente ni una calificación oficial; su propósito es orientar el apoyo pedagógico."
)


def clasificar_tipo_respuesta(
    respuesta_raw: str | None,
    tipo_respuesta_explicito: str | None = None,
) -> str:
    """Clasifica una respuesta en 'omision', 'no_se' o 'respuesta'.

    Reglas:
    - 'omision' si `tipo_respuesta_explicito == "omision"` o si `respuesta_raw` es
      None, vacía o solo contiene espacios.
    - 'no_se' si `tipo_respuesta_explicito == "no_se"` o si la respuesta normalizada
      corresponde a una expresión explícita de desconocimiento ('no se', 'no sé',
      'nose', 'no lo se', 'no lo sé', '?').
    - 'respuesta' en cualquier otro caso.
    """
    tipo_explicito = (
        tipo_respuesta_explicito.strip().lower()
        if isinstance(tipo_respuesta_explicito, str)
        else None
    )
    if tipo_explicito == "omision":
        return "omision"
    if tipo_explicito == "no_se":
        return "no_se"

    if respuesta_raw is None:
        return "omision"

    texto = " ".join(str(respuesta_raw).strip().lower().split())
    if not texto:
        return "omision"
    if texto in _EXPRESIONES_NO_SE:
        return "no_se"
    return "respuesta"


def _resolver_tipo_evidencia(evidencia: dict) -> str:
    """Determina el tipo normalizado de una evidencia ('respuesta', 'omision', 'no_se')."""
    tipo_explicito = evidencia.get("tipo_respuesta")
    if isinstance(tipo_explicito, str) and tipo_explicito.strip().lower() in {
        "omision",
        "no_se",
    }:
        return tipo_explicito.strip().lower()

    if "respuesta_estudiante" in evidencia or "respuesta" in evidencia:
        raw = evidencia.get("respuesta_estudiante", evidencia.get("respuesta"))
        return clasificar_tipo_respuesta(raw, tipo_explicito)

    if isinstance(tipo_explicito, str) and tipo_explicito.strip().lower() == "respuesta":
        return "respuesta"

    return "respuesta"


def _detectar_dificultad_persistente_previa(
    curso_evaluado: int,
    evidencias: list[dict],
) -> bool:
    """Indica si en la sesión existió dificultad persistente en un OA de curso superior.

    Se considera dificultad persistente cuando un OA del curso evaluado (o superior al
    prerrequisito) acumuló al menos 2 fallos (errores, omisiones o 'no_se') sin aciertos,
    o cuando alguna evidencia marca explícitamente `dificultad_persistente`.
    """
    fallos_por_oa: dict[str, int] = {}
    aciertos_por_oa: dict[str, int] = {}

    for ev in evidencias:
        if ev.get("dificultad_persistente") is True:
            return True

        oa = str(ev.get("oa") or "").strip()
        fila = obtener_fila_matriz_q(str(ev.get("pregunta_id") or ""))
        if not oa and fila is not None:
            oa = str(fila.get("oa") or "")
        if not oa:
            continue

        curso_oa = int(fila["curso"]) if fila and fila.get("curso") is not None else curso_evaluado
        if curso_oa < curso_evaluado:
            continue

        tipo = _resolver_tipo_evidencia(ev)
        es_correcta = bool(ev.get("es_correcta")) and tipo == "respuesta"
        if es_correcta:
            aciertos_por_oa[oa] = aciertos_por_oa.get(oa, 0) + 1
        else:
            fallos_por_oa[oa] = fallos_por_oa.get(oa, 0) + 1

    return any(
        fallos >= 2 and aciertos_por_oa.get(oa, 0) == 0
        for oa, fallos in fallos_por_oa.items()
    )


def _extraer_hipotesis_error(evidencia: dict, fila_q: dict | None) -> list[str]:
    """Extrae descripciones legibles de posibles errores conceptuales de una evidencia."""
    hallazgos: list[str] = []

    for campo in ("dificultad_matematica", "posible_error_conceptual"):
        valor = evidencia.get(campo)
        if isinstance(valor, str) and valor.strip():
            hallazgos.append(valor.strip())

    codigo_error = evidencia.get("codigo_error")
    if isinstance(codigo_error, str) and codigo_error.strip() and fila_q is not None:
        codigo_limpio = codigo_error.strip()
        for distractor in fila_q.get("errores_conceptuales_distractores") or []:
            if not isinstance(distractor, dict):
                continue
            if distractor.get("codigo_error") == codigo_limpio:
                descripcion = str(distractor.get("posible_error_conceptual") or "").strip()
                if descripcion:
                    hallazgos.append(descripcion)
                break

    return hallazgos


def _clasificar_microhabilidad(
    aciertos: int,
    errores: int,
    omisiones: int,
    no_se: int,
    secuencia_eventos: list[str],
    fallo_en_prerrequisito_descendido: bool,
) -> tuple[str, str | None, bool]:
    """Clasifica una microhabilidad en uno de los 5 estados CDA exactos.

    Retorna `(estado, patron_error, requiere_confirmacion)`.
    """
    fallos = errores + omisiones + no_se
    intentos = aciertos + fallos

    # 1. Sin evidencias -> no_evaluado.
    if intentos == 0:
        return ESTADO_NO_EVALUADO, None, False

    # 2. >= 2 aciertos y 0 fallos -> logrado (1 acierto jamás clasifica como logrado).
    if aciertos >= 2 and fallos == 0:
        return ESTADO_LOGRADO, None, False

    # 3. >= 1 acierto y >= 1 fallo -> en_desarrollo.
    if aciertos >= 1 and fallos >= 1:
        if fallos == 1 and secuencia_eventos and secuencia_eventos[-1] == "acierto":
            patron = "error_puntual"
        else:
            patron = "desempeno_inconsistente"
        return ESTADO_EN_DESARROLLO, patron, True

    # 4. 0 aciertos y (>= 2 fallos, o 1 error en OA prerrequisito al que se descendió
    #    tras dificultad persistente) -> requiere_reforzamiento.
    if aciertos == 0 and (fallos >= 2 or (errores >= 1 and fallo_en_prerrequisito_descendido)):
        if fallos == 1 and fallo_en_prerrequisito_descendido:
            patron = "error_en_prerrequisito_descendido"
        elif errores > 0 and omisiones == 0 and no_se == 0:
            patron = "error_persistente"
        elif no_se > 0 and errores == 0 and omisiones == 0:
            patron = "desconocimiento_declarado"
        elif omisiones > 0 and errores == 0 and no_se == 0:
            patron = "omision_reiterada"
        else:
            patron = "dificultad_mixta"
        return ESTADO_REQUIERE_REFORZAMIENTO, patron, False

    # 5. 1 sola evidencia (1 acierto aislado, 1 omisión aislada, 1 'no_se' aislado o
    #    1 error aislado sin descenso persistente) -> evidencia_insuficiente.
    if aciertos == 1:
        patron = "acierto_unico_requiere_confirmacion"
    elif omisiones == 1:
        patron = "omision_aislada"
    elif no_se == 1:
        patron = "no_se_aislado"
    else:
        patron = "error_aislado"
    return ESTADO_EVIDENCIA_INSUFICIENTE, patron, True


def evaluar_diagnostico_cognitivo(
    curso_evaluado: int,
    oas_relevantes: list[str],
    evidencias: list[dict],
) -> dict:
    """Evalúa el perfil de microhabilidades (CDA) a partir de las evidencias de la sesión.

    Parámetros:
    - `curso_evaluado`: curso del estudiante (1 a 8).
    - `oas_relevantes`: lista de códigos de OA considerados en la sesión diagnóstica.
    - `evidencias`: lista de diccionarios con `pregunta_id`, `oa`, `es_correcta`,
      `tipo_respuesta`, `dificultad_matematica`, `codigo_error`, etc.
    """
    mhs_catalogo_sesion: dict[str, dict] = {}

    # 1. Incluir todas las microhabilidades de los OAs relevantes de la sesión.
    for codigo_oa in oas_relevantes or []:
        for ficha in obtener_microhabilidades_por_oa(str(codigo_oa)):
            mhs_catalogo_sesion[ficha["id"]] = ficha

    # 2. Inicializar acumuladores de evidencias y conteos globales.
    acumuladores: dict[str, dict] = {}
    conteo_respuestas = {
        "total": 0,
        "correctas": 0,
        "incorrectas": 0,
        "omisiones": 0,
        "no_se": 0,
    }
    hipotesis_vistas: set[str] = set()
    hipotesis_errores_conceptuales: list[str] = []

    hubo_dificultad_persistente_previa = _detectar_dificultad_persistente_previa(
        curso_evaluado=curso_evaluado,
        evidencias=evidencias or [],
    )

    for ev in evidencias or []:
        pregunta_id = str(ev.get("pregunta_id") or "").strip()
        fila_q = obtener_fila_matriz_q(pregunta_id) if pregunta_id else None

        tipo = _resolver_tipo_evidencia(ev)
        es_correcta = bool(ev.get("es_correcta")) and tipo == "respuesta"

        conteo_respuestas["total"] += 1
        if tipo == "omision":
            conteo_respuestas["omisiones"] += 1
            evento = "omision"
        elif tipo == "no_se":
            conteo_respuestas["no_se"] += 1
            evento = "no_se"
        elif es_correcta:
            conteo_respuestas["correctas"] += 1
            evento = "acierto"
        else:
            conteo_respuestas["incorrectas"] += 1
            evento = "error"

        # Registrar hipótesis de error conceptual solo cuando la evidencia no fue correcta.
        if not es_correcta:
            for hipotesis in _extraer_hipotesis_error(ev, fila_q):
                clave_norm = " ".join(hipotesis.lower().split())
                if clave_norm not in hipotesis_vistas:
                    hipotesis_vistas.add(clave_norm)
                    hipotesis_errores_conceptuales.append(hipotesis)

        # Mapear la evidencia hacia todas sus microhabilidades requeridas en la Matriz Q.
        mhs_requeridas = obtener_microhabilidades_de_pregunta(pregunta_id) if pregunta_id else []
        if not mhs_requeridas:
            mhs_explicitas = ev.get("microhabilidades_requeridas")
            if isinstance(mhs_explicitas, list):
                mhs_requeridas = [str(mh_id) for mh_id in mhs_explicitas if str(mh_id) in MICROHABILIDADES]
        if not mhs_requeridas and ev.get("oa"):
            mhs_requeridas = [ficha["id"] for ficha in obtener_microhabilidades_por_oa(str(ev["oa"]))]

        es_descenso_explicito = bool(
            ev.get("es_prerrequisito")
            or ev.get("en_prerrequisito")
            or ev.get("dificultad_persistente")
        )

        for mh_id in mhs_requeridas:
            if mh_id not in MICROHABILIDADES:
                continue
            ficha_mh = MICROHABILIDADES[mh_id]
            mhs_catalogo_sesion.setdefault(mh_id, dict(ficha_mh))

            acc = acumuladores.setdefault(
                mh_id,
                {
                    "aciertos": 0,
                    "errores": 0,
                    "omisiones": 0,
                    "no_se": 0,
                    "secuencia": [],
                    "fallo_en_prerrequisito_descendido": False,
                },
            )
            acc["secuencia"].append(evento)
            if evento == "acierto":
                acc["aciertos"] += 1
            elif evento == "error":
                acc["errores"] += 1
                es_curso_inferior = int(ficha_mh.get("curso", curso_evaluado)) < int(curso_evaluado)
                if es_descenso_explicito or (es_curso_inferior and hubo_dificultad_persistente_previa):
                    acc["fallo_en_prerrequisito_descendido"] = True
            elif evento == "omision":
                acc["omisiones"] += 1
            elif evento == "no_se":
                acc["no_se"] += 1

    # 3. Construir fichas ordenadas y conteo de los 5 estados CDA.
    resumen_estados: dict[str, int] = {estado: 0 for estado in ESTADOS_CDA}
    microhabilidades_resultado: list[dict] = []

    mhs_ordenadas = sorted(
        mhs_catalogo_sesion.values(),
        key=lambda item: (int(item.get("curso", 0)), str(item.get("oa", "")), str(item.get("id", ""))),
    )

    for ficha in mhs_ordenadas:
        mh_id = str(ficha["id"])
        acc = acumuladores.get(mh_id)

        aciertos = acc["aciertos"] if acc else 0
        errores = acc["errores"] if acc else 0
        omisiones = acc["omisiones"] if acc else 0
        no_se = acc["no_se"] if acc else 0
        intentos = aciertos + errores + omisiones + no_se
        secuencia = acc["secuencia"] if acc else []
        fallo_prerreq = acc["fallo_en_prerrequisito_descendido"] if acc else False

        estado, patron_error, requiere_confirmacion = _clasificar_microhabilidad(
            aciertos=aciertos,
            errores=errores,
            omisiones=omisiones,
            no_se=no_se,
            secuencia_eventos=secuencia,
            fallo_en_prerrequisito_descendido=fallo_prerreq,
        )
        resumen_estados[estado] += 1

        microhabilidades_resultado.append(
            {
                "id": mh_id,
                "oa": ficha.get("oa"),
                "curso": ficha.get("curso"),
                "familia_id": ficha.get("familia_id"),
                "subcampo": ficha.get("subcampo"),
                "descripcion": ficha.get("descripcion"),
                "tipo_habilidad": ficha.get("tipo_habilidad"),
                "es_nodo_basal": bool(ficha.get("es_nodo_basal", False)),
                "estado": estado,
                "intentos": intentos,
                "aciertos": aciertos,
                "errores": errores,
                "omisiones": omisiones,
                "no_se": no_se,
                "patron_error": patron_error,
                "requiere_confirmacion": requiere_confirmacion,
            }
        )

    return {
        "resumen_estados": resumen_estados,
        "microhabilidades": microhabilidades_resultado,
        "hipotesis_errores_conceptuales": hipotesis_errores_conceptuales,
        "conteo_respuestas": conteo_respuestas,
        "nota_metodologica": NOTA_METODOLOGICA_CDA,
    }
